# Immutable behavior registry. Only keys and per-fighter state enter a battle save.
init python:
    class ChargedStrike:
        @staticmethod
        def ready(battle, actor, target):
            data = actor["data"]
            return (not data.get("arm_hp") or actor["arm"] > 0) and actor["turns"] % 3 == 2

        @staticmethod
        def execute(battle, actor, target):
            actor["charging"] = target["key"]
            battle.outcome = ("charge", actor["key"], None)
            battle.note(_("{actor} готовит тяжёлый удар по бойцу {target}."), actor=actor["name"], target=target["name"])

        @staticmethod
        def power(actor):
            data = actor["data"]
            base = data.get("charged_attack") or actor["stats"]["atk"] * data["heavy_percent"] // 100
            return base * (90 if "burn" in actor["effects"] else 100) // 100

    class Enrage:
        @staticmethod
        def bonus(actor):
            if actor["hp"] * 2 > actor["max_hp"]:
                return 0
            data = actor["data"]
            return data.get("rage") or actor["stats"]["atk"] * data.get("rage_percent",0) // 100

    class ShockCast:
        @staticmethod
        def ready(battle, actor, target):
            return ("shock" not in actor["effects"] and "shock" not in target["effects"]
                    and actor["mp"] >= dungeon_enemy_spell_cost["shock"])

        @staticmethod
        def execute(self, actor, target):
            self.inspect(target["key"])
            self.change(actor, "mp", -dungeon_enemy_spell_cost["shock"])
            self.outcome = ("spell", target["key"], "block" if target["guard"] == "guard" else None)
            mitigation = self.stat(target, "mdef") * (1.4 if target["guard"] == "guard" else 0.9)
            damage = self.enemy_damage(actor, self.stat(actor,"matk") - mitigation)
            damage = self.receive_hit(actor,target,damage,"lightning")
            gear_wear_action(target,"armor")
            if target["hp"] and not self.resisted(target,"shock") and gear_roll(control_chance(self,actor,target,"shock",80)):
                target["effects"]["shock"] = 2
            target["guard"] = None
            self.note(_("{actor} поражает {target} током: {damage} урона."), actor=actor["name"], target=target["name"], damage=damage)

    class OnHitStatus:
        @staticmethod
        def apply(self, actor, target, charged):
            effect = actor["data"].get("effect")
            base = actor["data"].get("control_chance",80)
            if effect and self.resisted(target,effect):
                effect = None
            elif effect in contested_effects and not gear_roll(control_chance(self,actor,target,effect,base)):
                effect = None
            if charged and target["hp"] and gear_roll(control_chance(self,actor,target,"daze",35)) and not self.resisted(target,"stun"):
                self.add_effect(target,"daze")
            ward = False
            if target["hp"] and effect == "drain":
                self.change(target, "mp", -4)
            elif target["hp"] and effect in dungeon_effect_specs:
                ward = (effect == "web" and not target.get("web_ward_used")
                        and equipment_bonus("web_ward", target["key"]) > 0)
                if ward:
                    target["web_ward_used"] = True
                else:
                    self.add_effect(target,effect)
            return ward

    enemy_ability_registry = dict(charge=ChargedStrike, shock=ShockCast, rage=Enrage, status=OnHitStatus)

    def enemy_ability_keys(data):
        keys = []
        if "shock" in data.get("spells", ()):
            keys.append("shock")
        if data.get("charged_attack") or data.get("heavy_percent"):
            keys.append("charge")
        if data.get("rage") or data.get("rage_percent"):
            keys.append("rage")
        if data.get("effect"):
            keys.append("status")
        return tuple(keys)

    def enemy_active_ability(battle, actor, target):
        for key in enemy_behaviors(actor):
            behavior = enemy_ability_registry[key]
            if hasattr(behavior, "ready") and behavior.ready(battle, actor, target):
                return behavior
        return None

    def enemy_strike_power(battle, actor, charged):
        attack = ChargedStrike.power(actor) if charged else battle.stat(actor,"atk")
        if "rage" in enemy_behaviors(actor):
            attack += Enrage.bonus(actor)
        return attack

    def enemy_physical_damage(battle, actor, target, charged, blocked):
        attack = enemy_strike_power(battle,actor,charged)
        defense, endurance = battle.stat(target,"def"), battle.stat(target,"vit")
        return battle.enemy_damage(actor,physical_hit_power(attack,defense,endurance,blocked))

    def physical_hit_power(attack, defense, endurance, blocked=False):
        mitigation = 0.75 * defense + 0.35 * endurance
        if blocked:
            mitigation += 0.9 * defense + 0.65 * endurance
        return max(attack * (0.05 if blocked else 0.15),attack - mitigation)

    def enemy_behaviors(actor):
        return actor["abilities"] if "abilities" in actor else enemy_ability_keys(actor["data"])

    def enemy_hit_element(actor):
        return {"ember_lizard":"fire","ash_salamander":"fire","frost_crawler":"ice",
                       "mana_wisp":"holy","cave_mimic":"dark","venom_spider":"poison"}.get(actor["entity"],"physical")

    def charge_forecast(battle, target):
        for enemy in sorted(battle.living("enemy"), key=lambda u:u["time"]):
            if enemy.get("charging") == target["key"]:
                hits = [battle.incoming_damage(target,enemy_physical_damage(battle,enemy,target,True,guard),
                                              enemy_hit_element(enemy)) for guard in (False,True)]
                return renpy.translate_string(_("Замах · урон {} → {} с блоком, если удар будет первым.")).format(*hits)
        return None
