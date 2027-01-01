define squad_attack_actions = ("quick", "normal", "heavy", "spell", "part", "forgebreaker")
define squad_main_actions = ("quick", "normal", "heavy", "part", "guard", "evade", "taunt", "retreat", "spell")
define squad_skill_actions = ("heal", "talent", "forgebreaker")
define squad_action_base = {"main": 1, "bonus": 1}
define squad_action_equipment_stats = {"main": "main_actions", "bonus": "bonus_actions"}
define ironclad_crushing_chance = 15
define 1 squad_potion_actions = {"potion_hp": ("health_potion", "hp", health_potion_healing),
                               "potion_mp": ("mana_potion", "mp", mana_potion_healing)}

init python:
    def squad_enemy_stats(data, line=None):
        stats = {"control":data.get("control",4+data.get("level",1)), "atk": data["attack"], "def": data["armor"], "spd": data.get("speed", 5),
                 "eva": data.get("evasion", 0), "vit": data.get("endurance", 0),
                 "mdef": data.get("magic_defense", 0), "matk": data.get("magic_attack",data["attack"]), "mana": data.get("mp",0)}
        if line is not None:
            for stat, value in squad_line_bonuses[line].items():
                stats[stat] += value
        return stats

    def squad_health_limit(key,stats):
        return player["max_hp"] if key == "nyra" else 75 + meal_effects(key).get("max_hp", 0) + equipment_bonus("max_hp",key) + stats["vit"] * 5 + 5 * (member_level(key) - 1)

    def squad_mana_limit(key, stats):
        return player["max_mp"] if key == "nyra" else 20 + stats["mana"] * 5 + equipment_bonus("max_mp", key) + meal_effects(key).get("max_mp", 0)

    def attribute_recovery(vit, atk, defense, mana, matk):
        return max(0, vit + atk // 5 + defense // 5), max(0, mana + matk // 5)

    class SquadCombat:
        charge_mp = None
        spell_page = 0
        school = None
        support_filter = False
        spell_index = 0
        hover_unit = None
        hover_attack = None

        def spell_data(self,actor):
            return charged_spell(self,actor)[:2]
        background_kind = None
        background_file = None
        inspection_side = "enemy"
        selected_enemy = None
        aim_part = False
        heavy_pose = None
        visual = None
        outcome = None
        resource_changes = None
        selection = None
        formation_rules = True
        action_budget = None
        turn_delay_action = None
        turn_used_talent = False

        def __init__(self, monster_id, starting_hp, difficulty, route_risk, support, roster=None, adaptive=True):
            self.units = {}
            self.journal = ()
            self.turn_number = 1
            self.difficulty = difficulty
            self.feedback = ""
            self.retreat = False
            self.target_mode = None
            self.menu_group = None
            roster = tuple(squad_members if roster is None else roster)
            lesson = academy_current_lesson() if "lirissa" in roster else None
            if lesson and lesson[2] == "magic":
                roster = tuple(None if k == "lirissa" else k for k in roster)
            self.roster = roster
            support = tuple(support)
            has_allies = any(roster)
            # Formation bonuses only apply to group encounters.
            self.formation_rules = bool(has_allies or support)
            for index, npc_id in enumerate(("nyra",) + roster):
                if npc_id:
                    cell = squad_formation[index] if self.formation_rules else (1, 1)
                    self.add_ally(npc_id, cell)
            ids = (monster_id,) + support[:8]
            self.hp_rate = None
            if adaptive and training_run is None and "vishap" not in ids:
                self.hp_rate = encounter_hp_rate(roster,difficulty,remember=True)
            stats = [dungeon_enemy_stats(k, difficulty, route_risk, roster, self.hp_rate) for k in ids]
            # The first nest has six attackers before the queen. Only the
            # supporting brood is weaker. Repeat visits retain full strength.
            if not adaptive and difficulty == 1 and ids == web_waves[2]:
                for spider in stats[1:]:
                    spider["attack"] = max(1,spider["attack"]*3//4)
                    spider["hp"] = max(1,spider["hp"]*4//5)
            # A spell on a melee monster is not a reason to leave the front empty.
            depths = [data.get("depth_hint", 2 if data["role"] == "caster" else 0) for data in stats]
            if all(depths):
                depths[0] = 0
            layout = squad_enemy_layout(list(zip(ids, depths)))
            for index, enemy_id in enumerate(ids):
                cells = layout[index]
                line = min(d for d,l in cells)
                self.add_enemy(index, enemy_id, stats[index], cells, line, starting_hp if index == 0 else None)
            if monster_id=="vishap":
                dragon_init(self.units["enemy_0"])
            if self.units["nyra"]["first_strike"]:
                first_enemy = min((unit["time"] for unit in self.living("enemy")), default=None)
                if first_enemy is not None:
                    self.units["nyra"]["time"] = min(self.units["nyra"]["time"], first_enemy - 1)
            self.actor = self.next_actor()
            self.inspected_units = {"ally": "nyra", "enemy": "enemy_0"}
            self.inspect(self.actor)

        def add_ally(self, key, cell):
            stats = squad_allied_stats(key, cell if self.formation_rules else None)
            maximum_hp = squad_health_limit(key,stats)
            maximum_mp = squad_mana_limit(key, stats)
            saved = (player["hp"], player["mp"]) if key == "nyra" else squad_expedition_vitals.get(key, (maximum_hp, maximum_mp))
            time = dungeon_turn_gap(stats["spd"])
            self.units[key] = dict(key=key, entity=key, name=squad_display_name(key), side="ally", cell=cell,
                                   stats=stats, hp=min(saved[0], maximum_hp), max_hp=maximum_hp,
                                   mp=min(saved[1], maximum_mp), max_mp=maximum_mp, time=time, effects={},
                                   level=member_level(key), guard=None, buff=None, buff_turns=0, used_talent=False,
                                   first_strike=key == "nyra" and player_talent("stealth") == "silent_step")

        def apply_prepared_tonics(self):
            for unit in self.living("ally"):
                doses = prepared_tonics.pop(unit["key"], {})
                for item_id, traits in doses.values():
                    tonic_apply(unit, item_id, traits)
                    self.alchemy_restore(unit, traits)

        def add_enemy(self, index, monster_id, data, cells, line, starting_hp):
            key = "enemy_{}".format(index)
            if index:
                # Preserve tutorial and scripted encounters. Scale escorts with difficulty.
                percent = min(100, 85 + 5*(self.difficulty-1)) if self.hp_rate is not None else 75
                data["hp"] = max(1, data["hp"] * percent // 100)
            stats = squad_enemy_stats(data, line if self.formation_rules else None)
            self.units[key] = dict(key=key, name=renpy.translate_string(data["name"]), entity=monster_id, side="enemy", cell=cells[0], cells=cells, line=line,
                                   stats=stats, hp=data["hp"] if starting_hp is None else min(starting_hp, data["hp"]),
                                   max_hp=data["hp"], mp=data.get("mp", 0), max_mp=data.get("mp", 0),
                                   time=dungeon_turn_gap(stats["spd"]), effects={}, data=data, abilities=enemy_ability_keys(data), level=data["level"],
                                   guard=None, arm=data.get("arm_hp", 0), turns=0, charging=None, staggered=False)

        def living(self, side=None):
            return [unit for unit in self.units.values() if unit["hp"] > 0 and (side is None or unit["side"] == side)]

        def next_actor(self):
            living = self.living()
            if living:
                return min(living, key=lambda unit: unit["time"])["key"]

        def preview(self, count=5, proposed=None):
            return [entry[0] for entry in self.turn_schedule(count, proposed)]

        def turn_schedule(self, count=5, proposed=None):
            times = {unit["key"]: unit["time"] for unit in self.living()}
            result = []
            if self.actor in times and count and getattr(self,"bonus_active",False):
                result.append((self.actor, min(times.values()), 0))
                count -= 1
                proposed = None
            for index in range(count):
                if not times:
                    break
                key = min(times, key=times.get)
                action = (proposed or self.turn_delay_action) if index == 0 and key == self.actor else None
                interval = self.gap(self.units[key], action)
                result.append((key, times[key], interval))
                times[key] += interval
            return result

        def inspect(self, key):
            self.inspected_units[self.units[key]["side"]] = key

        def inspected_unit(self, side):
            return self.units[self.inspected_units[side]]

        def stat(self, unit, key):
            value = (unit["stats"].get(key,5) if key=="control" else unit["stats"][key]) + combat_talent_bonuses.get(unit.get("buff"), {}).get(key, 0)
            if unit["key"]=="nyra" and key in combat_talent_bonuses.get(unit.get("buff"),{}):
                value += active_rank("nyra","talent")-1
            value += unit.get("tonics",{}).get(key,(0,0))[0]
            value += unit.get("blessings",{}).get(key,(0,0))[0]
            if unit["key"]=="nyra" and bus_training==(calendar_elapsed_days(),key):
                value += 2
            if key=="atk" and unit["entity"]=="vishap":
                value -= 2*len(unit["broken"].intersection((3,5)))
            if key == "def" and "armor_break" in unit["effects"]:
                return value * 80 // 100
            if key == "atk":
                if "rally" in unit["effects"]:
                    value += 3
                if "burn" in unit["effects"]:
                    value = value*9//10
            return value

        def turn_recovery(self, unit):
            # Full effective attributes, including starting points and temporary bonuses.
            return attribute_recovery(self.stat(unit,"vit"), self.stat(unit,"atk"), self.stat(unit,"def"),
                                      self.stat(unit,"mana"), self.stat(unit,"matk"))

        def counter_chance(self, unit):
            if not unit["hp"] or self.main_blocked(unit) or any(k in unit["effects"] for k in ("stun", "freeze", "sleep")):
                return 0
            return min(40, max(0, self.stat(unit, "def")))

        def target_weight(self, unit):
            return (4 - unit["cell"][0]) * (20 + max(0, self.stat(unit, "def")))

        def effective_speed(self, unit):
            effects = unit["effects"]
            penalty = 3 if "shock" in effects or "web" in effects else 2 if "slow" in effects else 0
            return max(0, self.stat(unit, "spd") - penalty + (outfit_power(unit,"scout") if unit.get("wind_step") else 0))

        def interval_percent(self, unit, action):
            if action == "heavy" and unit["side"] == "ally" and unit.get("heavy_fatigue"):
                return 175
            return {"quick": 80, "heavy": 125, "forgebreaker": 125}.get(action, 100)

        def gap(self, unit, action=None):
            return dungeon_turn_gap(self.effective_speed(unit)) * self.interval_percent(unit, action) // 100

        def support_kind(self, action):
            if action=="spell":
                return spell_support(self.school or magic_type(self.actor),self.spell_index)

        def targets(self, action):
            if action in combat_passives.get(self.actor, {}):
                return technique_targets(self,self.units[self.actor],action)
            kind = self.support_kind(action)
            if kind:
                return support_targets(self,self.units[self.actor],kind)
            if action in squad_attack_actions:
                return [unit for unit in self.living("enemy") if action != "part" or unit["arm"]]
            if action in combat_throws:
                return self.living("enemy")
            if action in tonic_items:
                return self.living("ally")
            if action == "heal" or action in squad_potion_actions:
                stat = "mp" if action == "potion_mp" else "hp"
                return [unit for unit in self.units.values() if unit["side"] == "ally"
                        and (unit[stat] < unit["max_" + stat] or (action == "heal" and self.actor == "aurelia" and any(k != "rally" for k in unit["effects"]))) and (stat == "hp" or unit["hp"])]
            return []

        def alchemy_restore(self,target,traits):
            for stat,amount in zip(("hp","mp"),alchemy_extras(traits)):
                if amount:
                    restored = self.change(target,stat,amount)
                    self.note(_("{target}: зелье восстановило {amount} {resource}."), target=target["name"], amount=restored, resource=stat.upper())

        def dark_aspect(self, actor):
            return actor["key"] == "aurelia" and aurelia_dark_aspect()

        def main_blocked(self, unit):
            return unit.get("staggered") or any(k in unit["effects"] for k in ("web","tentacles","daze"))

        def action_limit(self, pool):
            unit = self.units[self.actor]
            if "stun" in unit["effects"] or "freeze" in unit["effects"]:
                return 0
            if pool == "main" and self.main_blocked(unit):
                return 0
            return max(0, squad_action_base[pool] + equipment_bonus(squad_action_equipment_stats[pool], self.actor))

        def actions_left(self, pool):
            if self.action_budget is not None and self.units[self.actor]["effects"]:
                if not self.action_limit(pool):
                    return 0
            return self.action_limit(pool) if self.action_budget is None else self.action_budget[pool][0]

        def actions_total(self, pool):
            return self.action_limit(pool) if self.action_budget is None else self.action_budget[pool][1]

        def action_pool(self, action):
            if action in squad_main_actions:
                return "main"
            if action in combat_passives.get(self.actor,{}) or action in squad_skill_actions or action in squad_potion_actions or action in combat_throws or action == "inventory_use":
                return "bonus"
            return None

        def available(self, action):
            actor = self.units[self.actor]
            if actor["side"] != "ally" or not actor["hp"]:
                return False
            if action == "taunt":
                if len(self.living("ally")) < 2 or actor.get("taunting"):
                    return False
            if action=="retreat" and self.background_kind=="boss_room":
                return False
            if action == "end_turn":
                return True
            pool = self.action_pool(action)
            if pool is None or not self.actions_left(pool):
                return False
            if action in ("spell", "heal") and "shock" in actor["effects"]:
                return False
            if action in combat_passives.get(self.actor,{}):
                return action not in actor.get("used_techniques",()) and bool(self.targets(action))
            if action == "inventory_use":
                return True
            if action == "spell":
                school = self.school or magic_type(actor["key"])
                slots = actor.get("spell_slots")
                if slots is not None and self.spell_index not in slots.get(school,()):
                    return False
                return actor["mp"] >= self.spell_data(actor)[0] and bool(self.targets(action))
            if action == "heal":
                return (actor["key"] in ("nyra", "aurelia") and not self.dark_aspect(actor)
                        and actor["mp"] >= aw_mana(actor,combat_heal_cost) and bool(self.targets(action)))
            if action == "talent":
                return actor["key"] == "nyra" and not actor["used_talent"]
            if action == "forgebreaker":
                return actor["key"] == "ironclad" and not actor.get("used_forgebreaker", False) and bool(self.targets(action))
            if action in combat_throws:
                return inventory_has(action) and bool(self.targets(action))
            if action in squad_potion_actions:
                return inventory_has(squad_potion_actions[action][0]) and bool(self.targets(action))
            if action == "part":
                return bool(self.targets(action))
            return True

        def can_aim_part(self, action, target):
            return (not self.formation_rules and action in combat_physical_attacks
                    and target is not None and bool(target.get("arm")))

        def open_inventory(self):
            hero = self.units["nyra"]
            player["hp"], player["mp"] = hero["hp"], hero["mp"]

        def close_inventory(self):
            if squad_battle is self:
                hero = self.units["nyra"]
                hero.update(hp=player["hp"], mp=player["mp"], max_hp=player["max_hp"], max_mp=player["max_mp"])
                hero["stats"] = squad_allied_stats("nyra", hero["cell"] if self.formation_rules else None)

        def note(self, phrase, **kwargs):
            self.feedback = renpy.translate_string(phrase).format(**kwargs)

        def change(self, unit, stat, delta):
            if stat == "hp" and delta < 0 and unit.get("barrier"):
                absorb = min(-delta, unit["barrier"])
                unit["barrier_absorbed"] = unit.get("barrier_absorbed",0) + absorb
                unit["barrier"] -= absorb
                delta += absorb
            if stat=="hp" and unit["side"]=="ally":
                if delta<0:
                    if unit["hp"] and unit["hp"]+delta<=0 and not unit.get("revived"):
                        revive = outfit_power(unit,"phoenix")
                        if revive:
                            unit["rebirth"] = True
                        else:
                            revive = gear_reaction(unit,"once")
                        if revive:
                            unit["revived"] = True
                            delta = max(1,unit["max_hp"]*revive//100)-unit["hp"]
                elif delta>0:
                    delta += delta*battle_bonus(unit,"healing_bonus")//100
            before = unit[stat]
            unit[stat] = max(0, min(unit["max_" + stat], before + delta))
            if stat == "hp" and not unit[stat]:
                unit.pop("taunting", None)
            change = unit[stat] - before
            if stat=="hp" and change<0 and unit["side"]=="ally" and unit["key"]!="nyra":
                unit["took_damage"] = True
            if change and self.resource_changes is not None:
                self.resource_changes.append((unit["key"], stat, change))
            if stat == "hp" and before == 0 and unit[stat] > 0:
                unit["time"] = max(unit["time"], self.units[self.actor]["time"] + self.gap(unit))
            return change

        def adjacent_enemies(self, target):
            return [enemy for enemy in self.living("enemy")
                    if enemy is not target and squad_touching(enemy, target)]

        def add_effect(self, target, effect, duration=None):
            if effect == "tentacles" and target["side"] != "ally":
                return
            if effect=="burn" and outfit_power(target,"phoenix"):
                return
            if target["key"] == "aurelia" and effect in ("web", "tentacles"):
                return
            if effect=="web" and (target.get("web_grace") or "web" in target["effects"]):
                return
            duration = duration or dungeon_effect_specs[effect][1]
            target["effects"][effect] = max(duration, target["effects"].get(effect, 0))

        def attack_passive(self, actor, target, damage, passive):
            actor_key = actor["key"]
            ability_effect = combat_passive_effect(actor_key, passive)
            if ability_effect in (None, "critical") or damage <= 0:
                return
            if ability_effect == "pickpocket":
                if combat_can_pickpocket(target["key"]) and combat_passive_roll(actor_key, passive):
                    gold = combat_pickpocket(target["key"], target["level"], self.difficulty)
                    self.feedback += " " + dungeon_combat_note(_("Найра добывает {gold} золота ловким ударом."), gold=gold)
                return

            effect = None
            hp_change = 0
            targets = []
            if ability_effect == "weakest_enemy":
                others = [enemy for enemy in self.living("enemy") if enemy is not target]
                targets = sorted(others, key=lambda enemy: enemy["hp"])[:1]
                hp_change = -max(1, damage // 2)
            elif ability_effect == "sweep":
                targets = self.adjacent_enemies(target)
                hp_change = -max(1, damage // 2)
            elif ability_effect == "sister_cover" and self.units["nyra"]["hp"]:
                targets = [self.units["nyra"]]
                effect = "rally"
            elif ability_effect == "sister_cover":
                return
            elif ability_effect == "ice_wall":
                protected = min(self.living("ally"), key=lambda u: u["hp"] / u["max_hp"])
                barrier = max(1, self.stat(actor, "matk") // 2)
                if protected.get("barrier", 0) < barrier and combat_passive_roll(actor_key, passive):
                    protected["barrier"] = barrier
                    self.lirissa_wall_triggered = True
                    self.feedback += " " + dungeon_combat_note(_("Ледяной заслон · {name} +{amount}"), name=protected["name"], amount=barrier)
                return
            elif ability_effect == "rally":
                others = [unit for unit in self.living("ally") if unit is not actor]
                targets = sorted(others, key=lambda unit: -self.stat(unit, "atk"))[:1]
                effect = "rally"
            elif ability_effect == "heal_ally":
                injured = [unit for unit in self.living("ally")
                           if unit is not actor and unit["hp"] < unit["max_hp"]]
                targets = sorted(injured, key=lambda unit: unit["hp"] / unit["max_hp"])[:1]
                hp_change = damage // 4
            elif target["hp"]:
                targets = [target]
                if ability_effect == "holy_damage":
                    hp_change = -max(1, damage * 30 // 100)
                else:
                    effect = ability_effect

            if not targets or not (effect or hp_change) or not combat_passive_roll(actor_key, passive, self, actor, target):
                return
            for recipient in targets:
                if effect:
                    self.add_effect(recipient, effect)
                else:
                    self.change(recipient, "hp", hp_change)
            if passive == "riot_mark":
                self.riot_mark_triggered = True
            name = renpy.translate_string(combat_passives[actor_key][passive][0])
            self.feedback += " " + dungeon_combat_note(_("Срабатывает «{name}»."), name=name)

        def ally_attack_values(self, actor, target, action):
            if action == "forgebreaker":
                return self.forgebreaker_damage(actor, target, True), 0
            damage, miss = dungeon_attack_values(
                "normal" if action == "part" else action, lambda stat: self.stat(actor, stat),
                max(0,self.stat(target,"def")-battle_bonus(actor,"armor_penetration")),
                self.stat(target,"vit"), self.stat(target,"eva"),
                max(0,self.stat(target,"mdef")-battle_bonus(actor,"magic_penetration")),
                accuracy=equipment_bonus("accuracy", actor["key"]),
            )

            if action=="spell":
                school = self.school or magic_type(actor["key"])
                damage = max(1,round(damage*self.spell_data(actor)[1]/100.*(1.2 if resonance(self.roster,school) else 1.)))
                if self.dark_aspect(actor):
                    damage += 5
                if target["entity"]=="slime":
                    damage *= {"ice":2,"lightning":3}.get(school,1)
            if target["entity"]=="vishap":
                damage = dragon_damage(target,damage)
            if action in reaction_strikes:
                damage += actor.get("reaction_hit", 0)
            boost = outfit_power(actor,"balance") or outfit_power(actor,"glass")
            if action=="spell":
                boost += outfit_power(actor,"mage")
            if actor["key"]=="nyra" and nyra_style=="hunt":
                boost += 30 if action=="part" else 15 if target["entity"]=="vishap" else 0
            return damage + damage*boost//100, miss

        def ally_attack(self, actor, target, action, aim_part=False):
            shadow_spell = action == "spell" and self.dark_aspect(actor)
            critical = actor["first_strike"]
            actor["first_strike"] = False
            damage, miss = self.ally_attack_values(actor, target, action)
            if getattr(self,"duet_pending",None) and action=="normal":
                damage = duet_hit(self,self.duet_pending,target,damage)
                self.duet_pending = None
                miss = 0
            if action == "spell":
                affliction = spell_affliction(self,actor,target)
                self.change(actor, "mp", -self.spell_data(actor)[0])
            elif not critical and renpy.random.randrange(100) < miss:
                self.outcome = (action, target["key"], "evade")
                self.note(_("{target} уклоняется."), target=target["name"])
                return
            if target["entity"]=="vishap":
                dragon_damage(target,damage,True)
            if action in reaction_strikes:
                actor.pop("reaction_hit", None)
            passive = combat_passive_selected(actor["key"])
            if combat_passive_effect(actor["key"], passive) == "critical":
                critical = combat_passive_roll(actor["key"], passive) or critical
            critical = critical or gear_roll(battle_bonus(actor,"critical_chance"))
            if critical:
                damage = damage * (150+battle_bonus(actor,"critical_damage")) // 100 + 1
            self.outcome = (action, target["key"], "critical" if critical else None)
            if action == "part" or aim_part:
                if not self.formation_rules and combat_passive_effect(actor["key"], passive) == "pickpocket":
                    self.attack_passive(actor, target, damage, passive)
                if actor["key"]=="nyra" and nyra_style=="hunt" and action!="part":
                    damage += damage*30//100
                previous_arm = target["arm"]
                target["arm"] = max(0, previous_arm - damage)
                if self.resource_changes is not None:
                    self.resource_changes.append((target["key"], "part", target["arm"] - previous_arm))
                if not target["arm"] and target["charging"]:
                    target["charging"] = None
                    target["staggered"] = True
                note = dungeon_combat_note(_("Урон по части тела {target}: {damage}."), target=target["name"], damage=damage)
                if previous_arm and not target["arm"] and target.get("staggered"):
                    note += " " + renpy.translate_string(_("Замах сорван. Противник потерял основное действие."))
                self.feedback = "{} {}".format(note, self.feedback).strip() if not self.formation_rules else note
            else:
                dealt = -self.change(target, "hp", -damage)
                if dealt:
                    if actor["key"]=="nyra" and action in ("quick","normal","heavy"):
                        style_strike(self,actor,target,dealt)
                    if outfit_power(actor,"hawk"):
                        for ally in self.living("ally"):
                            if ally is not actor and ally["time"]>actor["time"]:
                                ally["time"] -= (ally["time"]-actor["time"])*15//100
                    total = actor.get("drain_credit",0)+dealt*battle_bonus(actor,"lifesteal")
                    recovered,actor["drain_credit"] = divmod(total,100)
                    if recovered:
                        self.change(actor,"hp",recovered)
                if action=="spell" and target["hp"]:
                    effect,chance,duration = affliction
                    if gear_roll(chance):
                        self.add_effect(target,effect,duration)
                if shadow_spell and target["hp"] and gear_roll(control_chance(self,actor,target,"slow",80)):
                    target["effects"]["slow"] = max(2, target["effects"].get("slow", 0))
                    self.note(_("Теневой удар → {target}: {damage} урона и −2 к скорости."), target=target["name"], damage=damage)
                elif critical:
                    self.note(_("{actor} → {target}: критический удар, {damage} урона."), actor=actor["name"], target=target["name"], damage=damage)
                else:
                    self.note(_("{actor} → {target}: {damage} урона."), actor=actor["name"], target=target["name"], damage=damage)
                if action == "heavy" and dealt:
                    nearby = heavy_neighbors(self, actor, target)
                    for enemy in nearby:
                        self.change(enemy, "hp", -heavy_secondary_damage(self, actor, enemy))
                    if nearby:
                        self.feedback += renpy.translate_string(_(" · Доп. целей: {}")).format(len(nearby))
                self.attack_passive(actor, target, dealt, passive)

            if (actor["key"] == "ironclad" and action != "spell" and target["hp"]
                    and renpy.random.randrange(100) < ironclad_crushing_chance):
                target["effects"]["armor_break"] = dungeon_effect_specs["armor_break"][1]
                self.feedback += " " + renpy.translate_string(_("Сокрушительная сила пробивает броню."))

            gear_on_hit(self,actor,target,action)

        def forgebreaker_damage(self, actor, target, main_target):
            attack = self.stat(actor, "atk")
            power = (2.5 * attack if main_target else attack) * (1+.05*(active_rank(actor["key"],"forgebreaker")-1))
            mitigation = 0.4 * self.stat(target, "def") + 0.3 * self.stat(target, "vit")
            return max(1, int(power - mitigation))

        def forgebreaker(self, actor, target):
            actor["used_forgebreaker"] = True
            self.outcome = ("forgebreaker", target["key"], None)
            struck = [target] + self.adjacent_enemies(target)
            dealt = 0
            for enemy in struck:
                main_target = enemy is target
                damage = -self.change(enemy, "hp", -self.forgebreaker_damage(actor, enemy, main_target))
                if main_target:
                    dealt = damage
                if enemy["hp"]:
                    self.add_effect(enemy, "armor_break")
            self.note(_("Сокрушитель наковален поражает целей: {count}."), count=len(struck))
            self.attack_passive(actor, target, dealt, combat_passive_selected(actor["key"]))
            gear_on_hit(self,actor,target)

        def use_inventory_item(self, selection):
            if not selection:
                return False
            item_id, slot = selection[:2]
            if self.actor != "nyra" and (len(selection)<3 or item_id=="energy_drink"):
                return False
            eater = selection[2] if len(selection) > 2 else "nyra"
            if len(selection) > 2 and (eater not in inventory_party(self)
                    or not item_database.get(item_id, {}).get("edible")
                    or not inventory_recipient(item_id, eater, self)[1]):
                return False
            resources = inventory["slots"]["resources"]
            if not 0 <= slot < len(resources) or not resources[slot] or resources[slot][0] != item_id:
                return False
            self.open_inventory()
            if item_id == "energy_drink":
                used = energy_use_drink(slot)
            else:
                used = inventory_consume_food(item_id, slot, eater, battle=self)
                if used:
                    quest_event("use", item_id)
            if used:
                hero = self.units[eater]
                previous = {stat: hero[stat] for stat in ("hp", "mp")}
                if eater == "nyra":
                    self.close_inventory()
                else:
                    stats = squad_allied_stats(eater, hero["cell"] if self.formation_rules else None)
                    hero["stats"] = stats
                    for stat, limit in (("hp", squad_health_limit), ("mp", squad_mana_limit)):
                        cap = limit(eater, stats)
                        hero[stat] = min(cap, hero[stat] + max(0, cap - hero["max_" + stat]))
                        hero["max_" + stat] = cap
                if self.resource_changes is not None:
                    for stat in previous:
                        self.resource_changes.append((eater, stat, hero[stat] - previous[stat]))
                self.note(_("Использовано: {item}."), item=renpy.translate_string(item_database[item_id]["name"]))
            return used

        def end_ally_turn(self, actor):
            if not self.retreat and (self.formation_rules or self.living("enemy")):
                self.advance(actor, self.turn_delay_action, skip_talent_tick=self.turn_used_talent)
            if self.turn_delay_action in squad_main_actions:
                actor["heavy_fatigue"] = self.turn_delay_action == "heavy"
            if actor.pop("extra_pending",False) and actor["hp"]:
                self.bonus_actor = actor["key"]
            self.action_budget = None
            self.turn_delay_action = None
            self.turn_used_talent = False

        def ally_turn(self, action, target_key=None, aim_part=False, potion_index=None):
            actor = self.units[self.actor]
            if not self.available(action):
                return False
            self.prepare_actor()
            if action == "end_turn":
                self.feedback = ""
                if "freeze" in actor["effects"]:
                    self.note(_("{actor} пропускает ход из-за заморозки."),actor=actor["name"])
                elif "stun" in actor["effects"]:
                    self.note(_("{actor} пропускает ход из-за оглушения."),actor=actor["name"])
                self.end_ally_turn(actor)
                return True
            target = None if action == "inventory_use" else self.units.get(target_key)
            if (action in combat_passives.get(self.actor,{}) or action in squad_attack_actions or action == "heal" or action in squad_potion_actions or action in combat_throws) and target not in self.targets(action):
                return False
            if aim_part and not self.can_aim_part(action, target):
                return False
            if action == "spell":
                charge = charged_spell(self,actor)
            self.inspect(actor["key"])
            if target is not None:
                self.inspect(target["key"])
            self.feedback = ""
            if action == "retreat":
                self.retreat = True
            elif action == "inventory_use":
                if not self.use_inventory_item(target_key):
                    return False
            elif action in combat_passives.get(self.actor,{}):
                use_technique(self,actor,target,action)
            elif action == "forgebreaker":
                self.forgebreaker(actor, target)
            elif self.support_kind(action):
                cast_support(self,actor,target,self.support_kind(action))
            elif action in squad_attack_actions:
                self.ally_attack(actor, target, action, aim_part)
            elif action == "heal":
                self.change(actor, "mp", -aw_mana(actor,combat_heal_cost))
                light_bonus = 5 if actor["key"] == "aurelia" else 0
                recipients = self.targets("heal") if light_bonus else [target]
                amount = active_healing(self,actor)
                restored = 0
                for ally in recipients:
                    if light_bonus:
                        spell_cleanse(ally)
                    restored += self.change(ally, "hp", amount)
                self.outcome = ("heal", target["key"], None)
                self.note(_("{target}: восстановлено {amount} HP."),
                          target=", ".join(u["name"] for u in recipients), amount=restored)
            elif action in combat_throws:
                if potion_index is None:
                    if not inventory_remove(action):
                        return False
                else:
                    slots = inventory["slots"]["resources"]
                    if not 0 <= potion_index < len(slots) or not slots[potion_index] or slots[potion_index][0] != action:
                        return False
                    inventory_remove_at(slots, potion_index)
                damage = combat_throws[action][2]
                dealt = -self.change(target, "hp", -damage)
                if action == "iron_bomb":
                    for nearby in self.adjacent_enemies(target):
                        dealt -= self.change(nearby, "hp", -(damage // 2))
                elif action == "venom_flask" and target["hp"]:
                    self.add_effect(target, "poison")
                self.outcome = (action, target["key"], "hit")
                self.note(_("{item} · {target} · всего урона {amount}"), item=forge_item_name(action), target=target["name"], amount=dealt)
            elif action in tonic_items:
                traits = inventory_take_potion(action,potion_index)
                if not traits:
                    return False
                amount,turns = tonic_apply(target,action,traits)
                self.alchemy_restore(target,traits)
                self.note(_("{target} · {title} +{amount} на {turns} ход."),target=target["name"],
                          title=forge_item_name(action),amount=amount,turns=turns)
            elif action in squad_potion_actions:
                item, stat, amount = squad_potion_actions[action]
                traits = inventory_take_potion(item,potion_index)
                if not traits:
                    return False
                strength, turns, extra = traits[:3]
                restored = self.change(target, stat, amount * strength * (100+battle_bonus(actor,"potion_power")) // 10000)
                self.alchemy_restore(target,traits)
                if turns:
                    target.setdefault("infusions",{})[stat] = turns
                if extra:
                    self.change(target,"mp" if stat=="hp" else "hp",3)
                self.note(_("{target}: зелье восстановило {amount} {resource}."), target=target["name"], amount=restored, resource=stat.upper())
            elif action == "taunt":
                for ally in self.living("ally"):
                    ally.pop("taunting", None)
                actor["provoked"] = tuple(enemy["key"] for enemy in self.living("enemy")
                    if gear_roll(control_chance(self,actor,enemy,"taunt",75)))
                actor["taunting"] = bool(actor["provoked"])
                self.outcome = (action, actor["key"], "ready")
                self.note(_("{actor} · Провокация: {count}/{total}"), actor=actor["name"],count=len(actor["provoked"]),total=len(self.living("enemy")))
            elif action in ("guard", "evade"):
                self.outcome = (action, actor["key"], "ready")
                actor["guard"] = action
                self.note(_("{actor} готовится к ответному удару."), actor=actor["name"])
            elif action == "talent":
                self.outcome = ("talent", actor["key"], None)
                talent = player_talent("physical")
                if talent == "medicine":
                    actor["used_talent"] = True
                    restored = self.change(actor, "hp", 12+2*(active_rank("nyra","talent")-1))
                    effect = next((key for key in ("tentacles", "web", "daze", "poison", "burn") if key in actor["effects"]), None)
                    if effect:
                        del actor["effects"][effect]
                    self.note(_("Найра перевязывает раны и восстанавливает {hp} HP."), hp=restored)
                else:
                    actor.update(buff=talent, buff_turns=2, used_talent=True)
                    self.note(_("Талант Найры действует два следующих хода."))
            if action == "spell":
                finish_charge(self,actor,charge)
            pool = self.action_pool(action)
            remaining, total = self.action_budget[pool]
            self.action_budget[pool] = (remaining - 1, total)
            if pool == "main" or (action == "forgebreaker" and self.turn_delay_action is None):
                self.turn_delay_action = action
            if action == "talent":
                self.turn_used_talent = True
            if self.result() or (not self.actions_left("main") and (pool == "main" or not self.actions_left("bonus"))):
                self.end_ally_turn(actor)
            return True

        def enemy_target(self):
            living = self.living("ally")
            if not self.formation_rules:
                return living[0]
            for ally in living:
                if ally.get("taunting") and self.actor in ally.get("provoked",()):
                    return ally
            guards = [u for u in living if gear_roll(outfit_power(u,"tank"))]
            if guards:
                return renpy.random.choice(guards)
            if self.difficulty == 3 and renpy.random.randrange(100) < 45:
                return min(living, key=lambda unit: (unit["hp"] / unit["max_hp"], unit["cell"][0]))
            weights = [self.target_weight(unit) for unit in living]
            return renpy.random.choices(living, weights=weights)[0]

        def enemy_turn(self):
            actor = self.units[self.actor]
            data = actor["data"]
            actor["turns"] += 1
            target = self.enemy_target()
            self.inspect(actor["key"])
            spells = () if "shock" in actor["effects"] else data.get("spells", ())
            charging = actor["charging"]
            if "stun" in actor["effects"] or "freeze" in actor["effects"]:
                actor["charging"] = None
                if "freeze" in actor["effects"]:
                    self.note(_("{actor} пропускает ход из-за заморозки."),actor=actor["name"])
                else:
                    self.note(_("{actor} пропускает ход из-за оглушения."), actor=actor["name"])
            elif self.main_blocked(actor):
                actor["charging"] = None
                actor["staggered"] = False
                if "heal" in spells and actor["mp"] >= dungeon_enemy_spell_cost["heal"] and actor["hp"] < actor["max_hp"]:
                    self.outcome = ("heal", actor["key"], None)
                    self.change(actor, "mp", -dungeon_enemy_spell_cost["heal"])
                    amount = self.change(actor, "hp", max(8, actor["max_hp"] // 4))
                    self.note(_("{actor} лечится на {amount} HP."), actor=actor["name"], amount=amount)
                else:
                    self.change(actor, "mp", 2)
                    self.note(_("{actor} не может атаковать и восстанавливает ману."),actor=actor["name"])
            elif actor["entity"]=="vishap":
                dragon_turn(self,actor,target)
            elif not charging and "heal" in spells and actor["mp"] >= dungeon_enemy_spell_cost["heal"] and actor["hp"] * 2 <= actor["max_hp"]:
                self.outcome = ("heal", actor["key"], None)
                self.change(actor, "mp", -dungeon_enemy_spell_cost["heal"])
                healing = max(8, actor["max_hp"] // 4) if self.formation_rules else 7 + actor["level"] * 2
                amount = self.change(actor, "hp", healing)
                self.note(_("{actor} лечится на {amount} HP."), actor=actor["name"], amount=amount)
            elif "blind" in actor["effects"]:
                self.outcome = ("normal", target["key"], "miss")
                actor["charging"] = None
                self.inspect(target["key"])
                self.note(_("{actor} ослеплён и промахивается."), actor=actor["name"])
            else:
                ability = None if charging else enemy_active_ability(self,actor,target)
                if ability:
                    ability.execute(self,actor,target)
                    if actor["hp"]:
                        self.advance(actor, "charge" if actor["charging"] else None)
                    return
                marked_target = self.units.get(charging)
                if marked_target and marked_target["hp"]:
                    target = marked_target
                else:
                    charging = None
                self.inspect(target["key"])
                regenerated = self.change(actor, "hp", data.get("regen", 0)) if not self.formation_rules else 0
                if charging:
                    self.heavy_pose = actor["key"]
                self.enemy_strike(actor, target, bool(charging))
                if regenerated:
                    self.feedback += " " + dungeon_combat_note(_("Противник восстанавливает {hp} HP."), hp=regenerated)
                actor["charging"] = None
            if actor["hp"]:
                self.advance(actor, "charge" if actor["charging"] else None)

        def enemy_damage(self, actor, damage):
            return max(1, int(damage * (0.75 if "fear" in actor["effects"] else 1.0)))

        def resisted(self,target,effect):
            if effect=="burn" and outfit_power(target,"phoenix"):
                return True
            if effect=="slow" and battle_bonus(target,"slow_ward"):
                return True
            kind = {"shock":"lightning","burn":"fire","slow":"ice","freeze":"ice","web":"stun",
                    "stun":"stun","poison":"poison","fear":"dark","blind":"holy"}.get(effect)
            chance = battle_bonus(target,"status_resistance")
            if kind:
                chance += battle_bonus(target,kind+"_resistance")
            return gear_roll(min(90,chance))

        def incoming_damage(self,target,damage,element):
            if element=="fire" and outfit_power(target,"phoenix"):
                return 0
            if outfit_power(target,"glass"):
                damage = (damage*120+99)//100
            reduction = min(75,battle_bonus(target,"damage_reduction")+battle_bonus(target,element+"_resistance"))
            return max(1,damage*(100-reduction)//100)

        def receive_hit(self,actor,target,damage,element):
            damage = self.incoming_damage(target,damage,element)
            if target.get("fire_guard") and target.get("barrier") and damage>0:
                reflected_fire = min(target["fire_guard"],target["barrier"],damage)
                target["fire_guard"] -= reflected_fire
                self.change(actor,"hp",-reflected_fire)
            before = target["hp"]
            self.change(target,"hp",-damage)
            reflected = outfit_power(target,"thorn") if element=="physical" else 0
            if reflected and before>target["hp"]:
                self.change(actor,"hp",-max(1,(before-target["hp"])*reflected//100))
            if target["hp"] and actor["hp"]:
                counter = gear_reaction(target,"damage")
                if counter:
                    self.change(actor,"hp",-counter)
            return max(0,before-target["hp"])

        def enemy_strike(self, actor, target, charged):
            data = actor["data"]
            evasion = 5 + 3 * self.stat(target, "eva") - self.stat(actor, "spd")
            evasion += 28 if target["guard"] == "evade" else 0
            blocked = target["guard"] == "guard" or gear_roll(battle_bonus(target,"block_chance"))
            target["guard"] = None
            action = "heavy" if charged else "normal"
            if renpy.random.randrange(100) < max(0, min(85, evasion)):
                self.outcome = (action, target["key"], "evade")
                if target["key"]=="nyra" and nyra_style=="shadow":
                    self.change(actor,"hp",-max(1,self.stat(target,"atk")*40//100))
                if outfit_power(target,"scout"):
                    target["wind_step"] = True
                self.note(_("{target} уклоняется."), target=target["name"])
                return
            self.outcome = (action, target["key"], "block" if blocked else None)
            gear_wear_action(target,"guard" if blocked else "armor")
            damage = enemy_physical_damage(self,actor,target,charged,blocked)
            element = enemy_hit_element(actor)
            damage = self.receive_hit(actor,target,damage,element)
            # Gear reactions resolve in receive_hit. A normal riposte needs a real hit.
            riposte = 0
            if damage and actor["hp"] and gear_roll(self.counter_chance(target)):
                power = max(1, (self.stat(target, "atk") - self.stat(actor, "def") // 2) // 2)
                riposte = -self.change(actor, "hp", -power)
            ward = OnHitStatus.apply(self,actor,target,charged)
            self.note(_("{actor} → {target}: {damage} урона."), actor=actor["name"], target=target["name"], damage=damage)
            if riposte:
                self.feedback += " " + dungeon_combat_note(_("{name} контратакует и наносит {damage} урона."), name=target["name"], damage=riposte)
            if ward:
                self.feedback += " " + renpy.translate_string(_("Венец рассеивает паутину."))

        def advance(self, actor, action, skip_talent_tick=False):
            if not getattr(self,"bonus_active",False):
                actor["time"] += self.gap(actor, action)
            if action == "charge":
                allies = self.living("ally")
                ready = [u for u in allies if not self.main_blocked(u) and not ("stun" in u["effects"] or "freeze" in u["effects"])]
                if allies:
                    actor["time"] = max(actor["time"], min(u["time"] for u in ready or allies) + 1)
            back = 3 if self.formation_rules and actor.get("line", actor["cell"][0]) == 2 else 0
            for resource, remaining in tuple(actor.get("infusions",{}).items()):
                self.change(actor,resource,2)
                if remaining <= 1:
                    del actor["infusions"][resource]
                else:
                    actor["infusions"][resource] -= 1
            if actor["side"] == "ally":
                if actor["hp"] and outfit_power(actor,"phoenix"):
                    enemies = self.living("enemy")
                    if enemies:
                        self.add_effect(renpy.random.choice(enemies),"burn")
                actor["recovery_turn"] = actor.get("recovery_turn",0)+1
                back = int(bool(back) and actor["recovery_turn"]%3==0)
                hp_gain, mp_gain = self.turn_recovery(actor)
                regen = meal_effects(actor["key"]).get("combat_hp_regen", 0)
                regen += battle_bonus(actor,"combat_hp_regen")
                regen += actor.get("reaction_regen", 0)
                self.change(actor, "hp", back + hp_gain + regen)
                self.change(actor, "mp", heat_recovery(actor,back + mp_gain + battle_bonus(actor,"mp_regen")))
                for key in ("heat_stop","heat_half"):
                    if actor.get(key):
                        actor[key] -= 1

                if not skip_talent_tick and actor["buff_turns"]:
                    actor["buff_turns"] -= 1
                    if not actor["buff_turns"] and self.formation_rules:
                        actor["buff"] = None
            elif self.formation_rules:
                self.change(actor, "hp", back + actor["data"].get("regen", 0))
                self.change(actor, "mp", back)
            actor["web_grace"] = actor["effects"].get("web")==1
            for effect, turns in tuple(actor["effects"].items()):
                tick = dungeon_effect_specs[effect][2]
                if tick and actor["hp"]:
                    resist = battle_bonus(actor,"fire_resistance" if effect=="burn" else "poison_resistance") if effect in ("burn","poison") else 0
                    self.change(actor,"hp",-max(1,tick*(100-min(75,resist))//100))
                if turns == 1:
                    del actor["effects"][effect]
                else:
                    actor["effects"][effect] = turns - 1

            if actor.get("blessings"):
                fresh = actor.pop("fresh_blessings",())
                actor["blessings"] = {k:(n,t if k in fresh else t-1)
                    for k,(n,t) in actor["blessings"].items() if k in fresh or t>1}
            if actor["side"]=="ally":
                actor["tonics"] = {k:(n,t-1) for k,(n,t) in actor.get("tonics",{}).items() if t>1}

        def update_actor(self):
            bonus = getattr(self,"bonus_actor",None)
            self.bonus_active = bool(bonus)
            self.actor = bonus or self.next_actor()
            self.bonus_actor = None
            self.heavy_pose = None
            if self.actor is not None:
                self.inspect(self.actor)

        def prepare_actor(self):
            if self.action_budget is None:
                self.units[self.actor].pop("taunting", None)
                if "stun" in self.units[self.actor]["effects"]:
                    self.action_budget = {pool:(0,0) for pool in squad_action_base}
                    return
                self.action_budget = {pool: (limit, limit) for pool in squad_action_base
                                      for limit in (self.action_limit(pool),)}
            if not self.formation_rules and self.actor == "nyra":
                hero = self.units["nyra"]
                if not hero["buff_turns"]:
                    hero["buff"] = None

        def result(self):
            if self.retreat:
                return "retreat"
            if not self.living("ally"):
                return "defeated"
            if not self.living("enemy"):
                return "victory"

        def finish(self, result):
            allies = []
            for unit in self.units.values():
                if unit["side"] == "ally" and unit["key"] != "nyra":
                    allies.append(unit["key"])
                    squad_expedition_vitals[unit["key"]] = (unit["hp"], unit["mp"])
            if result=="victory" and not getattr(self,"experience_paid",False):
                self.experience_paid = True
                earned = sum(u["data"].get("xp",training_victory_xp) for u in self.units.values()
                             if u["side"]=="enemy" and u["hp"]==0)
                notify_catchup(companion_gain(allies, earned, player["level"]))
                if earned:
                    trained = [k for k in allies if self.units[k].get("took_damage")]
                    companion_gain(trained,max(1,earned//10))
            hero = self.units["nyra"]
            player["hp"] = hero["hp"] if result == "defeated" else max(1, hero["hp"])
            player["mp"] = hero["mp"]
            return tuple(unit["entity"] for unit in self.units.values()
                         if unit["side"] == "enemy" and unit["key"] != "enemy_0" and unit["hp"] == 0)

translate english strings:
    old "{name} контратакует и наносит {damage} урона."
    new "{name} counters for {damage} damage."

    old "От характеристик за ход · +{} HP · +{} MP · Контратака {}%"
    new "Per turn from stats · +{} HP · +{} MP · Counter {}%"
