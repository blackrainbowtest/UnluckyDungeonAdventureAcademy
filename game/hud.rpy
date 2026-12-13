#   ____  ____  _     ___ _____ ____  _   _    _    ____  ____    ____ _____ _   _ ____ ___ ___  
#  / ___||  _ \| |   |_ _|_   _/ ___|| | | |  / \  |  _ \|  _ \  / ___|_   _| | | |  _ \_ _/ _ \ 
#  \___ \| |_) | |    | |  | | \___ \| |_| | / _ \ | |_) | | | | \___ \ | | | | | | | | | | | | |
#   ___) |  __/| |___ | |  | |  ___) |  _  |/ ___ \|  _ <| |_| |  ___) || | | |_| | |_| | | |_| |
#  |____/|_|   |_____|___| |_| |____/|_| |_/_/   \_\_| \_\____/  |____/ |_|  \___/|____/___\___/ 

# /* ******************************************************************************************************** */
# /*                                                                                                          */
# /*   File: C:\renpy\games\UnluckyDungeonAdventureAcademy\game\hud.rpy                                       */
# /*                                                        /\_/\                                             */
# /*                                                       ( •.• )                                            */
# /*   By: unluckydungeonadventure.gmail.com                > ^ <                                             */
# /*                                                                                                          */
# /*   Created: 2026/11/29 15:19:11 by UDA                                                                    */
# /*   Updated: 2026/11/29 15:19:11 by UDA                                                                    */
# /*                                                                                                          */
# /* ******************************************************************************************************** */

default hud_collapsed = False


screen hud(story_mode=False, location_title=None):
    if not main_menu and not _menu:
        # The dialogue window can already be visible during its opening transition.
        $ dialogue_visible = any(renpy.get_screen(name) is not None for name in ("say", "choice", "nvl"))
        $ dialogue_active = dialogue_visible or renpy.get_mode() in ("say", "menu", "nvl", "nvl_menu")
        $ eye_path = "images/ui/hud/eye_closed.png" if hud_collapsed else "images/ui/hud/eye_open.png"
        $ eye_size = (128, 128) if renpy.variant("touch") else (96, 96)
        $ guests = () if story_mode else dormitory_guests(world_state["current_location"])

        for index, guest in enumerate(guests):
            $ sprite, title, visit = dormitory_guest_details[guest]
            if not renpy.showing(sprite):
                imagebutton:
                    id (guest + "_in_room")
                    idle (sprite + " neutral")
                    xcenter (850 if len(guests) > 1 and index == 0 else 1530)
                    yalign 1.0
                    focus_mask True
                    alt title
                    action Jump(visit)
                    sensitive not dialogue_active

        imagebutton:
            idle Transform(eye_path, xysize=eye_size)
            hover Transform(eye_path.removesuffix(".png") + "_hover.png", xysize=eye_size)
            xalign 1.0
            yalign 0.0
            offset (-32, 32)
            alt (_("Показать HUD") if hud_collapsed else _("Скрыть HUD"))
            action ToggleVariable("hud_collapsed")
            sensitive not dialogue_active

        if not hud_collapsed:
            use hud_calendar(location_title, show_location=renpy.get_screen("combat_enemy_hud") is None)

            $ avatar_path = nyra_avatars.get(player["avatar"])
            $ max_hp = player.get("max_hp", player_start_max_hp)
            $ max_mp = player.get("max_mp", player_start_max_mp)

            fixed:
                xysize (2059, 573)
                at Transform(pos=(32, 32), zoom=0.4)

                # Use panel-native coordinates and put its decorative frame over the portrait.
                add Transform("images/ui/hud/hud_panel_avatar_bg.png", xysize=(488, 488)):
                    pos (55, 45)

                if avatar_path:
                    add Transform(avatar_path, xysize=(488, 488), fit="contain"):
                        pos (55, 45)

                add "images/ui/hud/hud_panel.png"

                button:
                    id "hud_profile"
                    pos (55, 45)
                    xysize (488, 488)
                    background None
                    hover_background Solid("#E9B2FF18")
                    alt _("Профиль Найры")
                    action Show("nyra_character_sheet", initial_tab="profile")
                    sensitive not dialogue_active

                hbox:
                    pos (625, 120)
                    yanchor 0.5
                    spacing 32

                    add Transform(
                        Text(player["name"], font=gui.name_text_font, size=56,
                             bold=True, color="#E9B2FF", substitute=False, layout="nobreak"),
                        xysize=(840, 76), fit="scale-down",
                    ) yalign 0.5

                    hbox:
                        yalign 0.5
                        spacing 18

                        for capsule in energy_capsules():
                            add Transform(
                                "images/ui/hud/energy/energy_" + capsule + ".png",
                                xysize=(34, 76),
                            )

                use hud_resource_bar("hp", 250, player.get("hp", max_hp), max_hp)
                use hud_resource_bar("mp", 386, player.get("mp", max_mp), max_mp)

            $ shortcut_size = (128, 128) if renpy.variant("touch") else (120, 120)
            hbox:
                pos (32, 288)
                spacing 32

                for icon, title, shortcut in (
                    ("hud_map.png", _("Карта"), Show("world_map", story_mode=story_mode)),
                    ("hud_inventory.png", _("Инвентарь"), Show("nyra_character_sheet", initial_tab="inventory")),
                    ("hud_skills.png", _("Навыки"), Show("nyra_character_sheet", initial_tab="skills")),
                    ("hud_courtyard.png", _("Главный двор"), None),
                ):
                    $ icon_path = "images/ui/hud/" + icon
                    $ icon_image = Transform(icon_path, xysize=shortcut_size)
                    imagebutton:
                        id icon.removesuffix(".png")
                        idle icon_image
                        hover Transform(icon_path.removesuffix(".png") + "_hover.png", xysize=shortcut_size)
                        insensitive icon_image
                        alt title
                        action shortcut
                        sensitive (shortcut is not None and not dialogue_active)

        if day_01_completed and not story_mode and not dialogue_active:
            use academy_activity_buttons(guests)


