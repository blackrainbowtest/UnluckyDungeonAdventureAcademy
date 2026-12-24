screen nyra_squad_contents(panel_width, panel_height):
    default squad_view = {"selected": 0, "picker": None, "gear": None,
                          "equipment_slot": None, "equipment_selected": None}
    $ roster = ("nyra",) + squad_members
    $ active_index = squad_view["selected"]
    $ active_id = roster[active_index]
    $ locked = not squad_editable()
    if squad_view["gear"]:
        textbutton _("К отряду"):
            id "squad_gear_back"
            pos (66, 224)
            style "inventory_action_button"
            text_size 29
            action SetDict(squad_view, "gear", None)
        use nyra_equipment_contents(squad_view, panel_width, panel_height, squad_view["gear"])
    else:
        hbox:
            xalign 0.5
            ypos 241
            spacing 19
            for index, npc_id in enumerate(roster):
                button:
                    id ("squad_roster_" + str(index))
                    style "inventory_tab_button"
                    xysize (339, 232)
                    padding (12, 10)
                    selected (index == active_index)
                    sensitive (npc_id is not None or not locked)
                    alt (squad_display_name(npc_id) if npc_id else _("Добавить друга"))
                    action [SetDict(squad_view, "selected", index), SetDict(squad_view, "picker", index if npc_id is None else None)]
                    fixed:
                        if npc_id:
                            text "Lv. {}".format(member_level(npc_id)) size 26 color "#FFD992" pos (4,6)
                            $ portrait = character_portrait(npc_id)
                            if portrait and renpy.loadable(portrait):
                                add Transform(portrait, xysize=(153, 158), fit="contain") align (0.5, 0.0)
                            else:
                                add Transform(squad_sprite(npc_id), xysize=(153, 158), fit="contain") align (0.5, 0.0)
                            text squad_display_name(npc_id) align (0.5, 0.93) size 30 color "#FFF1DA" substitute False
                        else:
                            text "+" align (0.5, 0.36) size 90 color "#FFD992"
                            text _("Добавить друга") align (0.5, 0.9) size 30 color "#E9DCEF"

        if locked:
            text _("Состав и позиции можно менять между вылазками.") xalign 0.5 ypos 490 size 30 color "#FFD992"
        if squad_view["picker"] is not None:
            use squad_picker(squad_view, panel_width, panel_height)
        else:
            use squad_formation_editor(squad_view, roster, locked)

screen squad_picker(squad_view, panel_width, panel_height):
    $ friends = squad_recruits()
    vbox:
        pos (145, 553)
        xsize (panel_width - 290)
        spacing 20
        hbox:
            spacing 35
            text _("Друзья") size 42 color "#FFF1DA"
            textbutton _("К построению") style "inventory_action_button" text_size 30 action SetDict(squad_view, "picker", None)
        if not friends:
            text _("Пригласить можно знакомых со статусом «Друзья» или выше (от 60% отношений).") size 34 color "#E9DCEF"
        else:
            viewport:
                id "squad_friend_list"
                xysize (panel_width - 290, panel_height - 715)
                mousewheel True
                draggable True
                scrollbars "vertical"
                vbox:
                    spacing 12
                    for npc_id in friends:
                        $ title = "{} · {}".format(squad_display_name(npc_id), renpy.translate_string(squad_roles[npc_id][0]))
                        if npc_id in squad_members:
                            $ title += " · " + renpy.translate_string(_("В отряде"))
                        textbutton title:
                            id ("squad_invite_" + npc_id)
                            style "inventory_tab_button"
                            xfill True
                            yminimum 74
                            text_size 35
                            action [Function(squad_assign, squad_view["picker"] - 1, npc_id), SetDict(squad_view, "picker", None)]

