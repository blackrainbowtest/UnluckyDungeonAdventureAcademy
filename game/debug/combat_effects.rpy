init python:
    def cheat_status_edit(battle, key, stat, turns, amount, remove=False):
        if battle is not squad_battle or battle.visual or battle.result():
            return
        unit = battle.units.get(key)
        if not unit or not unit["hp"]:
            return
        if stat == "barrier":
            unit["barrier"] = 0 if remove else amount
        else:
            if stat in spell_buff_stats:
                group, value = "blessings", (amount, turns)
            elif stat in ("hp", "mp"):
                group, value = "infusions", turns
            elif stat in dungeon_effect_specs:
                group, value = "effects", turns
            else:
                return
            if remove:
                unit.get(group, {}).pop(stat, None)
            else:
                unit.setdefault(group, {})[stat] = value
        battle.menu_group = battle.target_mode = None
        battle.aim_part = False
        renpy.retain_after_load()

screen cheat_effects(battle):
    default chosen = None
    default stat = "atk"
    default turns = 3
    default amount = 5
    default negative = False
    if not battle or battle.result() or battle.visual or not renpy.get_screen("squad_battle_scene"):
        text _("Откройте вкладку во время боя, когда выбираете действие.") align (.5,.5) size 38
    else:
        $ target = battle.units.get(chosen or battle.actor)
        $ choices = [(k,renpy.translate_string(v[0]).split(" · ")[0]) for k,v in dungeon_effect_specs.items() if k!="rally"] if negative else [(k,renpy.translate_string(support_labels[k])) for k in spell_buff_stats+("barrier",)] + [("hp",_("Регенерация HP")),("mp",_("Регенерация MP")),("rally",_("Боевой задор"))]
        hbox:
            xalign .5
            ypos 162
            spacing 24
            for side, title in (("ally",_("Союзники")),("editor",""),("enemy",_("Враги"))):
                if side == "editor":
                    vbox:
                        xsize 840
                        spacing 14
                        hbox:
                            spacing 12
                            for flag, caption in ((False,_("Усиления")),(True,_("Ослабления"))):
                                textbutton caption:
                                    id ("effect_debuffs" if flag else "effect_buffs")
                                    style "inventory_tab_button"
                                    xysize (414,76)
                                    text_size 30
                                    selected negative == flag
                                    action [SetLocalVariable("negative",flag),SetLocalVariable("stat","burn" if flag else "atk")]
                        viewport:
                            xysize (840,392)
                            mousewheel True
                            draggable True
                            scrollbars "vertical"
                            vscrollbar_unscrollable "hide"
                            vpgrid:
                                cols 2
                                spacing 8
                                for code, label_text in choices:
                                    textbutton label_text:
                                        id ("effect_pick_"+code)
                                        style "inventory_tab_button"
                                        xysize (395,72)
                                        text_size 26
                                        selected stat == code
                                        action SetLocalVariable("stat",code)
                        text target["name"] size 35 color "#FFD891" xalign .5
                        if stat != "barrier":
                            hbox:
                                spacing 14
                                text _("Ходов") size 32 xsize 245 yalign .5
                                textbutton "−" style "modal_button" xysize (110,76) action SetLocalVariable("turns",max(1,turns-1))
                                text str(turns) size 36 xsize 96 text_align .5 yalign .5
                                textbutton "+" id "effect_turn_plus" style "modal_button" xysize (110,76) action SetLocalVariable("turns",min(99,turns+1))
                                textbutton "+5" style "modal_button" xysize (130,76) action SetLocalVariable("turns",min(99,turns+5))
                        if stat in spell_buff_stats or stat == "barrier":
                            hbox:
                                spacing 14
                                text _("Сила") size 32 xsize 245 yalign .5
                                textbutton "−" style "modal_button" xysize (110,76) action SetLocalVariable("amount",max(1,amount-1))
                                text str(amount) size 36 xsize 96 text_align .5 yalign .5
                                textbutton "+" id "effect_power_plus" style "modal_button" xysize (110,76) action SetLocalVariable("amount",min(999,amount+1))
                                textbutton "+10" style "modal_button" xysize (130,76) action SetLocalVariable("amount",min(999,amount+10))
                        hbox:
                            spacing 12
                            textbutton _("Наложить") id "effect_apply" style "modal_primary_button" xysize (414,90) action Function(cheat_status_edit,battle,target["key"],stat,turns,amount)
                            textbutton _("Снять") id "effect_remove" style "modal_action_button" xysize (414,90) action Function(cheat_status_edit,battle,target["key"],stat,turns,amount,True)
                        viewport:
                            xysize (840,172)
                            mousewheel True
                            draggable True
                            scrollbars "vertical"
                            vscrollbar_unscrollable "hide"
                            vbox:
                                for code, description, duration, good in combat_statuses(target):
                                    text (description + ("  × "+str(duration) if duration else "")) size 26 color ("#99F2D0" if good else "#FFA398") xmaximum 780
                else:
                    vbox:
                        xsize 410
                        spacing 14
                        text title size 36 xalign .5 color ("#99F2D0" if side=="ally" else "#FFA398")
                        viewport:
                            xysize (410,920)
                            mousewheel True
                            draggable True
                            scrollbars "vertical"
                            vscrollbar_unscrollable "hide"
                            vbox:
                                spacing 8
                                for idx, fighter in enumerate(battle.living(side)):
                                    button:
                                        id ("effect_target_"+fighter["key"])
                                        style "inventory_tab_button"
                                        xysize (374,113)
                                        selected target["key"]==fighter["key"]
                                        action SetLocalVariable("chosen",fighter["key"])
                                        vbox:
                                            align (.5,.5)
                                            text ("{}. {}".format(idx+1,fighter["name"])) size 26 xmaximum 345 xalign .5
                                            text ("HP {hp}/{max_hp}".format(**fighter)) size 22 color "#FFD891" xalign .5