screen academy_activity_buttons(guests):
    $ location = world_state["current_location"]
    $ period = game_calendar["time_of_day"]
    $ in_room = location == "dormitory_5" and player.get("room_access")
    $ touch = renpy.variant("touch")
    $ travel_width = 710 if touch else 620

    vbox:
        xalign 1.0
        xoffset (-60 if touch else -36)
        ycenter 0.5
        xsize travel_width
        spacing (13 if touch else 10)

        for guest in guests:
            $ _sprite, title, visit = dormitory_guest_details[guest]
            textbutton title:
                id (guest + "_visit")
                style "location_activity_button"
                action Jump(visit)

        if location in ("academy_courtyard", "training_grounds"):
            use travel_button("academy_routes", _("Маршруты по академии"), Show("world_map"), travel_width)

        if location == "academy_courtyard":
            textbutton _("Лавка экспедиций"):
                id "expedition_trade"
                style "location_activity_button"
                action Jump("expedition_trader")

        if location == "academy_hall":
            textbutton _("Магазин академии"):
                id "academy_trade"
                style "location_activity_button"
                action Jump("academy_trader")
            textbutton _("Доска заданий"):
                id "academy_order"
                style "location_activity_button"
                sensitive academy_location_available("quest_board")
                action Jump("academy_slime_order")
        elif location == "academy_forge":
            textbutton _("Поговорить с Айронклад"):
                id "ironclad_visit"
                style "location_activity_button"
                action Jump("ironclad_visit")
        elif location == "academy_alchemy":
            textbutton _("Алхимический стол"):
                id "academy_use_alchemy"
                style "location_activity_button"
                action Jump("academy_use_alchemy")
        elif location == "academy_classroom":
            $ lesson = academy_current_lesson()
            $ lesson_scene = academy_lesson_scenes.get(lesson[2]) if lesson else None
            if lesson_scene:
                textbutton _("Посетить урок"):
                    id "academy_visit_lesson"
                    style "location_activity_button"
                    action Jump(lesson_scene)
            elif day_02_short_break_pending():
                textbutton _("Перемена с Момо"):
                    style "location_activity_button"
                    action Jump("day_02_short_break")
        elif location == "dining_hall":
            textbutton _("Купить обед"):
                id "academy_lunch_buy"
                style "location_activity_button"
                action Jump("academy_cafeteria_buy")
            textbutton _("Сесть за стол"):
                id "academy_lunch_sit"
                style "location_activity_button"
                action Jump("academy_cafeteria_sit")
            if academy_lunch_is_open():
                use academy_lunch_wait_button(Jump("academy_cafeteria_wait"))
        elif location == "quest_board":
            textbutton _("Посмотреть заказ"):
                id "academy_route_order"
                style "location_activity_button"
                action Jump("academy_slime_order")
        elif location == "training_grounds":
            use academy_dungeon_tiles(training_permit and period in ("day", "evening"), touch)
            if training_permit and period == "morning":
                fixed:
                    xysize (travel_width, 180 if touch else 154)
                    use academy_dungeon_tile("academy_wait_until_noon", _("Дождаться 12:00"),
                        Jump("academy_wait_until_noon"), 122 if touch else 108, touch, symbol="12:00")
            elif not training_permit:
                textbutton _("Инструктаж"):
                    id "training_briefing"
                    style "location_activity_button"
                    action Jump("academy_practice_briefing")
            if training_waiting_slime:
                textbutton _("Забрать добычу"):
                    id "training_claim"
                    style "location_activity_button"
                    action Jump("training_claim_loot")
            if starter_cave_waiting_loot:
                textbutton _("Забрать предметы у инструктора"):
                    id "starter_cave_claim"
                    style "location_activity_button"
                    action Jump("starter_cave_claim_loot")
        elif location == "dormitory_5_corridor":
            use travel_button("corridor_nyra_room", _("Комната Найры"),
                              [SetDict(world_state, "current_location", "dormitory_5"), Jump("academy_location")],
                              travel_width, enabled=bool(player.get("room_access")))
            for room_id, room in dormitory_5_shared_rooms.items():
                use travel_button("corridor_" + room_id, room["name"],
                                  [SetDict(world_state, "current_location", room_id), Jump("academy_location")], travel_width)
            use travel_button("corridor_courtyard", _("Выйти на площадь академии"),
                              [SetDict(world_state, "current_location", "academy_courtyard"), Jump("academy_location")],
                              travel_width, direction="exit")
        elif location in dormitory_5_shared_rooms:
            if location == "dormitory_5_kitchen" and day_02_breakfast_cooked:
                textbutton _("Кухонный столик"):
                    id "kitchen_counter"
                    style "location_activity_button"
                    action Jump("dormitory_5_cook")
            use travel_button("shared_room_to_corridor", _("Выйти в коридор"),
                              [SetDict(world_state, "current_location", "dormitory_5_corridor"), Jump("academy_location")],
                              travel_width, direction="exit")
        elif in_room:
            if period == "morning" and "training_grounds" not in world_state["unlocked_locations"]:
                use travel_button("room_to_class", _("В главный корпус"),
                                  [SetDict(world_state, "current_location", "academy_hall"), Jump("academy_location")], travel_width)
        for title, destination in academy_building_links.get(location, ()):
            $ available = destination is not None and (destination not in academy_lesson_unlocks or academy_location_available(destination))
            $ travel_action = [SetDict(world_state, "current_location", destination), Jump("academy_location")] if available else None
            $ direction = "exit" if destination == "academy_courtyard" or (destination == "academy_hall" and location != "academy_courtyard") else "enter"
            if location == "academy_hall" and destination == "academy_left_wing":
                $ direction = "left"
            use travel_button("academy_to_" + destination if destination else None, title, travel_action,
                              travel_width, direction=direction, enabled=available)

        if academy_courtyard_return_available(location):
            use travel_button("academy_route_return", _("Выйти на площадь академии"),
                              [SetDict(world_state, "current_location", "academy_courtyard"), Jump("academy_location")],
                              travel_width, direction="exit")

    if in_room:
        use nyra_room_actions()
    elif location == "academy_classroom":
        use academy_timetable(lesson)


