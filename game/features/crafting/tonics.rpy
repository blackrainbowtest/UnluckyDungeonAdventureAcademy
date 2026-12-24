# Ключ свойства, название, сила, материалы. Состав уникален без учёта порядка.
define -1 tonic_specs = {
    "spd": (_("Зелье скорости"),4,("peppermint","lemon")),
    "atk": (_("Зелье силы"),5,("slime_gel","honey")),
    "def": (_("Каменная кожа"),5,("root_fiber","slime_gel")),
    "matk": (_("Ясность разума"),5,("mana_dust","honey")),
    "mdef": (_("Зеркальная вуаль"),5,("mana_dust","root_fiber")),
    "eva": (_("Кошачий шаг"),3,("peppermint","root_fiber")),
    "fire_resistance": (_("Зелье огнестойкости"),45,("peppermint","slime_gel","root_fiber")),
    "ice_resistance": (_("Зимнее тепло"),45,("honey","root_fiber")),
    "lightning_resistance": (_("Громоотвод"),45,("root_fiber","mana_dust","lemon")),
    "poison_resistance": (_("Змеиная сыворотка"),45,("slime_gel","lemon")),
    "dark_resistance": (_("Солнечная настойка"),45,("mana_dust","honey","lemon")),
    "holy_resistance": (_("Сумеречная настойка"),45,("mana_dust","slime_gel")),
    "stun_resistance": (_("Ясная голова"),65,("root_fiber","lemon")),
    "status_resistance": (_("Невозмутимость"),25,("peppermint","mana_dust","slime_gel")),
    "critical_chance": (_("Острый глаз"),18,("peppermint","honey")),
    "critical_damage": (_("Ярость"),35,("honey","slime_gel","lemon")),
    "armor_penetration": (_("Кислотный клинок"),6,("slime_gel","root_fiber","lemon")),
    "magic_penetration": (_("Разрыв чар"),6,("mana_dust","slime_gel","lemon")),
    "block_chance": (_("Несокрушимость"),25,("honey","root_fiber","slime_gel")),
    "lifesteal": (_("Рубиновая кровь"),12,("mana_dust","slime_gel","honey")),
    "healing_bonus": (_("Живая вода"),30,("honey","peppermint","lemon")),
    "damage_reduction": (_("Драконья чешуя"),18,("root_fiber","slime_gel","mana_dust")),
    "combat_hp_regen": (_("Зелье регенерации"),5,("honey","peppermint","root_fiber")),
    "mp_regen": (_("Звёздная роса"),4,("mana_dust","peppermint","root_fiber")),
}

define -1 tonic_items = {
    "tonic_"+k:dict(name=row[0],type="consumable",max_stack=10,
        rarity="rare" if len(row[2])==3 else "uncommon",
        icons={"small":"images/items/small/"+("mana_potion" if "mana_dust" in row[2] else "health_potion")+".webp"})
    for k,row in tonic_specs.items()
}

init 2 python:
    for _attr,(_title,_amount,_materials) in tonic_specs.items():
        _id = "tonic_"+_attr
        _rare = len(_materials)==3
        _label = dict(tuple(nyra_stat_labels)+equipment_stat_labels)[_attr]
        item_database[_id]["effect"] = _("В бою · {stat} +{n} · 3 хода цели").format(stat=_label,n=_amount)
        item_database[_id]["value"] = (26 if _rare else 16) + (12 if "mana_dust" in _materials else 0)
        item_database[_id]["availability"] = {"min_player_level":3 if _rare else 1}
        alchemy_recipes[_id] = tuple((k,1) for k in _materials)
        alchemy_symbols[_id] = alchemy_symbols["rose" if _rare else "health_potion"]
        squad_potion_actions[_id] = (_id,_attr,_amount)

    def tonic_apply(unit,key,traits):
        strength,tail,extra = traits
        attr,base = squad_potion_actions[key][1:]
        amount = max(1,round(base*strength/100.))
        duration = 3+tail
        unit.setdefault("tonics",{})[attr] = (amount,duration)
        if extra:
            unit["barrier"] = min(24,unit.get("barrier",0)+4)
        return amount,duration