screen squad_formation_editor(squad_view, roster, locked):
    $ active_index = squad_view["selected"]
    $ active_id = roster[active_index]
    vbox:
        pos (155, 548)
        spacing 16
        hbox:
            spacing 18
            for formation, (title, _positions) in squad_formations.items():
                textbutton title:
                    id ("squad_preset_" + formation)
                    style "inventory_tab_button"
                    text_size 27
                    yminimum 64
                    sensitive (not locked)
                    action Function(squad_set_formation, formation)
        hbox:
            spacing 12
            for depth in (2, 1, 0):
                vbox:
                    xsize 210
                    spacing 8
                    text squad_lines[depth] xalign 0.5 size 27 color "#FFD992"
                    text squad_line_tips[depth] xalign 0.5 text_align 0.5 size 20 color "#E9DCEF" xmaximum 200 ysize 64
                    for lane in range(3):
                        $ cell = (depth, lane)
                        $ occupant = squad_formation.index(cell) if cell in squad_formation else None
                        $ npc_id = roster[occupant] if occupant is not None else None
                        $ caption = squad_display_name(npc_id) if npc_id else "·"
                        textbutton caption:
                            id ("squad_cell_{}_{}".format(depth, lane))
                            style "inventory_tab_button"
                            xalign 0.5
                            xysize (140, 140)
                            text_size 23
                            text_text_align 0.5
                            text_xalign 0.5
                            selected (occupant == active_index and active_id is not None)
                            sensitive (active_id is not None and not locked)
                            action Function(squad_move_member, active_index, cell)
    if active_id:
        $ stats = squad_allied_stats(active_id, squad_formation[active_index])
        vbox:
            pos (1220, 573)
            xsize 690
            spacing 7
            $ points = (player if active_id=="nyra" else companion_progress[active_id])["free_points"]
            $ skills = character_skill_points[active_id]
            textbutton _("Развитие · [points] / [skills]"):
                style "modal_action_button"
                xysize (670,106)
                text_size 33
                action Show("member_growth",owner=active_id)
            hbox:
                spacing 18
                text renpy.translate_string(_("Сытость: {value}%")).format(value=satiety_value(active_id)) size 28 color "#FFD992" yalign 0.5
                if active_id != "nyra":
                    textbutton _("Покормить"):
                        id "squad_feed_member"
                        style "inventory_tab_button"
                        text_size 26
                        sensitive (squad_battle is None)
                        action Show("squad_feed_picker", npc_id=active_id)
            grid 2 5:
                allow_underfull True
                spacing 12
                for key, label in nyra_stat_labels:
                    $ line = "{} · {}".format(renpy.translate_string(label), stats[key])
                    text line size 25 color "#FFF1DA" xsize 323
            if active_id in combat_passives:
                $ passive_id = combat_passive_selected(active_id)
                $ passive_title = renpy.translate_string(combat_passives[active_id][passive_id][0])
                textbutton passive_title:
                    id "squad_passive_settings"
                    style "inventory_action_button"
                    text_size 31
                    yminimum 70
                    action Show("squad_passive_picker", npc_id=active_id)
            if active_id != "nyra":
                textbutton _("Экипировка"):
                    id "squad_member_gear"
                    style "inventory_action_button"
                    text_size 32
                    action [SetDict(squad_view, "gear", active_id), SetDict(squad_view, "equipment_slot", None),
                            SetDict(squad_view, "equipment_selected", None)]
                if not locked:
                    hbox:
                        spacing 12
                        textbutton _("Заменить") style "inventory_tab_button" text_size 28 action SetDict(squad_view, "picker", active_index)
                        textbutton _("Убрать") style "inventory_tab_button" text_size 28 action Function(squad_assign, active_index - 1, None)