screen academy_dungeon_tiles(open_now, touch):
    $ tile_size = 232 if touch else 212

    grid 2 2:
        xalign 0.5
        spacing (18 if touch else 14)

        use academy_dungeon_tile("training_entry", _("Учебное подземелье"),
            Jump("training_dungeon_entry") if open_now else None, tile_size, touch,
            picture="images/locations/training_dungeon.png")
        use academy_dungeon_tile("starter_cave_entry", _("Начальная пещера"),
            Jump("starter_cave_entry") if open_now else None, tile_size, touch,
            picture="images/locations/starter_cave_entrance.png")
        use academy_dungeon_tile("toxic_dungeon", _("Токсичное подземелье"),
            None, tile_size, touch, tint="#263B2B")
        use academy_dungeon_tile("lava_dungeon", _("Лавовое подземелье"),
            None, tile_size, touch, tint="#4D2929")


screen academy_dungeon_tile(tile_id, title, tile_action, tile_size, touch,
                           picture=None, symbol=None, tint="#382A49"):
    $ available = tile_action is not None
    $ inner_size = tile_size - 12
    $ caption_width = (360 if symbol else tile_size)

    vbox:
        xalign 0.5
        spacing 4

        button:
            id tile_id
            style "inventory_action_button"
            xalign 0.5
            xysize (tile_size, tile_size)
            padding (6, 6)
            alt title
            action tile_action
            sensitive available

            fixed:
                xysize (inner_size, inner_size)
                add Solid(tint)
                if picture:
                    # Both entrance backgrounds are 1672 by 941.
                    add Transform(Transform(picture, crop=(365, 0, 941, 941), crop_relative=False),
                                  xysize=(inner_size, inner_size))
                if symbol:
                    text symbol:
                        align (0.5, 0.5)
                        size (33 if touch else 29)
                        bold True
                        color "#FFF1C1"
                if not available:
                    add Solid("#17101D66")
                    add Transform("images/ui/hud/ui_lock.png", xysize=(76, 76), fit="contain"):
                        align (0.5, 0.5)

        text title:
            xysize (caption_width, (50 if touch else 42) if symbol else (72 if touch else 64))
            xalign 0.5
            textalign 0.5
            size (30 if touch else 26)
            color ("#FFF1C1" if available else "#D9CADF")
            outlines [(2, "#17101D", 0, 0)]


