# Keep indices 0–5 stable for saved spell ranks. The last row contains blessings.
define arcana = {
    "dark": (_("Тьма"), "fear", ("Теневой шип","Ночная регенерация","Лунный серп","Мощь бездны","Чёрное солнце","Затмение","Шаг сквозь тень","Ночная охота","Клинок мрака")),
    "light": (_("Свет"), "blind", ("Искра зари","Свет исцеления","Чистый свет","Святой покров","Звёздный дождь","Рассвет","Ореол веры","Доспех зари","Голос солнца")),
    "earth": (_("Земля"), "armor_break", ("Каменный зуб","Живые корни","Базальтовый кулак","Каменная броня","Оползень","Землетрясение","Печать гранита","Сила недр","Стена из скал")),
    "fire": (_("Огонь"), "burn", ("Фаербол","Тепло очага","Взрыв углей","Пламенный дух","Огненный торнадо","Метеорит","Жар погони","Сердце пламени","Панцирь из углей")),
    "water": (_("Вода"), "wet", ("Водяная плеть","Целебный ручей","Прилив","Покров прилива","Гейзер","Цунами","Скользкая рябь","Быстрина","Песнь глубин")),
    "ice": (_("Лёд"), "slow", ("Сосулька","Снежный бальзам","Хрустальное копьё","Ледяной щит","Метель","Сердце зимы","Инеевый панцирь","Зеркало льда","Морозная кромка")),
    "lightning": (_("Молния"), "shock", ("Разряд","Импульс жизни","Громовой удар","Ускорение","Грозовой фронт","Кара небес","Заряд клинка","Шаг разряда","Сила грозы")),
    "wind": (_("Воздух"), "daze", ("Порыв","Второе дыхание","Резонанс","Попутный ветер","Смерч","Глаз бури","Крылья ветра","Режущий вихрь","Стена ветра")),
}
define arcana_native = {"riot":"lightning","lirissa":"ice","nyra":"dark","momo":"earth","aurelia":"light","ironclad":"fire","embertail":"fire","morvel":"dark","liriel":"wind","director":"light"}
define spell_costs = (6,9,12,14,18,24,10,12,16)
define spell_power = (72,95,120,94,149,188,78,88,102)
define spell_chances = (0,20,25,70,35,45,0,0,0)
default arcana_focus = {}

