define -2 essence_sources = {
    "forest_queen": ("web",15,"Паутина"), "ember_lizard": ("burn",8,"Ожог"),
    "frost_crawler": ("freeze",8,"Заморозка"), "blade_stalker": ("lifesteal",5,"Вампиризм"),
    "stone_guardian": ("shield",12,"Барьер"), "vishap": ("dragon_fire",20,"Пламя Вишапа")}
define -1 awakening_materials = {
    "awakening_dust": dict(name="Пыль пробуждения",description="Для перековки свойств у Айронклада.",type="resource",max_stack=99,sellable=False,icons={"small":"images/ui/treasure/gem.svg"}),
    **{"essence_"+k:dict(name="Эссенция · "+v[2],description="Гарантирует карту «"+v[2]+"» при ковке.",type="resource",max_stack=50,rarity="rare",sellable=False,icons={"small":"images/ui/treasure/gem.svg"}) for k,v in essence_sources.items()}}

init 2 python:
    aw_colors = tuple(equipment_rarity_labels[r][1] for r in ("uncommon","rare","epic","legendary"))
    aw_titles = ("Необычная","Редкая","Эпическая","Легендарная")
    aw_names = dict(burn="Ожог",freeze="Заморозка",stun="Оцепенение",poison="Яд",bleed="Кровотечение",
        lifesteal="Вампиризм",armor_penetration="Пробивание",shock="Молния",wet="Ливень",web="Паутина",
        drain="Кража маны",extra_attack="Повторный удар",dragon_fire="Пламя Вишапа",counter="Контратака",
        fire_resistance="Защита от огня",combat_hp_regen="Регенерация",shield="Барьер",stun_resistance="Стойкость к оглушению",
        resurrection="Возрождение",spd="Скорость",eva="Уклонение",extra_turn="Дополнительный ход",slow_ward="Иммунитет к замедлению",
        loot_bonus="Добыча",experience_bonus="Опыт",control_percent="Контроль",mana_saving="Экономия маны",
        potion_power="Сила зелий",critical_chance="Шанс крита",status_resistance="Стойкость к эффектам")
    for _ak,_ap,_al in (("slow_ward",40,1),("mana_saving",5,25),("potion_power",4,30)):
        power_prices[_ak] = _ap
        power_keys[_ak] = (_ak,1,_al,_al)
        power_registry[_ak] = dict(enabled=True,key=_ak,price=_ap,unit="unit",slots=tuple(power_slots),step=1,limit=_al,cap=_al,curve=None)
        equipment_stat_labels += ((_ak,aw_names[_ak]),)

    def aw_pool(key):
        slot = item_database[key]["slot"]
        if slot=="main_hand":
            return "burn freeze stun poison bleed lifesteal armor_penetration shock wet web drain extra_attack dragon_fire".split()
        if slot=="feet":
            return "spd eva extra_turn slow_ward status_resistance critical_chance shield".split()
        if slot in ("bag","ring","amulet"):
            return "loot_bonus experience_bonus control_percent mana_saving potion_power critical_chance status_resistance".split()
        return "counter fire_resistance combat_hp_regen shield stun_resistance resurrection status_resistance".split()

    def aw_options(key):
        return [k for k,(name,odds,title) in essence_sources.items() if power_rank(key) and name in aw_pool(key) and inventory_count("essence_"+k)]

    def aw_card(data,name,tier):
        cap = data["aw_cap"]
        scale = (1,1.3,1.6,2)[tier]
        if name in power_keys:
            n = min(power_keys[name][2],max(1,round(min(cap,45*scale)/power_cost(name,1))))
            while n>1 and power_cost(name,n)>cap:
                n -= 1
            e = dict(effect_id=name,trigger="passive",magnitude=n,chance=1.,duration_turns=0)
        else:
            base = {"web":"slow","wet":"slow","drain":"restore_mp","dragon_fire":"burn"}.get(name,name)
            e = dict(power_effects[base],effect_id=name)
            if name in dungeon_effect_specs:
                e["duration_turns"] = dungeon_effect_specs[name][1]
            if name=="dragon_fire":
                e.update(base=120,magnitude=10)
            e["chance"] = min(1.,e["chance"]*scale*min(1.,cap/power_effect_cost(e)))
        return dict(e,awakened=True,tier=tier,cost=cap)

    def aw_draw(data,essence=None,previous=()):
        q = data["quality_pct"]
        used = {e["effect_id"] for e in data["effects"]}
        keys = [k for k in aw_pool(data["template_id"]) if k not in used and (k!="dragon_fire" or essence=="vishap")]
        first = [essence_sources[essence][0]] if essence else []
        others = [k for k in keys if k not in first]
        renpy.random.shuffle(others)
        others.sort(key=lambda k:k in previous)
        cards = []
        for i,k in enumerate((first+others)[:4 if q==100 else 3]):
            roll = renpy.random.randrange(100)
            tier = 3 if roll<4 else 2 if roll<15 else 1 if roll<(50 if q>=50 else 30) else 0
            cards.append(aw_card(data,k,max(tier,int(i==0 and q>=75))))
        return cards

    def aw_card_values(e):
        k,n = e["effect_id"],e["magnitude"]
        if e["trigger"]=="passive":
            if k=="slow_ward":
                return renpy.translate_string(_("Иммунитет")), renpy.translate_string(_("Замедление не действует"))
            unit = "" if k in ("spd","combat_hp_regen","armor_penetration") else "%"
            return "+{}{}".format(n*power_keys[k][1],unit), renpy.translate_string(_("Пока предмет надет"))
        detail = dict(burn="5 урона за ход, −10% атаки",poison="3 урона за ход",bleed="4 урона за ход",
            stun="Пропуск хода",shock="Цепная молния по мокрой цели",dragon_fire="5 урона сразу и ожог на 2 хода",drain="Похитить 3 MP",extra_attack="8 урона",
            counter="8 урона в ответ",shield="+12 защиты",resurrection="Вернуть 20% HP",extra_turn="Ещё один ход",
            wet="Молния бьёт всех",web="Уязвимость к огню",freeze="Раскол тяжёлым ударом").get(k,"")
        detail = renpy.translate_string(detail)
        if k in dungeon_effect_specs:
            detail += renpy.translate_string(_(" · {} х.")).format(e["duration_turns"])
        return "{:.1%}".format(e["chance"]), detail

    def aw_description(e):
        k = e["effect_id"]
        title = renpy.translate_string(aw_names[k])
        value, detail = aw_card_values(e)
        if e["trigger"]=="passive":
            return title if k=="slow_ward" else title+" "+value
        return renpy.translate_string(_("{} · {:.1%} · {} · до {} за бой")).format(renpy.translate_string(aw_names[k]),e["chance"],detail,e["max_activations"])

    def aw_available(stack):
        d = gear_data(stack)
        return d and not equipment_is_worn(stack) and not d.get("bound") and not d.get("quest_locked") and power_rank(stack[0])>0

    def aw_scrap(serial):
        stack = equipment_stack(serial)
        if aw_available(stack) and inventory_add("awakening_dust",power_rank(stack[0])):
            slots = inventory["slots"]["equipment"]
            inventory_remove_at(slots,slots.index(stack))
            action_cue("scrap", "item_fx")
        else:
            renpy.notify(renpy.translate_string(_("Нет места для пыли или предмет недоступен.")))

    def aw_price(data, paid=False):
        n = data.get("reforges",0) + (0 if paid else 1)
        return 50*n*power_rank(data["template_id"]),n

    def aw_pay(serial,index):
        stack = equipment_stack(serial)
        d = gear_data(stack)
        if not aw_available(stack) or not d["effects"][index].get("awakened"):
            return False
        gold,dust = aw_price(d)
        if inventory["gold"]<gold or inventory_count("awakening_dust")<dust:
            return False
        inventory_remove("awakening_dust",dust)
        inventory_spend_gold(gold)
        d["reforges"] = dust
        return True

    def aw_mana(actor,base):
        return max(1,round(base*(100-battle_bonus(actor,"mana_saving"))/100.))

    def aw_combo(battle,actor,target,action):
        effects = target["effects"]
        for left,right,title,damage in (("burn","poison","Токсичный взрыв",10),("burn","web","Горящая паутина",8),
                ("shock","wet","Цепная молния",6),("freeze","heavy","Раскол",12),("bleed","lifesteal","Кровавый пир",4)):
            if left not in effects or not target["hp"]:
                continue
            if right=="heavy":
                if action!="heavy":
                    continue
            elif right=="lifesteal":
                if not battle_bonus(actor,right):
                    continue
                battle.change(actor,"hp",4)
            elif right in effects:
                del effects[right]
            else:
                continue
            del effects[left]
            for victim in battle.living("enemy") if right=="wet" else [target]:
                battle.change(victim,"hp",-damage)
            battle.feedback += " "+title+"!"