screen squad_feed_picker(npc_id):
    modal True
    zorder 155
    $ title = renpy.translate_string(_("Покормить · {name}")).format(name=squad_display_name(npc_id))
    $ portions = [(item_id, inventory_ingredient_portions(item_id)) for item_id, item in item_database.items() if item.get("edible") and inventory_has(item_id)]
    use nyra_player_panel(title, _("Закрыть"), Hide("squad_feed_picker"), (1160, 950), close_id="squad_feed_close"):
        vbox:
            pos (78, 150)
            xsize 1004
            spacing 16
            text renpy.translate_string(_("Сытость: {value}%")).format(value=satiety_value(npc_id)) size 36 color "#FFD992"
            if portions:
                viewport:
                    xysize (1004, 625)
                    mousewheel True
                    draggable True
                    scrollbars "vertical"
                    vbox:
                        spacing 8
                        for item_id, amount in portions:
                            $ food_name = renpy.translate_string(item_database[item_id]["name"])
                            $ caption = renpy.translate_string(_("{food} ×{amount} · +{points} сытости")).format(food=food_name, amount=amount, points=food_satiety_points(item_id))
                            button:
                                id ("squad_feed_" + item_id)
                                style "inventory_tab_button"
                                xsize 940
                                yminimum 76
                                action Function(inventory_eat_food, item_id, eater=npc_id)
                                text caption size 31 substitute False yalign 0.5
            else:
                text _("В сумке нет еды.") size 34 color "#E9DCEF"

screen squad_passive_picker(npc_id):
    modal True
    zorder 155
    $ title_template = renpy.translate_string(_("Пассивные способности · {name}"))
    $ title = title_template.format(name=squad_display_name(npc_id))
    $ chosen = combat_passive_selected(npc_id)
    $ touch = renpy.variant("touch")
    key "game_menu" action Hide("squad_passive_picker")
    use nyra_player_panel(title, _("Закрыть"), Hide("squad_passive_picker"), (1460, 950), close_id="squad_passive_close"):
        vbox:
            pos (64, 155)
            xsize 1332
            spacing 12
            for passive, (name, description, _base, _effect) in combat_passives[npc_id].items():
                $ rank = combat_passive_rank(passive)
                $ chance = combat_passive_chance(npc_id, passive)
                $ summary = renpy.translate_string(_("Уровень {rank} · шанс {chance}%")).format(rank=rank, chance=chance)
                button:
                    id ("squad_passive_" + passive)
                    style "inventory_tab_button"
                    xfill True
                    yminimum (162 if touch else 145)
                    selected (passive == chosen)
                    sensitive squad_editable()
                    action Function(combat_passive_select, npc_id, passive)
                    vbox:
                        spacing 6
                        text renpy.translate_string(name) size 36 color ("#FFE2A3" if passive == chosen else "#FFF1DA")
                        text summary size 29 color "#DDBBFA" substitute False
                        text renpy.translate_string(description) size 29 color "#E9DCEF"
            $ available_skills = character_skill_points[npc_id]
            textbutton _("Вложить очки навыков · [available_skills]"):
                style "modal_action_button"
                xsize 1250
                ysize 112
                action Show("member_growth",owner=npc_id,open_skills=True)

screen nyra_role_picker():
    modal True
    zorder 210
    key "game_menu" action Hide("nyra_role_picker")
    use nyra_player_panel(_("Класс Найры"), _("Закрыть"), Hide("nyra_role_picker"), (1800,1050)):
        vbox:
            pos (95,175)
            spacing 26
            text _("Класс задаёт стартовые характеристики и прирост за уровень. Твои очки сохранятся.") size 32 xmaximum 1560
            for role in ("fighter","mage","tank"):
                button:
                    style "modal_action_button"
                    xysize (1580,188)
                    selected (player["role"]==role)
                    action [Function(creation_role,role),Hide("nyra_role_picker")]
                    vbox:
                        align (.5,.5)
                        spacing 10
                        text renpy.translate_string(growth_roles[role][0]) size 40 color "#FFE2A3" xalign .5
                        text role_summary(role) size 32 color "#FFF1DA" xalign .5

