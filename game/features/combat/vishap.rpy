define dragon_parts = (_("Левое крыло"),_("Голова"),_("Правое крыло"),_("Левая лапа"),_("Сердце"),_("Правая лапа"),_("Основание хвоста"),_("Виток хвоста"),_("Кончик хвоста"))

init python:
    def dragon_init(unit):
        unit.update(aim=1, broken=set(),
                    warning=None, helps={k for k,v in bus_flags.items() if v})
        if "loop" in unit["helps"]:
            unit["time"] += 30

    def dragon_phase(unit):
        return 1 if unit["hp"]*3>2*unit["max_hp"] else 2 if unit["hp"]*3>unit["max_hp"] else 3

    def dragon_damage(unit,damage,apply=False):
        part = unit["aim"]
        if part==4:
            exposed = "heart" in unit["helps"] or unit["broken"].intersection((0,2))
            return max(1,damage*(140 if exposed else 70)//100)
        if apply:
            if part==unit["warning"]:
                unit["warning"] = None
                unit["staggered"] = True
            if part in (0,2,3,5):
                unit["broken"].add(part)
        return damage

    def dragon_turn(battle,unit,target):
        phase = dragon_phase(unit)
        helps = unit["helps"]
        mark = unit["warning"]
        if mark is not None:
            unit["warning"] = None
            saves = ("mimic","clamp") if mark==1 else ("riot","scouts")
            for key in saves:
                if key in helps:
                    helps.remove(key)
                    battle.note(_("Друзья срывают атаку Вишапа!"))
                    return
            total = 0
            battle.outcome = ("spell",target["key"],None)
            for ally in battle.living("ally"):
                if mark!=1 and ally["cell"][0]!=mark-6:
                    continue
                power = battle.stat(unit,"atk") * (45 + phase*10) // 100
                if ally["guard"] or (mark==1 and "hound" in helps) or (mark!=1 and "proof" in helps):
                    power //= 2
                total += battle.receive_hit(unit,ally,power,"fire" if mark==1 else "physical")
            battle.note(_("Вишап обрушивает удар. Урон отряду · {n}"),n=total)
        elif unit["turns"]%2==0:
            unit["warning"] = 1 if phase>=2 and unit["turns"]%4==0 else 6+target["cell"][0]
            battle.outcome = ("charge",unit["key"],None)
            battle.note(_("Сбейте замах! Цель · {part}"),part=renpy.translate_string(dragon_parts[unit["warning"]]))
        else:
            battle.enemy_strike(unit,target,False)

screen dragon_aim(boss):
    modal True
    zorder 200
    $ close = Hide("dragon_aim")
    use nyra_player_panel(_("Вишап · выбери цель удара"), _("Назад"), close, (1920, 1170)):
        vbox:
            pos (110, 170)
            spacing 22
            text _("Крыло открывает сердце. Каждая лапа снижает атаку на 2. Красная цель срывает замах.") size 33 color "#F4E3FF" xmaximum 1700
            add Solid("#BF925E") xysize (1700, 3)
            grid 3 3:
                spacing 22
                for i, part in enumerate(dragon_parts):
                    $ aimed = boss["aim"] == i
                    $ broken = i in boss["broken"]
                    $ interrupt = boss["warning"] == i
                    button:
                        id ("dragon_cell_" + str(i))
                        xysize (552, 196)
                        style ("academy_danger" if interrupt else "academy_secondary" if broken else "academy_primary")
                        selected aimed
                        action [SetDict(boss, "aim", i), close]
                        vbox:
                            align (.5, .5)
                            spacing 6
                            text renpy.translate_string(part) xalign .5 size 40 bold True color "#FFF4D8"
                            if aimed:
                                hbox:
                                    xalign .5
                                    spacing 10
                                    add "images/ui/combat/radial/confirm.svg" xysize (34,34) yalign .5
                                    text _("Текущая цель") size 30 color "#FFE18E"
                            if broken or interrupt:
                                text (("×  " + renpy.translate_string(_("Сломано"))) if broken else ("!  " + renpy.translate_string(_("Сбить замах")))) size 31 bold True xalign .5 color "#FFFFFF"
            textbutton _("Назад") id "dragon_back" style "modal_action_button" xsize 610 xalign .5 action close