screen academy_routes():
    modal True
    zorder 150
    $ touch = renpy.variant("touch")
    $ panel_size = (2070, 1220) if touch else (1670, 1060)
    $ route_width = 943 if touch else 743
    $ grid_width, grid_height = (route_width * 2 + 14, 848 if touch else 714)
    $ close_routes = Hide("academy_routes")

    use nyra_player_panel(_("Маршруты по академии"), _("Закрыть"), close_routes, panel_size):
        vpgrid:
            id "academy_routes_grid"
            cols 2
            spacing 14
            pos (70, 150)
            xysize (grid_width, grid_height)
            mousewheel True
            draggable True

            for route_id in (route for route in academy_courtyard_destinations if route != world_state["current_location"]):
                $ route = location_database[route_id]
                $ destination = route.get("map_destination", route_id)
                $ available = academy_location_available(route_id)
                use travel_button("academy_route_" + route_id, route["name"],
                                  [close_routes, SetDict(world_state, "current_location", destination), Jump("academy_location")],
                                  route_width, enabled=available)

        vbar:
            style "nyra_inventory_scrollbar"
            pos (78 + grid_width, 150)
            xysize (36, grid_height)
            unscrollable "hide"
            value YScrollValue("academy_routes_grid")

        fixed:
            xalign 0.5
            ypos (panel_size[1] - 150)
            xysize (304, 104)
            use travel_button("academy_routes_back", _("Назад"), close_routes, 304, direction="exit")


