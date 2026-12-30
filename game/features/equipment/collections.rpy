init 2 python:
    outfits = {}
    outfit_slots = ("head","shoulders","cloak","body","hands","legs","feet","main_hand","off_hand")
    outfit_roles = {
        "balance": ("def mdef vit atk spd def accuracy atk matk", "max_hp mana", {3:"atk",6:"def",9:"mdef"}, _("Урон +%d%%")),
        "glass": ("critical_chance atk spd critical_damage atk accuracy armor_penetration atk critical_damage", "critical_chance", {3:"atk",6:"critical_damage",9:"critical_chance"}, _("Урон +%d%%, входящий урон +20%%")),
        "tank": ("vit def mdef def block_chance vit max_hp atk def", "damage_reduction", {3:"def",6:"combat_hp_regen",9:"max_hp"}, _("Шанс провокации %d%%")),
        "scout": ("accuracy spd eva atk spd eva eva atk accuracy", "critical_chance", {3:"spd",6:"accuracy",9:"eva"}, _("После уклонения +%d скорости до конца боя, без накопления")),
        "mage": ("mana matk mdef matk magic_penetration mana spd matk mana", "critical_chance", {3:"matk",6:"mana",9:"mp_regen"}, _("Урон заклинаний +%d%%")),
        "thorn": ("vit def mdef def block_chance vit max_hp atk def", "combat_hp_regen", {3:"def",6:"combat_hp_regen",9:"max_hp"}, _("Возврат %d%% потерянного HP при физическом ударе")),
        "phoenix": ("mana matk mdef vit atk def spd matk atk", "combat_hp_regen", {3:"matk",6:"mp_regen",9:"vit"}, _("Иммунитет к огню и ожогу, поджог случайного врага в конце хода, одно возрождение с %d%% HP")),
    }

    # Второе свойство по слоту. Повторение атаки на всех девяти вещах
    # достигало общего предела уже на редком качестве.
    outfit_secondary = {
        "balance": "accuracy max_hp mdef vit atk max_hp spd matk max_hp",
        "glass": "accuracy critical_damage critical_chance armor_penetration critical_damage spd accuracy critical_chance atk",
        "tank": "mdef block_chance max_hp vit def max_hp mdef block_chance damage_reduction",
        "scout": "critical_chance accuracy spd eva atk accuracy spd critical_chance eva",
        "mage": "magic_penetration mana matk mdef critical_chance spd mana critical_chance magic_penetration",
        "thorn": "mdef block_chance max_hp vit def max_hp mdef block_chance combat_hp_regen",
        "phoenix": "matk mana vit combat_hp_regen spd mdef def atk mana",
    }

    def register_outfit(code,title,role,tier):
        primary, extra, thresholds, text_pattern = outfit_roles[role]
        strength = dict(balance=5+5*tier, glass=20+12*tier, tank=50+10*tier,
                        scout=1+tier, mage=10+10*tier, thorn=40, phoenix=50)[role]
        description = text_pattern % strength
        if code=="hawk":
            description += _(". Попадание сокращает ожидание союзников на 15%.")
        outfits[code] = dict(role=role, strength=strength, description=description)
        gear_set_names[code] = title
        power_sets[code] = {}
        for count,stat in thresholds.items():
            amount = min(power_keys[stat][3],1+tier)
            if stat in ("mp_regen","combat_hp_regen","eva"):
                amount = 1+tier//2
            if stat=="max_hp":
                amount *= 5
            power_sets[code][count] = {stat:amount}
        names = (_("Шлем"),_("Наплечники"),_("Плащ"),_("Доспех"),_("Перчатки"),_("Поножи"),_("Сапоги"),
                 dict(glass=_("Кинжал"),scout=_("Кинжал"),mage=_("Жезл"),tank=_("Молот"),thorn=_("Молот")).get(role,_("Меч")),
                 _("Гримуар") if role=="mage" else _("Щит"))
        stats = tuple(dict.fromkeys((primary+" "+extra).split()))
        profile = "outfit_"+role
        power_profiles[profile] = {k:primary.split().count(k)*10+5 for k in stats}
        for slot,name,focus,second in zip(outfit_slots,names,primary.split(),outfit_secondary[role].split()):
            key = "gear_"+code+"_"+slot
            heavy = int(slot in ("body","legs","main_hand"))
            materials = (
                (("iron_ore",1+heavy),("linen_cloth",1),("worn_leather",1)),
                (("bronze_ingot",1+heavy),("iron_ingot",1),("leather_strip",2)),
                (("blue_steel_ingot",1+heavy),("silver_ore",2),("mana_dust",1)),
                (("mithril_ingot",2+heavy),("blue_steel_ingot",2),("rune_shard",1)),
                (("mithril_ingot",5+heavy),("rune_shard",3),("guardian_core",1+heavy)),
            )[tier]
            row = dict(name=name+" · "+title, description=description, type="equipment",max_stack=1,
                slot=slot,rarity=power_ranks[tier],affinities=(focus,),archetype_id=profile,
                material_family=("leather","iron","steel","steel","steel")[tier],
                allowed_stats=(focus,second),allowed_effects=(),outfit=code,
                stat_limits={focus:(1,2,3,4,6)[tier], second:(1,1,2,2,3)[tier]},
                icons={"small":"images/items/small/"+key+".webp"},value=(12,35,100,300,900)[tier],
                availability={"allowed_sources":("craft","grant")},energy_cost=1+tier//2,time_cost=1+tier//2,
                catalysts=("guardian_core","rune_shard"),forge_fee=(4,16,55,170,520)[tier])
            if slot=="main_hand":
                row["weapon_type"] = dict(glass="dagger",scout="dagger",tank="hammer",thorn="hammer",mage="wand").get(role,"sword")
            item_database[key] = nyra_equipment_items[key] = row
            forge_recipes[key] = (None,materials)

    def outfit_power(unit,role):
        if unit["side"]!="ally":
            return 0
        loadout = equipment_loadout(unit["key"])
        code = gear_instances.get(loadout.get("body"),{}).get("set_id")
        if code not in outfits or role not in (code,outfits[code]["role"]):
            return 0
        for slot in outfit_slots:
            piece = gear_instances.get(loadout.get(slot),{})
            if piece.get("template_id")!="gear_"+code+"_"+slot or not piece["durability_current"]:
                return 0
        return outfits[code]["strength"]