init python:
    def safe_spell_mp(control, matk, mana, rank, native):
        # Work in half-points and round down only after applying affinity.
        half_points = 2 * control + 4 * matk + mana + 4 * rank
        return max(0, half_points * (6 if native else 5) // 10)

    def magic_type(owner):
        return arcana_focus.get(owner,arcana_native.get(owner,"wind"))

    def spell_key(owner,school,index):
        return "spell_{}_{}_{}".format(owner,school,index)

    def growth_skills(owner):
        return list(combat_passives[owner])+[innate_key(owner,a) for a in innate_actions.get(owner,())]+[spell_key(owner,k,i) for k in arcana for i in range(len(arcana[k][2]))]

    def spell_rank(owner,school,index):
        return 1+character_skill_ranks.get(spell_key(owner,school,index),0)

    def resonance(roster,school):
        return sum(magic_type(k)==school for k in ("nyra",)+tuple(roster) if k)>=3

    def spell_details(actor,school,index):
        native = magic_type(actor["key"])==school
        cost = aw_mana(actor,spell_costs[index]+(0 if native else 2))
        power = spell_power[index]+8*(spell_rank(actor["key"],school,index)-1)+(10 if native else 0)
        return cost,power

    def change_focus(owner,school):
        if growth_can_edit(owner) and school in arcana:
            arcana_focus[owner] = school
            renpy.retain_after_load()

# The rank key remains (owner, school, slot) for all six slots.
define spell_blessings = dict(dark="matk",earth="def",fire="atk",water="mdef",
                              ice="barrier",lightning="spd",wind="eva")
define extra_spell_blessings = {
    "dark": ("eva", "spd", "atk"),
    "light": ("mdef", "def", "matk"),
    "earth": ("mdef", "atk", "barrier"),
    "fire": ("spd", "matk", "def"),
    "water": ("eva", "spd", "matk"),
    "ice": ("def", "mdef", "atk"),
    "lightning": ("atk", "eva", "matk"),
    "wind": ("spd", "atk", "barrier"),
}
define light_spells = (None, "heal", "purify", "barrier", "party_heal", "renew")
define support_labels = {
    "heal": _("Лечение"), "purify": _("Очищение и лечение"), "barrier": _("Барьер"),
    "party_heal": _("Лечение отряда"), "renew": _("Лечение и очищение отряда"),
    "matk": _("Маг. атака"), "atk": _("Атака"), "def": _("Защита"),
    "mdef": _("Маг. защита"), "spd": _("Скорость"), "eva": _("Уклонение"),
}

init python:
    def spell_support(school,index):
        if index >= 6:
            return extra_spell_blessings[school][index-6]
        if school=="light":
            return light_spells[index]
        if index==1:
            return "heal"
        if index==3:
            return spell_blessings.get(school)

    def party_support(owner, kind):
        return kind in ("party_heal", "renew") or (owner == "aurelia" and kind == "purify")

    def support_title(owner, kind):
        return renpy.translate_string(support_labels["renew" if owner == "aurelia" and kind == "purify" else kind])

    def spell_summary(school,index,power,owner=None):
        kind = spell_support(school,index)
        if kind:
            label = support_title(owner, kind)
            if kind in spell_buff_stats:
                label += renpy.translate_string(_(" · 3 хода"))
            return "{} · {}%".format(label,power)
        status = renpy.translate_string(dungeon_effect_specs[arcana[school][1]][0]).split(" · ")[0]
        return "{}% · {} {}%".format(power,status,spell_chances[index])

    def spell_cleanse(unit):
        for effect in tuple(unit["effects"]):
            if effect!="rally":
                del unit["effects"][effect]

    def support_amount(battle, actor, kind):
        school = battle.school or magic_type(actor["key"])
        power = battle.spell_data(actor)[1]
        magic = battle.stat(actor,"matk")
        if kind == "matk":
            # A blessing must not amplify its own next cast.
            magic -= actor.get("blessings", {}).get("matk", (0, 0))[0]
        base = (8 + 1.5*magic) * power / 100.
        if resonance(battle.roster,school):
            base *= 1.2
        if kind in spell_buff_stats:
            return max(1,min(6 if kind in ("eva","spd") else 12,round(base/(10 if kind in ("eva","spd") else 6))))
        coefficient = dict(heal=1.2 if school=="light" else .8,purify=.45,
                           barrier=1.15 if school=="light" else .85,party_heal=.5,renew=.42)
        return max(1,round(base*coefficient[kind]))

    def support_targets(battle,actor,kind):
        amount = support_amount(battle,actor,kind)
        candidates = []
        for unit in battle.living("ally"):
            if kind=="barrier":
                useful = unit.get("barrier",0)<amount
            elif kind in spell_buff_stats:
                value,turns = unit.get("blessings",{}).get(kind,(0,0))
                useful = value<amount or (value==amount and turns<3)
            else:
                useful = unit["hp"]<unit["max_hp"] or (kind in ("purify","renew") and any(e!="rally" for e in unit["effects"]))
            if useful:
                candidates.append(unit)
        return candidates

    def cast_support(battle, actor, target, kind):
        targets = support_targets(battle,actor,kind) if party_support(actor["key"], kind) else [target]
        amount = support_amount(battle,actor,kind)
        battle.change(actor,"mp",-battle.spell_data(actor)[0])
        for unit in targets:
            if kind=="barrier":
                unit["barrier"] = amount
            elif kind in spell_buff_stats:
                unit.setdefault("blessings",{})[kind] = (amount,3)
            else:
                if kind in ("purify","renew"):
                    spell_cleanse(unit)
                battle.change(unit,"hp",amount)
        battle.outcome = ("heal" if kind not in spell_buff_stats and kind!="barrier" else "spell",target["key"],None)
        battle.feedback = support_title(actor["key"], kind)+" · "+", ".join(u["name"] for u in targets)

define spell_buff_stats = ("atk","matk","def","mdef","spd","eva")

screen school_badge(school, side=54):
    add ("images/ui/combat/"+school+".svg") xysize (side,side) yalign .5

screen spell_menu(battle,actor):
    $ school = battle.school
    hbox:
        spacing 16
        for element,(name,status,names) in arcana.items():
            button:
                style "inventory_tab_button"
                xysize (154,128)
                padding (4,4)
                selected (school==element)
                action [SetField(battle,"school",element),SetField(battle,"target_mode",None)]
                vbox:
                    align (.5,.5)
                    add ("images/ui/combat/"+element+".svg") xysize (60,60) xalign .5
                    text name size 24 xalign .5
    if school:
        $ boosted = resonance(battle.roster,school)
        $ affinity = magic_type(actor["key"])==school
        text (" · ".join([renpy.translate_string(arcana[school][0])]+([_("Сродство +10 п.п.")] if affinity else [])+([_("Резонанс +20%")] if boosted else []))) size 27 color combat_gold
        $ choices = [(i, name) for i, name in enumerate(arcana[school][2]) if bool(spell_support(school,i)) == battle.support_filter]
        $ spell_rows = (len(choices)+2)//3
        grid 3 spell_rows:
            spacing 10
            for i,name in choices:
                $ cost,power = spell_details(actor,school,i)
                $ safe = safe_spell_mp(battle.stat(actor,"control"),battle.stat(actor,"matk"),battle.stat(actor,"mana"),spell_rank(actor["key"],school,i),affinity)
                button:
                    style "inventory_tab_button"
                    xysize (443,108)
                    id ("spell_choice_"+str(i))
                    sensitive (cost<=actor["mp"] and "shock" not in actor["effects"])
                    selected (battle.target_mode=="spell" and battle.spell_index==i)
                    action [SetField(battle,"spell_index",i),SetField(battle,"target_mode","spell")]
                    vbox:
                        align (.5,.5)
                        text renpy.translate_string(_("{} · Ур. {}")).format(renpy.translate_string(name),spell_rank(actor["key"],school,i)) size 27 xalign .5
                        text renpy.translate_string(_("{} MP · Безопасно до {} MP")).format(cost,safe) size 21 xalign .5 color ("#A9EDC2" if cost<=actor["mp"] else "#ed9393")
                        text spell_summary(school,i,power,actor["key"]) size 20 xalign .5 textalign .5 color "#ffd385"
            for empty in range((-len(choices)) % 3):
                null width 443 height 108
    else:
        text _("Выбери школу магии") size 32 color combat_gold

translate english strings:
    old "{} MP · Безопасно до {} MP"
    new "{} MP · Safe up to {} MP"