screen academy_timetable(lesson):
    $ today = calendar_weekday()
    $ next_day, next_start, next_end, next_subject = academy_next_lesson()
    $ next_lesson_text = renpy.translate_string(_("Ближайшее занятие: {day}, {start:02d}:00–{end:02d}:00 · {subject}"))
    $ time_headers = ["{:02d}:00–{:02d}:00".format(start, end) for start, end in academy_lesson_hours]

    frame:
        id "academy_timetable"
        xalign 0.32
        ypos 430
        padding (32, 24)
        background Solid("#21152BF5")

        vbox:
            spacing 16
            text _("Расписание на неделю") size 46 color "#FFF1C1"

            use academy_timetable_row([_("День недели")] + time_headers, "#E9B2FF")

            for weekday, subjects in enumerate(academy_weekly_schedule):
                $ text_color = "#FFF1C1" if weekday == today else "#E9DCEF"
                $ day_subjects = [academy_subject_names[subject] for subject in subjects] or [_("Выходной")]
                frame:
                    xsize 1370
                    padding (0, 8)
                    background (Solid("#59345F") if weekday == today else None)
                    use academy_timetable_row([academy_weekdays[weekday]] + day_subjects, text_color, weekday == today)

            text academy_classroom_status(lesson) id "academy_classroom_status" size 36 color "#FFF1C1"
            text next_lesson_text.format(
                day=renpy.translate_string(academy_weekdays[next_day]),
                start=next_start, end=next_end,
                subject=renpy.translate_string(academy_subject_names[next_subject])
            ) xmaximum 1370 size 32 color "#E9DCEF"
            $ break_times = renpy.translate_string(_("{0:02d}:00–{1:02d}:00 · короткая перемена     {2:02d}:00–{3:02d}:00 · обеденная перемена     С {4:02d}:00 · свободное время"))
            text break_times.format(
                academy_lesson_hours[0][1], academy_lesson_hours[1][0],
                academy_lesson_hours[1][1], academy_lesson_hours[2][0],
                academy_lesson_hours[2][1]
            ):
                xmaximum 1370
                size 25
                color "#E9DCEF"


screen academy_timetable_row(cells, text_color, current_day=False):
    hbox:
        for index, cell in enumerate(cells):
            fixed:
                xysize ((290 if index == 0 else 360), 42)
                text renpy.translate_string(cell):
                    yalign 0.5
                    size 32
                    color text_color
                    bold (current_day and index == 0)


screen nyra_room_actions():
    $ touch_layout = renpy.variant("touch")
    if touch_layout:
        $ positions = ((700, 1000), (1860, 1000), (700, 1212), (1860, 1212))
    else:
        # Stagger the labels for the two objects that sit close together.
        $ positions = ((245, 1130), (590, 1234), (1190, 1130), (2180, 1130))

    $ door_width = 1072 if touch_layout else 438
    fixed:
        xcenter positions[0][0]
        ypos positions[0][1]
        xysize (door_width, 106)
        use travel_button("room_door", _("Выйти в коридор"),
                          [SetDict(world_state, "current_location", "dormitory_5_corridor"), Jump("academy_location")],
                          door_width, direction="exit")

    for index, (button_id, title, room_action) in enumerate((
        ("room_bookshelf", _("Книжная полка"), None),
        ("room_bed", _("Кровать"), Jump("academy_room_rest")),
        ("room_computer", _("Компьютер"), Show("monster_encyclopedia")),
    ), start=1):
        textbutton title:
            id button_id
            style "dormitory_action_button"
            xcenter positions[index][0]
            ypos positions[index][1]
            xsize (1072 if touch_layout else None)
            action room_action
            sensitive (room_action is not None)