init 3 python:
    register_outfit("pioneer", _("Первопроходец"), "balance", 0)
    register_outfit("fang", _("Клык рыси"), "glass", 0)
    register_outfit("oak", _("Дубовый страж"), "tank", 0)
    register_outfit("finch", _("Зяблик"), "scout", 0)
    register_outfit("ink", _("Ученик рун"), "mage", 0)
    register_outfit("brass", _("Латунный дозор"), "balance", 1)
    register_outfit("viper", _("Гадюка"), "glass", 1)
    register_outfit("granite", _("Каменная стена"), "tank", 1)
    register_outfit("lynx", _("Лесная тропа"), "scout", 1)
    register_outfit("tide", _("Морской шёпот"), "mage", 1)
    register_outfit("polar", _("Полярная звезда"), "balance", 2)
    register_outfit("razor", _("Алый клинок"), "glass", 2)
    register_outfit("fort", _("Бастион"), "tank", 2)
    register_outfit("falcon", _("Сокол"), "scout", 2)
    register_outfit("prism", _("Призма"), "mage", 2)
    register_outfit("phoenix", _("Феникс"), "phoenix", 4)
    register_outfit("dawn", _("Рассвет"), "balance", 3)
    register_outfit("reaper", _("Жнец"), "glass", 3)
    register_outfit("glacier", _("Ледник"), "tank", 3)
    register_outfit("storm", _("Буревестник"), "scout", 3)
    register_outfit("eclipse", _("Затмение"), "mage", 3)
    register_outfit("titan", _("Титан"), "tank", 4)
    register_outfit("briar", _("Терновый рыцарь"), "thorn", 4)
    register_outfit("crown", _("Корона солнца"), "balance", 4)
    register_outfit("abyss", _("Сердце бездны"), "glass", 4)
    register_outfit("hawk", _("Небесный ястреб"), "scout", 4)
    register_outfit("astral", _("Архимаг"), "mage", 4)