screen member_growth(owner,open_skills=False):
    modal True
    zorder 165
    default draft = {}
    default skills_tab = open_skills
    key "game_menu" action Hide("member_growth")
    $ record = player if owner=="nyra" else companion_progress[owner]
    $ level = member_level(owner)
    $ role = member_role(owner)
    $ title = "{} · {} · Lv. {}".format(squad_display_name(owner),renpy.translate_string(growth_roles[role][0]),level)
    $ stats_left = record["free_points"]-sum(draft.get(k,0) for k,label in nyra_stat_labels)
    $ skill_left = character_skill_points[owner]-sum(draft.get(k,0) for k in combat_passives[owner])
    $ stats = squad_allied_stats(owner)
    $ xp = record["exp"]-player_exp_for_level(level)
    $ needed = player_exp_for_level(level+1)-player_exp_for_level(level)
    $ can_edit = growth_can_edit(owner)
    use nyra_player_panel(title,_("Закрыть"),Hide("member_growth"),(2040,1310)):
        vbox:
            pos (110,165)
            spacing 16
            text role_summary(role) size 32 color "#FFD992"
            hbox:
                spacing 30
                bar value StaticValue(xp,needed) xysize (1370,28) yalign .5
                text "[xp] / [needed] XP" size 32 color "#FFF1DA"
            hbox:
                spacing 20
                textbutton _("Характеристики · [stats_left]") style "modal_action_button" xysize (830,118) selected (not skills_tab) action SetScreenVariable("skills_tab",False)
                textbutton _("Навыки · [skill_left]") style "modal_action_button" xysize (830,118) selected skills_tab action SetScreenVariable("skills_tab",True)
            viewport:
                id "growth_scroll"
                xysize (1810,615)
                draggable True
                mousewheel True
                scrollbars "vertical"
                vbox:
                    spacing 14
                    if skills_tab:
                        text _("Очко даёт +2 п.п. к шансу. Практика тоже повышает шанс. Действует выбранный талант.") size 29 color "#DDBBFA" xmaximum 1680
                        for key,(name,description,base,effect) in combat_passives[owner].items():
                            $ equipped = combat_passive_selected(owner)==key
                            $ invested = character_skill_ranks.get(key,0)+draft.get(key,0)
                            $ chance = combat_passive_chance(owner,key)+2*draft.get(key,0)
                            hbox:
                                spacing 20
                                vbox:
                                    xsize 1120
                                    text "{}{} · {}/{} · {}%".format("✓ " if equipped else "",renpy.translate_string(name),invested,growth_skill_cap,chance) size 36 color "#FFE2A3"
                                    text renpy.translate_string(description) size 29 color "#E9DCEF"
                                use growth_controls(owner,draft,key,can_edit,skill_left>0 and invested<growth_skill_cap)
                    else:
                        for key,label in nyra_stat_labels:
                            hbox:
                                spacing 20
                                text renpy.translate_string(label) size 36 color "#FFF1DA" xsize 800 yalign .5
                                text str(stats[key]+draft.get(key,0)) size 40 color "#FFE2A3" xsize 300 yalign .5
                                use growth_controls(owner,draft,key,can_edit,stats_left>0)
            hbox:
                spacing 22
                textbutton _("Сохранить") style "modal_primary_button" xysize (750,122) sensitive (can_edit and sum(draft.values())>0) action Function(growth_save,owner,draft)
                textbutton _("Сбросить изменения") style "modal_action_button" xysize (850,122) action Function(draft.clear)

screen growth_controls(owner,draft,key,can_edit,available):
    textbutton "−" style "modal_action_button" xysize (175,120) sensitive (can_edit and draft.get(key,0)>0) action Function(growth_adjust,owner,draft,key,-1)
    text "+{}".format(draft.get(key,0)) size 34 color "#A9EDC2" yalign .5 xsize 100
    textbutton "+" style "modal_action_button" xysize (175,120) sensitive (can_edit and available) action Function(growth_adjust,owner,draft,key,1)
