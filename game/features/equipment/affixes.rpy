define affix_labels = {
    "max_hp": _("Здоровье"), "mp_regen": _("MP за ход"), "critical_chance": _("Шанс критического удара, %"),
    "critical_damage": _("Критический урон, %"), "block_chance": _("Шанс блока, %"),
    "armor_penetration": _("Пробивание брони"), "magic_penetration": _("Пробивание магии"),
    "lifesteal": _("Вампиризм, %"), "healing_bonus": _("Лечение, %"), "damage_reduction": _("Снижение урона, %"),
    "fire_resistance": _("Стойкость к огню, %"), "ice_resistance": _("Стойкость ко льду, %"),
    "lightning_resistance": _("Стойкость к молнии, %"), "poison_resistance": _("Стойкость к яду, %"),
    "dark_resistance": _("Стойкость к тьме, %"), "holy_resistance": _("Стойкость к свету, %"),
    "status_resistance": _("Стойкость к эффектам, %"), "stun_resistance": _("Стойкость к оглушению, %"),
    "max_energy": _("Запас энергии"), "energy_recovery": _("Восстановление энергии, %"),
    "hunger_reduction": _("Экономия сытости, %"), "stealth": _("Скрытность, %"),
    "loot_bonus": _("Шанс добычи, %"), "mining_bonus": _("Добыча руды, %"),
    "crafting_bonus": _("Качество изделий"), "cooking_bonus": _("Качество еды"),
    "experience_bonus": _("Опыт, %"), "gold_bonus": _("Золото, %"),
}
define gear_set_names = {"bronze": _("Бронза"), "blue": _("Синяя сталь"), "moonweave": _("Лунная ткань"),
                         "ranger": _("Следопыт"), "ember": _("Тлеющий уголь")}
define special_proc_names = {"shield": _("Барьер"), "counter": _("Контратака"), "extra_attack": _("Повторный удар"),
                             "resurrection": _("Возрождение"), "extra_turn": _("Дополнительный ход")}

init 1 python:
    equipment_stat_labels += tuple(affix_labels.items())
    power_prices["stun_resistance"] = 12
    power_pairs.update(mana=("atk",),vit=("spd",),mdef=("atk",),accuracy=("def",))
    power_sets.update(moonweave={2:{"mana":2,"magic_penetration":2}},
                      ranger={2:{"spd":1,"accuracy":2}}, ember={2:{"matk":2,"fire_resistance":5}})
    power_sets["bronze"][7] = {"max_hp":10}
    power_sets["blue"][3]["block_chance"] = 1
    power_sets["bronze"][2]["max_hp"] = 2
    field_affixes = ("max_energy","energy_recovery","hunger_reduction","stealth","loot_bonus",
                     "mining_bonus","crafting_bonus","cooking_bonus","experience_bonus","gold_bonus")
    for _key in affix_labels:
        _limit,_cap = {"max_hp":(30,90),"max_energy":(1,3),"mp_regen":(2,4),"lifesteal":(4,12),
            "damage_reduction":(4,15),"critical_chance":(8,30),"critical_damage":(15,60),
            "crafting_bonus":(3,8),"cooking_bonus":(3,8),"gold_bonus":(5,15),"experience_bonus":(5,15),
            "armor_penetration":(4,12),"magic_penetration":(4,12)}.get(_key,(10,40))
        power_keys[_key] = (_key,1,_limit,_cap)
        _slots = ("bag","hands","ring","amulet","feet","cloak") if _key in field_affixes else tuple(power_slots)
        power_registry.setdefault(_key,dict(price=power_prices[_key],unit="unit",curve=None)).update(
            enabled=True,key=_key,slots=_slots,step=1,limit=_limit,cap=_cap)
    for _key,_trigger,_amount,_turns,_roll in (
        ("bleed","attack",4,3,.25),("freeze","attack",1,1,.15),("shield","attack",12,0,.25),
        ("counter","damage",8,0,.25),("extra_attack","attack",8,0,.20),
        ("resurrection","once",20,0,1.),("extra_turn","attack",1,0,.10)):
        _spec = power_effects[_key]
        _spec.update(enabled=True,trigger=_trigger,magnitude=_amount,duration_turns=_turns,chance=_roll,
                     max_activations=1 if _key in ("freeze","resurrection","extra_turn") else 2)
        _spec["cost"] = power_effect_cost(_spec)

    def gear_roll(percent):
        return percent>0 and renpy.random.randrange(100)<percent

    def battle_bonus(unit,key):
        if unit["side"]!="ally":
            return 0
        return equipment_bonus(key,unit["key"]) + unit.get("tonics",{}).get(key,(0,0))[0]

    def gear_reaction(unit,trigger):
        state = unit.setdefault("gear_procs",{})
        for serial in equipment_loadout(unit["key"]).values():
            data = gear_instances[serial]
            if not data["durability_current"]:
                continue
            for effect in data["effects"]:
                if effect["trigger"]!=trigger:
                    continue
                key = (serial,effect["effect_id"])
                count,last = state.get(key,(0,None))
                if count<effect["max_activations"] and last!=unit["time"] and renpy.random.random()<effect["chance"]:
                    state[key] = count+1,unit["time"]
                    return effect["magnitude"]
        return 0
