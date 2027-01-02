screen character_relationship_meter(npc_id, compact=False):
    $ friendship = character_friendship(npc_id)
    $ level = next(title for threshold, title in character_relationship_levels if friendship >= threshold)
    vbox:
        spacing 12
        hbox:
            spacing 12
            add Transform(game_art(character_heart), xysize=(42, 42), fit="contain") yalign 0.5
            text renpy.translate_string(level) size (31 if compact else 42) color "#FFF1C1" yalign 0.5
        bar:
            id "character_relationship_bar"
            value AnimatedValue(friendship, 100, delay=.38)
            xfill True
            ysize 18
            left_bar Solid("#FF88C9")
            right_bar Solid("#543455")
            thumb None
        text "{}%".format(friendship) id "character_relationship_value" size (28 if compact else 36) color "#FFC2E4"

screen character_relationship(npc_id):
    zorder 90
    frame:
        xalign 0.5
        ypos 32
        xsize 460
        padding (24, 15)
        background Solid("#21152BF5")
        vbox:
            spacing 10
            text character_name(npc_id):
                id "character_visit_name"
                size 35
                color "#FFF1C1"
            use character_relationship_meter(npc_id, compact=True)
            text (_("Разговор, угощение и игра занимают по 1 ч.") if npc_id in ("momo", "ironclad") else _("Разговор и угощение занимают по 1 ч.")):
                size 25
                color "#E9B2FF"

transform friendship_beat(gain):
    subpixel True
    easeout .16 zoom 1.22 yoffset (-9 if gain else 9)
    easein .22 zoom 1.0 yoffset 0

screen character_relationship_change(amount, npc_id, current):
    zorder 160
    $ accent = "#FF96CD" if amount > 0 else "#8BD9FF"
    frame:
        xcenter (1840 if renpy.get_screen("character_relationship") or renpy.get_screen("momo_relationship") else 1280)
        ypos 32
        xsize 570
        padding (26, 18)
        background modal_surface("#21152B", "#95638C", "#F0C48E")
        vbox:
            spacing 12
            hbox:
                spacing 18
                add Transform(game_art(character_heart), xysize=(54,54), fit="contain") at friendship_beat(amount > 0) yalign .5
                text character_name(npc_id) size 38 color "#FFF1C1" xsize 276 yalign .5
                text "{:+d}%".format(amount) id "relationship_change_number" size 46 bold True color accent yalign .5
            bar:
                value AnimatedValue(current, 100, delay=.38, old_value=current-amount)
                xfill True
                ysize 18
                left_bar Solid(accent)
                right_bar Solid("#543455")
                thumb None
    timer 1.25 action Hide("character_relationship_change")