style dormitory_action_button is academy_activity_button:
    insensitive_background Solid("#21152BE8")

style dormitory_action_button:
    variant "touch"
    yminimum 180

style dormitory_action_button_text is academy_activity_button_text:
    insensitive_color "#B6A5BF"
    align (0.5, 0.5)

style dormitory_action_button_text:
    variant "touch"
    size 58


style academy_activity_button is button:
    xalign 1.0
    yminimum 76
    padding (24, 12)
    background Solid("#21152BE8")
    hover_background Solid("#67365B")
    insensitive_background Solid("#21152BE8")

style academy_activity_button_text is button_text:
    size 42
    color "#FFF1C1"
    insensitive_color "#B6A5BF"

style location_activity_button is academy_activity_button:
    xfill True
    yminimum 78
    padding (24, 12)

style location_activity_button_text is academy_activity_button_text:
    size 34

style location_activity_button:
    variant "touch"
    yminimum 100

style location_activity_button_text:
    variant "touch"
    size 38


screen hud_calendar(location_title=None, show_location=True):
    $ touch_layout = renpy.variant("touch")
    $ date_format = renpy.translate_string(_("День {day} · Месяц {month}"))
    $ date = date_format.format(day=game_calendar["day"], month=game_calendar["month"])
    $ weekday = renpy.translate_string(academy_weekdays[calendar_weekday()])
    $ current_title = location_title
    if current_title is None:
        $ current_location = world_state["current_location"]
        if current_location == "dormitory_5" and player.get("room_access"):
            $ current_title = _("Комната Найры")
        else:
            $ current_title = location_database[current_location]["name"]

    frame:
        xalign 0.5
        ypos 32
        xsize 590
        padding (24, 14)
        background Solid("#21152BE8")

        vbox:
            xalign 0.5
            spacing 4

            add Transform(
                Text("{} · {}".format(weekday, date), size=(42 if touch_layout else 36),
                     color="#FFF1C1", substitute=False, layout="nobreak"),
                xysize=(542, 52 if touch_layout else 44), fit="scale-down",
            ):
                id "calendar_date"
                xalign 0.5

            hbox:
                xalign 0.5
                spacing 18

                text "{:02d}:00".format(game_calendar["hour"]):
                    id "calendar_time"
                    yalign 0.5
                    size (48 if touch_layout else 40)
                    bold True
                    color "#FFF1C1"

                text renpy.translate_string(calendar_period_names[game_calendar["time_of_day"]]):
                    id "calendar_period"
                    yalign 0.5
                    size (42 if touch_layout else 34)
                    color "#E9B2FF"

    if show_location:
        frame:
            xpos (config.screen_width // 2 + 315)
            ypos 32
            xsize 760
            yminimum (142 if touch_layout else 122)
            padding (24, 14)
            background Solid("#21152BE8")

            text renpy.translate_string(current_title):
                id "calendar_location"
                align (0.5, 0.5)
                text_align 0.5
                size (46 if touch_layout else 38)
                color "#FFF1C1"


screen combat_enemy_hud(monster_id):
    $ enemy = combat_enemy or dungeon_enemies[monster_id]
    $ short_name = combat_enemy_short_names.get(monster_id, enemy.get("short_name", enemy["name"]))
    if combat_timeline is not None:
        frame:
            id "combat_turn_order"
            xalign 0.5
            ypos 178
            padding (16, 10)
            background Solid("#211229EF")
            hbox:
                spacing 12
                for index, actor in enumerate(dungeon_turn_preview()):
                    if index:
                        text "›" size 31 color "#E3C3E8" yalign 0.5
                    text renpy.translate_string(_("Найра") if actor == "nyra" else short_name):
                        size (33 if renpy.variant("touch") else 28)
                        color ("#FFD891" if index == 0 else "#FFF1C1")
                        bold (index == 0)
                        yalign 0.5

    if not main_menu and not _menu and not hud_collapsed:
        $ label = renpy.translate_string(_("{name} · Ур. {level}"))
        $ name = label.format(name=encyclopedia_name(monster_id), level=enemy.get("level", dungeon_enemies[monster_id]["level"]))
        $ portrait = encyclopedia_art + monster_id + ".png"

        fixed:
            xysize (2059, 573)
            at Transform(xalign=1.0, xoffset=-160, ypos=32, zoom=0.4)

            add Transform("images/ui/hud/hud_panel_avatar_bg.png", xysize=(488, 488), xzoom=-1.0) pos (1516, 45)
            if renpy.loadable(portrait):
                add Transform(portrait, xysize=(488, 488), fit="contain") pos (1516, 45)
            else:
                text name[:1]:
                    id "enemy_hud_portrait_placeholder"
                    xcenter 1760
                    ycenter 289
                    font gui.name_text_font
                    size 230
                    bold True
                    color "#E9B2FF"
            add Transform("images/ui/hud/hud_panel.png", xzoom=-1.0)

            add Transform(
                Text(name, font=gui.name_text_font, size=56, bold=True,
                     color="#E9B2FF", substitute=False, layout="nobreak"),
                xysize=(1200, 76), fit="scale-down",
            ):
                pos (223, 120)
                yanchor 0.5

            use hud_resource_bar("hp", 250, combat_hp, enemy["hp"], mirrored=True)
            $ arm_max_hp = dungeon_enemies[monster_id].get("arm_hp")
            if arm_max_hp:
                if enemy.get("mp"):
                    use hud_resource_bar("mp", 386, combat_mp, enemy["mp"], mirrored=True)
                if monster_id == "stone_guardian":
                    $ arm_status = _("Каменная рука · [combat_arm_hp]/[arm_max_hp]") if combat_arm_hp else _("Каменная рука сломана")
                else:
                    $ arm_status = "{} · {}/{}".format(renpy.translate_string(dungeon_part_name(enemy)), combat_arm_hp, arm_max_hp)
                text arm_status:
                    id "enemy_hud_arm_status"
                    xpos 223
                    ycenter (507 if enemy.get("mp") else 411)
                    font gui.name_text_font
                    size (44 if enemy.get("mp") else 60)
                    color "#FFF1C1"
            else:
                use hud_resource_bar("mp", 386, combat_mp, enemy.get("mp", 0), mirrored=True)


screen hud_resource_bar(resource, y, current, maximum, mirrored=False):
    $ asset = "images/ui/hud/hud_" + resource
    $ prefix = "enemy_hud_" if mirrored else "hud_"
    $ xzoom = -1.0 if mirrored else 1.0

    add Transform(asset + "_icon.png", xzoom=xzoom) pos ((1311 if mirrored else 625), y - 13)

    fixed:
        pos ((205 if mirrored else 755), y)
        xysize (1099, 97)

        fixed:
            xysize (1099, 97)
            at Transform(xzoom=xzoom)
            add (asset + "_bg.png")

            bar:
                id (prefix + resource + "_bar")
                style "hud_resource_bar"
                value StaticValue(current, max(1, maximum))
                left_bar (asset + "_fill.png")

        text "{} / {}".format(current, maximum):
            id (prefix + resource + "_value")
            align (0.5, 0.5)
            size 72
            bold True
            color "#FFF8E8"
            outlines [(5, "#160D22", 0, 0)]


style hud_resource_bar is bar:
    xysize (1099, 97)
    right_bar Null(1099, 97)
    bar_resizing False
    fore_gutter 0
    aft_gutter 0
    thumb None
    thumb_shadow None
