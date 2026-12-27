# School, six spells in ascending cost order, associated status.
define arcana = {
    "dark": (_("Тьма"), "fear", ("Теневой шип","Шёпот бездны","Лунный серп","Оковы ночи","Чёрное солнце","Затмение")),
    "light": (_("Свет"), "blind", ("Искра зари","Солнечный луч","Копьё веры","Вспышка","Звёздный дождь","Суд небес")),
    "earth": (_("Земля"), "armor_break", ("Каменный зуб","Удар глины","Базальтовый кулак","Разлом","Оползень","Землетрясение")),
    "fire": (_("Огонь"), "burn", ("Фаербол","Огненная стрела","Взрыв углей","Клеймо пламени","Огненный торнадо","Метеорит")),
    "water": (_("Вода"), "wet", ("Водяная плеть","Струя","Прилив","Водоворот","Гейзер","Цунами")),
    "ice": (_("Лёд"), "slow", ("Сосулька","Ледяная игла","Хрустальное копьё","Иней","Метель","Сердце зимы")),
    "lightning": (_("Молния"), "shock", ("Разряд","Вольтова дуга","Громовой удар","Перегрузка","Грозовой фронт","Кара небес")),
    "wind": (_("Воздух"), "daze", ("Порыв","Воздушное лезвие","Резонанс","Шквал","Смерч","Глаз бури")),
}
define arcana_native = {"nyra":"dark","momo":"earth","aurelia":"light","ironclad":"fire","morvel":"dark","liriel":"wind","director":"light"}
define spell_costs = (6,9,12,14,18,24)
define spell_power = (72,95,120,94,149,188)
define spell_chances = (0,20,25,70,35,45)
default arcana_focus = {}

init python:
    def magic_type(owner):
        return arcana_focus.get(owner,arcana_native.get(owner,"wind"))

    def spell_key(owner,school,index):
        return "spell_{}_{}_{}".format(owner,school,index)

    def growth_skills(owner):
        return list(combat_passives[owner])+[spell_key(owner,k,i) for k in arcana for i in range(6)]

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
        text (" · ".join([arcana[school][0],dungeon_effect_specs[arcana[school][1]][0]]+([_("Сродство +10 п.п.")] if affinity else [])+([_("Резонанс +20%")] if boosted else []))) size 27 color combat_gold
        grid 3 2:
            spacing 10
            for i,name in enumerate(arcana[school][2]):
                $ cost,power = spell_details(actor,school,i)
                button:
                    style "inventory_tab_button"
                    xysize (443,122)
                    sensitive (cost<=actor["mp"] and "shock" not in actor["effects"])
                    selected (battle.target_mode=="spell" and battle.spell_index==i)
                    action [SetField(battle,"spell_index",i),SetField(battle,"target_mode","spell")]
                    vbox:
                        align (.5,.5)
                        text "{} · Ур. {}".format(name,spell_rank(actor["key"],school,i)) size 27 xalign .5
                        text "{} MP  |  {}%  |  эффект {}%".format(cost,power,spell_chances[i]) size 23 color ("#ffd385" if cost<=actor["mp"] else "#ed9393")
    else:
        text _("Выбери школу магии") size 32 color combat_gold