screen character_profile(npc_id, in_visit=False, from_contacts=False):
    modal True
    zorder 151
    default tab = "profile"
    $ profile = character_profiles[npc_id]
    $ can_interact = in_visit and not from_contacts
    $ close = Return() if can_interact else Hide("character_profile")
    $ close_id = "character_contact_profile_close" if from_contacts else "player_panel_close"

    use nyra_player_panel(character_name(npc_id), _("Закрыть профиль"), close, (1640, 1090), close_id=close_id):
        hbox:
            xalign 0.5
            ypos 124
            spacing 16
            $ pages = [("profile", _("Профиль")), ("schedule", _("Расписание")), ("details", _("Подробности"))]
            if npc_id in combat_passives:
                $ pages = pages + [("abilities", _("Навыки"))]
            for tab_id, title in pages:
                textbutton title:
                    id ("character_profile_" + tab_id)
                    style "modal_button"
                    xysize (354, 100 if renpy.variant("touch") else 78)
                    text_xalign 0.5
                    text_size 38
                    selected (tab == tab_id)
                    action SetScreenVariable("tab", tab_id)

        fixed:
            pos (60, 224)
            xysize (1520, 806)
            if tab == "profile":
                $ portrait = character_portrait(npc_id)
                frame:
                    pos (26, 54)
                    xysize (414, 496)
                    padding (24, 24)
                    background modal_surface("#241833", "#90608C", "#FFD992")
                    if portrait:
                        add Transform(portrait, xysize=(366, 448), fit="contain") align (0.5, 0.5)
                    else:
                        text character_name(npc_id)[0] align (0.5, 0.5) size 132 color "#E9B2FF"

                if npc_id in arcana_native:
                    add ("images/ui/combat/"+magic_type(npc_id)+".svg") pos (338,444) xysize (84,84)
                if npc_id in companion_roles and squad_battle is None and (npc_id in squad_members or npc_id in squad_recruits()):
                    hbox:
                        pos (26,692)
                        spacing 12
                        textbutton _("Экипировка") id "profile_open_gear" style "modal_button" xysize (464,96) text_size 34 action Show("profile_gear",member=npc_id)
                        textbutton _("Развитие") id "profile_open_stats" style "modal_button" xysize (464,96) text_size 34 action Show("member_growth",owner=npc_id)
                        textbutton renpy.translate_string(_("Навыки · {}")).format(character_skill_points[npc_id]) id "profile_open_skills" style "modal_button" xysize (464,96) text_size 34 action Show("member_growth",owner=npc_id,open_skills=True)
                if npc_id in companion_roles:
                    vbox:
                        pos (26,570)
                        xsize 414
                        spacing 6
                        text class_caption(npc_id) size 30 color "#FFE2A3" xalign .5 text_align .5
                        text renpy.translate_string(_("Ур. {}")).format(member_level(npc_id)) size 30 color "#D7BCF6" xalign .5
                viewport:
                    pos (478, 36)
                    xysize (966, 640)
                    mousewheel True
                    draggable True
                    vbox:
                        xsize 948
                        spacing 18
                        text renpy.translate_string(profile["description"]) size 34 color "#FFF1DA"
                        use character_relationship_meter(npc_id)
                        if from_contacts and character_accepts_delivery(npc_id):
                            textbutton (_("Передать угощение") if character_can_act(npc_id, "gift") else _("Сегодня уже угощали")):
                                id "contact_send_food"
                                style "modal_action_button"
                                xfill True
                                sensitive character_can_act(npc_id, "gift")
                                action Show("character_food_picker", npc_id=npc_id, delivery=True)
                        elif can_interact and character_can_act(npc_id, "gift"):
                            textbutton _("Угостить едой"):
                                id "character_profile_gift"
                                style "modal_action_button"
                                xfill True
                                action Return("gift")
                        if npc_id in companion_roles:
                            $ values = squad_allied_stats(npc_id)
                            grid 3 3:
                                spacing 9
                                for stat, caption in nyra_stat_labels:
                                    $ short = {"matk":_("Маг. атака"),"mdef":_("Маг. защита"),"mana":_("Запас маны")}.get(stat,caption)
                                    frame:
                                        background Solid("#382944")
                                        xysize (308,64)
                                        padding (10,6)
                                        fixed:
                                            add combat_symbol("stats",stat) xysize (38,38) yalign .5
                                            text renpy.translate_string(short) xpos 46 yalign .5 size 24 color "#FBECD9"
                                            text str(values[stat]) align (1.,.5) size 28 color "#FFDA8B" bold True
            elif tab == "abilities":
                viewport:
                    id "profile_abilities_scroll"
                    pos (46,36)
                    xysize (1370,740)
                    draggable True
                    mousewheel True
                    vbox:
                        spacing 16
                        xsize 1350
                        text _("Приёмы можно применять вручную раз за бой. Выбранный талант также срабатывает автоматически.") size 30 color "#E7D5FA"
                        for skill, (title, description, base, effect) in combat_passives[npc_id].items():
                            $ active = combat_passive_selected(npc_id) == skill
                            $ accent = "#FFD789" if active else "#BFA7E6"
                            frame:
                                xsize 1350
                                background modal_surface("#37243D" if active else "#231932", "#584063", accent)
                                padding (24,18)
                                hbox:
                                    spacing 22
                                    add squad_passive_art(effect) xysize (90,90) yalign .5
                                    vbox:
                                        xsize 1170
                                        spacing 8
                                        hbox:
                                            spacing 24
                                            text renpy.translate_string(title) size 36 bold True color accent
                                            text renpy.translate_string(_("Ур. {}")).format(combat_passive_rank(skill)) size 30 color "#D9C5F2" yalign .5
                                            if active:
                                                text renpy.translate_string(_("Автосрабатывание · {}%")).format(combat_passive_chance(npc_id, skill)) size 29 color "#A8EBBE" yalign .5
                                        text renpy.translate_string(description) size 31 color "#FFF1DA"
                vbar:
                    style "nyra_inventory_scrollbar"
                    pos (1440,36)
                    xysize (32,740)
                    value YScrollValue("profile_abilities_scroll")
                    unscrollable "hide"
            elif tab == "schedule":
                if npc_id in character_schedules:
                    use character_profile_schedule(npc_id)
                else:
                    text _("Местоположение неизвестно.") align (0.5, 0.1) size 36 color "#FFF1C1"
            else:
                viewport:
                    pos (46, 44)
                    xysize (1410, 740)
                    mousewheel True
                    draggable True
                    id "profile_details_scroll"
                    vbox:
                        xsize 1330
                        spacing 18
                        text renpy.translate_string(profile["details"] or profile["description"]) size 38 color "#FFF1C1"
                        if npc_id == "aurelia" and aurelia_night_seen:
                            text renpy.translate_string(profile["revealed_details"]) size 35 color "#E9B2FF"
                        $ tasted = character_tasted_food.get(npc_id, {})
                        hbox:
                            spacing 14
                            for affinity, heading, tint, widget in (("liked", _("Любимая еда"), "#A8EBBE", "character_favorite_food"), ("neutral", _("Нейтральная еда"), "#FFDA90", "character_neutral_food"), ("disliked", _("Нелюбимая еда"), "#FFA1A8", "character_disliked_food")):
                                $ foods = [key for key, taste in tasted.items() if taste == affinity and key in item_database]
                                frame:
                                    xsize 434
                                    padding (20, 20)
                                    background modal_surface("#231932", "#584063", tint)
                                    vbox:
                                        spacing 14
                                        text heading id widget size 34 color tint bold True
                                        if not foods:
                                            text _("Пока неизвестно") size 29 color "#C5B4D2"
                                        for food in foods:
                                            hbox:
                                                spacing 12
                                                use kitchen_item_picture(food, 62)
                                                text renpy.translate_string(item_database[food]["name"]) xsize 318 yalign .5 size 30 color "#FFF1DA" substitute False
                        if profile.get("materials"):
                            text _("Любимые материалы") size 39 color "#9BDFFF" bold True
                            text ", ".join(renpy.translate_string(item_database[key]["name"]) for key in profile["materials"]) size 35 color "#FFF1C1" substitute False


                vbar:
                    style "nyra_inventory_scrollbar"
                    pos (1440, 44)
                    xysize (32, 740)
                    value YScrollValue("profile_details_scroll")
                    unscrollable "hide"

