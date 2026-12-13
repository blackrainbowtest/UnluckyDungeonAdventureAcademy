define squad_attack_actions = ("quick", "normal", "heavy", "spell", "part")
define squad_potion_actions = {"potion_hp": ("health_potion", "hp", health_potion_healing),
                               "potion_mp": ("mana_potion", "mp", mana_potion_healing)}

init python:
    class SquadCombat:
        def __init__(self, monster_id, starting_hp, difficulty, route_risk, support):
            self.units = {}
            self.difficulty = difficulty
            self.feedback = ""
            self.mark = None
            self.retreat = False
            self.target_mode = None
            self.menu_group = None
            for index, npc_id in enumerate(("nyra",) + squad_members):
                if npc_id:
                    self.add_ally(npc_id, squad_formation[index])
            for index, enemy_id in enumerate((monster_id,) + tuple(support[:8])):
                self.add_enemy(index, enemy_id, difficulty, route_risk, starting_hp if index == 0 else None)
            if self.units["nyra"]["first_strike"]:
                first_enemy = min(unit["time"] for unit in self.living("enemy"))
                self.units["nyra"]["time"] = min(self.units["nyra"]["time"], first_enemy - 1)
            self.actor = self.next_actor()
            self.inspected = self.actor

        def add_ally(self, key, cell):
            stats = squad_allied_stats(key, cell)
            maximum_hp = player["max_hp"] if key == "nyra" else 48 + stats["vit"] * 5 + 3 * (player["level"] - 1)
            maximum_mp = player["max_mp"] if key == "nyra" else 20 + stats["mana"] * 5
            saved = (player["hp"], player["mp"]) if key == "nyra" else squad_expedition_vitals.get(key, (maximum_hp, maximum_mp))
            time = dungeon_turn_gap(stats["spd"])
            self.units[key] = dict(key=key, entity=key, name=squad_display_name(key), side="ally", cell=cell,
                                   stats=stats, hp=min(saved[0], maximum_hp), max_hp=maximum_hp,
                                   mp=min(saved[1], maximum_mp), max_mp=maximum_mp, time=time, effects={},
                                   level=player["level"], guard=None, buff=None, buff_turns=0, used_talent=False,
                                   first_strike=key == "nyra" and player_talent("stealth") == "silent_step")

        def add_enemy(self, index, monster_id, difficulty, risk, starting_hp):
            key = "enemy_{}".format(index)
            data = dungeon_enemy_stats(monster_id, difficulty, risk)
            if index:
                data["hp"] = max(1, data["hp"] * 3 // 4)
            depth = 2 if data.get("spells") else 0 if data.get("armor", 0) >= 3 else 1
            lane = (1, 0, 2)[index % 3]
            used = {unit["cell"] for unit in self.units.values() if unit["side"] == "enemy"}
            cells = [(row, column) for row in range(3) for column in range(3) if (row, column) not in used]
            cell = min(cells, key=lambda pos: (abs(pos[0] - depth), abs(pos[1] - lane)))
            stats = {"atk": data["attack"], "def": data["armor"], "spd": data.get("speed", 5),
                     "eva": data.get("evasion", 0), "vit": data.get("endurance", 0),
                     "mdef": data.get("magic_defense", 0), "matk": data["attack"], "mana": 0}
            for stat, value in squad_line_bonuses[cell[0]].items():
                stats[stat] += value
            self.units[key] = dict(key=key, name=renpy.translate_string(data["name"]), entity=monster_id, side="enemy", cell=cell,
                                   stats=stats, hp=data["hp"] if starting_hp is None else min(starting_hp, data["hp"]),
                                   max_hp=data["hp"], mp=data.get("mp", 0), max_mp=data.get("mp", 0),
                                   time=dungeon_turn_gap(stats["spd"]), effects={}, data=data, level=data["level"],
                                   guard=None, arm=data.get("arm_hp", 0), turns=0, charging=None, staggered=False)

        def living(self, side=None):
            return [unit for unit in self.units.values() if unit["hp"] > 0 and (side is None or unit["side"] == side)]

        def next_actor(self):
            living = self.living()
            if living:
                return min(living, key=lambda unit: unit["time"])["key"]

        def preview(self, count=5):
            times = {unit["key"]: unit["time"] for unit in self.living()}
            result = []
            for index in range(count):
                if not times:
                    break
                key = min(times, key=times.get)
                result.append(key)
                times[key] += self.gap(self.units[key])
            return result

        def inspect(self, key):
            self.inspected = key

        def cycle_inspect(self, step):
            keys = tuple(self.units)
            index = keys.index(self.inspected)
            self.inspected = keys[(index + step) % len(keys)]

        def stat(self, unit, key):
            return unit["stats"][key] + combat_talent_bonuses.get(unit.get("buff"), {}).get(key, 0)

        def effective_speed(self, unit):
            effects = unit["effects"]
            penalty = 3 if "shock" in effects else 2 if "slow" in effects else 0
            return max(0, self.stat(unit, "spd") - penalty)

        def gap(self, unit, action=None):
            return dungeon_turn_gap(self.effective_speed(unit)) * {"quick": 80, "heavy": 125}.get(action, 100) // 100

        def targets(self, action):
            if action in squad_attack_actions:
                return [unit for unit in self.living("enemy") if action != "part" or unit["arm"]]
            if action == "heal" or action in squad_potion_actions:
                stat = "mp" if action == "potion_mp" else "hp"
                return [unit for unit in self.units.values() if unit["side"] == "ally"
                        and unit[stat] < unit["max_" + stat] and (stat == "hp" or unit["hp"])]
            return []

        def available(self, action):
            actor = self.units[self.actor]
            if action == "spell":
                return actor["key"] in ("nyra", "aurelia") and actor["mp"] >= training_spell_cost
            if action == "heal":
                return actor["key"] in ("nyra", "aurelia") and actor["mp"] >= combat_heal_cost and bool(self.targets(action))
            if action == "talent":
                return actor["key"] == "nyra" and not actor["used_talent"]
            if action in squad_potion_actions:
                return inventory_has(squad_potion_actions[action][0]) and bool(self.targets(action))
            if action == "part":
                return bool(self.targets(action))
            return True

        def note(self, phrase, **kwargs):
            self.feedback = renpy.translate_string(phrase).format(**kwargs)

        def change(self, unit, stat, delta, mark=True):
            before = unit[stat]
            unit[stat] = max(0, min(unit["max_" + stat], before + delta))
            change = unit[stat] - before
            if mark and change:
                self.mark = (unit["key"], change, stat)
            if stat == "hp" and before == 0 and unit[stat] > 0:
                unit["time"] = max(unit["time"], self.units[self.actor]["time"] + self.gap(unit))
            return change

        def ally_attack(self, actor, target, action):
            calc_action = "normal" if action == "part" else action
            critical = actor["first_strike"]
            actor["first_strike"] = False
            if calc_action == "spell":
                self.change(actor, "mp", -training_spell_cost, False)
                power = 8 + 1.6 * self.stat(actor, "matk")
                mitigation = 0.8 * self.stat(target, "mdef")
            else:
                attack = self.stat(actor, "atk")
                if calc_action == "quick":
                    power = 0.9 * attack + 0.45 * (self.stat(actor, "spd") + self.stat(actor, "eva"))
                elif calc_action == "heavy":
                    power = 2.15 * attack + 0.85 * self.stat(actor, "vit")
                else:
                    power = 2.2 * attack
                mitigation = 0.8 * self.stat(target, "def") + 0.3 * self.stat(target, "vit")
                miss = self.stat(target, "eva") + {"quick": -12, "normal": 0, "heavy": 25}[calc_action]
                if not critical and renpy.random.randrange(100) < max(0, min(85, miss)):
                    self.note(_("{target} уклоняется."), target=target["name"])
                    return
            damage = max(1, int(power - mitigation))
            if critical:
                damage = damage * 3 // 2 + 1
            if action == "part":
                target["arm"] = max(0, target["arm"] - damage)
                self.mark = (target["key"], -damage, "part")
                if not target["arm"] and target["charging"]:
                    target["charging"] = None
                    target["staggered"] = True
                self.note(_("Урон по части тела {target}: {damage}."), target=target["name"], damage=damage)
            else:
                self.change(target, "hp", -damage)
                self.note(_("{actor} → {target}: {damage} урона."), actor=actor["name"], target=target["name"], damage=damage)

        def ally_turn(self, action, target_key=None):
            actor = self.units[self.actor]
            if actor["side"] != "ally" or not self.available(action):
                return False
            target = self.units.get(target_key)
            if (action in squad_attack_actions or action == "heal" or action in squad_potion_actions) and target not in self.targets(action):
                return False
            self.mark = None
            if action == "retreat":
                self.retreat = True
                return True
            if action in squad_attack_actions:
                self.ally_attack(actor, target, action)
            elif action == "heal":
                self.change(actor, "mp", -combat_heal_cost, False)
                restored = self.change(target, "hp", 8 + 3 * self.stat(actor, "matk") // 2)
                self.note(_("{target}: восстановлено {amount} HP."), target=target["name"], amount=restored)
            elif action in squad_potion_actions:
                item, stat, amount = squad_potion_actions[action]
                if not inventory_remove(item):
                    return False
                restored = self.change(target, stat, amount)
                self.note(_("{target}: зелье восстановило {amount} {resource}."), target=target["name"], amount=restored, resource=stat.upper())
            elif action in ("guard", "evade"):
                actor["guard"] = action
                self.note(_("{actor} готовится к ответному удару."), actor=actor["name"])
            elif action == "talent":
                actor.update(buff=player_talent("physical"), buff_turns=2, used_talent=True)
                self.note(_("Талант Найры действует два следующих хода."))
            self.advance(actor, action)
            return True

        def enemy_target(self):
            living = self.living("ally")
            if self.difficulty == 3 and renpy.random.randrange(100) < 45:
                return min(living, key=lambda unit: (unit["hp"] / unit["max_hp"], unit["cell"][0]))
            weights = [4 - unit["cell"][0] for unit in living]
            return renpy.random.choices(living, weights=weights)[0]

        def enemy_turn(self):
            actor = self.units[self.actor]
            data = actor["data"]
            actor["turns"] += 1
            self.mark = None
            target = self.enemy_target()
            spells = data.get("spells", ())
            charging = actor["charging"]
            if actor["staggered"]:
                actor["staggered"] = False
                self.note(_("{actor} пропускает ход после поломки части тела."), actor=actor["name"])
            elif not charging and "heal" in spells and actor["mp"] >= dungeon_enemy_spell_cost["heal"] and actor["hp"] * 2 <= actor["max_hp"]:
                self.change(actor, "mp", -dungeon_enemy_spell_cost["heal"], False)
                amount = self.change(actor, "hp", max(8, actor["max_hp"] // 4))
                self.note(_("{actor} лечится на {amount} HP."), actor=actor["name"], amount=amount)
            elif not charging and "shock" in spells and actor["mp"] >= dungeon_enemy_spell_cost["shock"] and "shock" not in target["effects"]:
                self.change(actor, "mp", -dungeon_enemy_spell_cost["shock"], False)
                mitigation = self.stat(target, "mdef") * (1.4 if target["guard"] == "guard" else 0.9)
                damage = max(1, int(12 + actor["level"] * 1.5 - mitigation))
                self.change(target, "hp", -damage)
                if target["hp"]:
                    target["effects"]["shock"] = 2
                target["guard"] = None
                self.note(_("{actor} поражает {target} током: {damage} урона и −3 к скорости."), actor=actor["name"], target=target["name"], damage=damage)
            elif not charging and data.get("charged_attack") and (not data.get("arm_hp") or actor["arm"]) and actor["turns"] % 3 == 2:
                actor["charging"] = target["key"]
                self.note(_("{actor} готовит тяжёлый удар по бойцу {target}."), actor=actor["name"], target=target["name"])
            else:
                marked_target = self.units.get(charging)
                if marked_target and marked_target["hp"]:
                    target = marked_target
                self.enemy_strike(actor, target, bool(charging))
                actor["charging"] = None
            self.advance(actor, "charge" if actor["charging"] else None)

        def enemy_strike(self, actor, target, charged):
            data = actor["data"]
            attack = data["charged_attack"] if charged else self.stat(actor, "atk")
            if actor["hp"] * 2 <= actor["max_hp"]:
                attack += data.get("rage", 0)
            evasion = 5 + 3 * self.stat(target, "eva") - self.stat(actor, "spd")
            evasion += 28 if target["guard"] == "evade" else 0
            defense, endurance = self.stat(target, "def"), self.stat(target, "vit")
            mitigation = 0.75 * defense + 0.35 * endurance
            if target["guard"] == "guard":
                mitigation += 0.9 * defense + 0.65 * endurance
            target["guard"] = None
            if renpy.random.randrange(100) < max(0, min(85, evasion)):
                self.note(_("{target} уклоняется."), target=target["name"])
                return
            damage = max(1, int(attack - mitigation))
            self.change(target, "hp", -damage)
            effect = data.get("effect")
            if target["hp"] and effect == "drain":
                self.change(target, "mp", -4, False)
            elif target["hp"] and effect in dungeon_effect_specs:
                target["effects"][effect] = dungeon_effect_specs[effect][1]
            self.note(_("{actor} → {target}: {damage} урона."), actor=actor["name"], target=target["name"], damage=damage)

        def advance(self, actor, action):
            actor["time"] += self.gap(actor, action)
            if action == "charge":
                actor["time"] = max(actor["time"], min(unit["time"] for unit in self.living("ally")) + 1)
            back = 3 if actor["cell"][0] == 2 else 0
            if actor["side"] == "ally":
                regen = daily_food_bonuses.get("combat_hp_regen", 0) if actor["key"] == "nyra" else 0
                self.change(actor, "hp", back + self.stat(actor, "vit") // 4 + regen, False)
                self.change(actor, "mp", back + self.stat(actor, "mana") // 3, False)
                if action != "talent" and actor["buff_turns"]:
                    actor["buff_turns"] -= 1
                    if not actor["buff_turns"]:
                        actor["buff"] = None
            else:
                self.change(actor, "hp", back + actor["data"].get("regen", 0), False)
                self.change(actor, "mp", back, False)
            for effect, turns in tuple(actor["effects"].items()):
                self.change(actor, "hp", -dungeon_effect_specs[effect][2], False)
                if turns == 1:
                    del actor["effects"][effect]
                else:
                    actor["effects"][effect] = turns - 1

        def update_actor(self):
            self.actor = self.next_actor()
            self.mark = None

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
            hero = self.units["nyra"]
            player["hp"] = hero["hp"] if result == "defeated" else max(1, hero["hp"])
            player["mp"] = hero["mp"]
            equipment_wear(5 if result == "defeated" else 1, tuple(allies))
            return tuple(unit["entity"] for unit in self.units.values()
                         if unit["side"] == "enemy" and unit["key"] != "enemy_0" and unit["hp"] == 0)