screen profile_gear(member):
    modal True
    zorder 164
    default gear_sheet = {"equipment_slot":None,"equipment_selected":None}
    use nyra_player_panel(squad_display_name(member),_("Закрыть"),Hide("profile_gear"),(2180,1260)):
        use nyra_equipment_contents(gear_sheet,2180,1260,member)

screen character_profile_schedule(npc_id):
    $ hours, rooms = character_schedules[npc_id]
    $ today = calendar_weekday()
    $ active_slot = character_meeting_slot(npc_id)
    $ current_room = character_current_room(npc_id)
    if npc_id == "aurelia" and academy_aurelia_at_table():
        $ current_room = "dining_hall"
    $ cell_width = (1480 - 220) // len(hours)
    if current_room:
        $ place = renpy.translate_string(location_database[current_room]["name"])
        $ status = renpy.translate_string(_("Сейчас · {room}")).format(room=place)
    else:
        $ next_meeting = character_next_meeting(npc_id)
        if next_meeting:
            $ day, hour, room = next_meeting
            $ day_name = renpy.translate_string(academy_weekdays[day])
            $ place = renpy.translate_string(location_database[room]["name"])
            $ status = renpy.translate_string(_("Следующая встреча · {day}, {hour:02d}:00 · {room}")).format(day=day_name, hour=hour, room=place)
        else:
            $ status = renpy.translate_string(_("Местоположение неизвестно."))

    vbox:
        xalign 0.5
        xsize 1480
        spacing 8
        hbox:
            null width 220
            for start, end in hours:
                fixed:
                    xysize (cell_width, 46)
                    text "{:02d}:00–{:02d}:00".format(start, end) align (0.5, 0.5) size (24 if len(hours) > 4 else 31) color "#FFF1C1"
        for weekday, day_rooms in enumerate(rooms):
            fixed:
                xysize (1480, 62)
                add Solid("#482445" if weekday == today else "#25192D")
                hbox:
                    fixed:
                        xysize (220, 62)
                        text renpy.translate_string(academy_weekdays[weekday]) xpos 15 yalign 0.5 size 30 color "#FFF1C1"
                    for slot, room in enumerate(day_rooms):
                        fixed:
                            xysize (cell_width, 62)
                            if room and weekday == today and slot == active_slot:
                                add Solid("#67365B")
                            text (renpy.translate_string(location_database[room]["name"]) if room else "—"):
                                align (0.5, 0.5)
                                text_align 0.5
                                xmaximum (cell_width - 16)
                                size (24 if len(hours) > 4 else 30)
                                color "#FFF1C1"
        text "{:02d}:00 · {}".format(game_calendar["hour"], status):
            id "character_schedule_status"
            xalign 0.5
            size 32
            color "#FFF1C1"
            substitute False


screen character_gift_reply(npc_id, line):
    modal True
    zorder 155
    $ close = Hide("character_gift_reply")
    use nyra_player_panel(character_name(npc_id), _("Закрыть"), close, (1560, 750)):
        vbox:
            pos (120, 180)
            xsize 1320
            spacing 32
            text renpy.translate_string(line) size 46 color "#FFF1C1" substitute False
            use character_relationship_meter(npc_id, compact=True)
        textbutton _("Закрыть"):
            id "gift_reply_close"
            style "modal_action_button"
            xsize 520
            align (0.5, 1.0)
            yoffset -72
            action close

screen character_food_picker(npc_id, delivery=False):
    modal True
    zorder 154
    default selected_food = None
    $ food = [item_id for item_id, item in item_database.items() if item.get("edible") and inventory_has(item_id)]
    $ title = renpy.translate_string(_("Угощение · {name}")).format(name=character_name(npc_id))
    $ slot_size = 184 if renpy.variant("touch") else 176

    $ close = Hide("character_food_picker") if delivery else Return()
    use nyra_player_panel(title, _("Закрыть"), close, (1480, 1120)):
        if food:
            vpgrid:
                id "character_food_grid"
                pos (78, 172)
                xysize (slot_size * 3 + 74, 786)
                cols 3
                allow_underfull True
                spacing 14
                mousewheel True
                draggable True
                for item_id in food:
                    $ picked = selected_food == item_id
                    button:
                        id ("character_food_" + item_id)
                        xysize (slot_size, slot_size)
                        padding (0, 0)
                        style "modal_button"
                        selected picked
                        alt renpy.translate_string(item_database[item_id]["name"])
                        action SetScreenVariable("selected_food", item_id)
                        use inventory_slot((item_id, 1), show_drag_handle=False, slot_size=slot_size,
                                           amount_label="×{}".format(inventory_ingredient_portions(item_id)))

            vbar:
                style "nyra_inventory_scrollbar"
                pos (slot_size * 3 + 124, 172)
                xysize (32, 786)
                value YScrollValue("character_food_grid")
                unscrollable "hide"
            frame:
                pos (745, 172)
                xysize (650, 730)
                padding (28, 30)
                background Solid("#211228")
                if selected_food:
                    vbox:
                        spacing 26
                        viewport:
                            xysize (544, 482)
                            mousewheel True
                            draggable True
                            id "gift_description"
                            vbox:
                                xsize 540
                                spacing 22
                                use inventory_item_details(selected_food, 42, 31)
                                $ known = character_known_food_affinity(npc_id, selected_food)
                                if known:
                                    $ delta = character_friendship_delta(npc_id, character_gift_points[known])
                                    text renpy.translate_string(_("{amount:+d} п. п. к отношениям")).format(amount=delta):
                                        id "character_food_preview"
                                        size 35
                                        color ("#FFB0A8" if delta < 0 else "#BEE9AE")
                                else:
                                    text _("Реакция пока неизвестна.") id "character_food_preview" size 34 color "#E0C9EB"
                        textbutton _("Угостить"):
                            id "character_food_confirm"
                            style "modal_primary_button"
                            xfill True
                            action (Function(character_send_food, npc_id, selected_food) if delivery else Return(selected_food))
                    vbar:
                        style "nyra_inventory_scrollbar"
                        xalign 1.0
                        xysize (32, 482)
                        value YScrollValue("gift_description")
                        unscrollable "hide"
                else:
                    text _("Выбери еду из инвентаря.") size 36 color "#FFF1C1"
        else:
            text _("В инвентаре нет еды для угощения.") align (0.5, 0.5) size 37 color "#FFF1C1"

screen momo_relationship():
    use character_relationship("momo")
