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

init python:
    def dialogue_ui_active():
        return (any(renpy.get_screen(name) is not None for name in ("say", "choice", "nvl"))
                or renpy.get_mode() in ("say", "menu", "nvl", "nvl_menu"))

    def exploration_ui_active():
        return (not main_menu and not _menu
                and not kitchen_open and not any(renpy.get_screen(name) for name in ("academy_quests", "academy_timetable_panel", "nyra_inventory", "nyra_character_sheet", "world_map"))
                and squad_battle is None and not dialogue_ui_active())


    def academy_room_interactions(location, period, guests):
        if momo_morning_stage:
            if momo_morning_stage == "cook" and location == "dormitory_5_kitchen":
                return [("kitchen_counter", _("Кухонный столик"), Jump("dormitory_5_cook"))]
            return []
        activities = [(guest + "_visit", dormitory_guest_details[guest][1], Jump(dormitory_guest_details[guest][2]))
                      for guest in guests]
        if location == "dormitory_5" and player.get("room_access"):
            activities.extend((
                ("room_bed", _("Кровать"), Jump("academy_room_rest")),
                ("room_computer", _("Компьютер"), Show("monster_encyclopedia")),
                ("room_bookshelf", _("Книжная полка"), None),
            ))
        elif location == "dormitory_5_kitchen" and day_02_breakfast_cooked:
            activities.append(("kitchen_counter", _("Кухонный столик"), Jump("dormitory_5_cook")))
        elif location == "academy_courtyard":
            activities.append(("expedition_trade", _("Лавка экспедиций"), Jump("expedition_trader")))
        elif location == "academy_hall":
            activities.extend((
                ("academy_trade", _("Магазин академии"), Jump("academy_trader")),
                ("academy_order", _("Доска заданий"), Show("academy_quests") if academy_location_available("quest_board") else None),
            ))
        elif location == "academy_forge":
            activities.append(("ironclad_visit", _("Поговорить с Айронклад"), Jump("ironclad_visit")))
        elif location == "academy_alchemy":
            activities.append(("academy_use_alchemy", _("Алхимический стол"), Jump("academy_use_alchemy")))
        elif location == "academy_classroom":
            activities.append(("academy_timetable_open", _("Расписание"), Show("academy_timetable_panel")))
            lesson = academy_current_lesson()
            lesson_scene = academy_lesson_scenes.get(lesson[2]) if lesson else None
            if lesson_scene:
                activities.append(("academy_visit_lesson", _("Посетить урок"), Jump(lesson_scene)))
            elif day_02_short_break_pending():
                activities.append(("academy_short_break", _("Перемена с Момо"), Jump("day_02_short_break")))
        elif location == "dining_hall":
            activities.extend((
                ("academy_lunch_buy", _("Купить обед"), Jump("academy_cafeteria_buy")),
                ("academy_lunch_sit", _("Сесть за стол"), Jump("academy_cafeteria_sit")),
            ))
            if academy_lunch_is_open():
                activities.append(("academy_lunch_wait", _("Дождаться занятия"), Jump("academy_cafeteria_wait")))
        elif location == "quest_board":
            activities.append(("academy_route_order", _("Доска заданий"), Show("academy_quests")))
        elif location == "training_grounds":
            if training_permit and period == "morning":
                activities.append(("academy_wait_until_noon", _("Дождаться 12:00"), Jump("academy_wait_until_noon")))
            elif not training_permit:
                activities.append(("training_briefing", _("Инструктаж"), Jump("academy_practice_briefing")))
            if training_waiting_slime:
                activities.append(("training_claim", _("Забрать добычу"), Jump("training_claim_loot")))
            if starter_cave_waiting_loot:
                activities.append(("starter_cave_claim", _("Забрать предметы"), Jump("starter_cave_claim_loot")))
        return activities


screen hud(story_mode=False, location_title=None):
    if exploration_ui_active():
        $ eye_path = "images/ui/hud/eye_closed.png" if hud_collapsed else "images/ui/hud/eye_open.png"
        $ eye_size = (128, 128) if renpy.variant("touch") else (96, 96)
        $ guests = () if story_mode or momo_morning_stage else dormitory_guests(world_state["current_location"])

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

        imagebutton:
            idle Transform(eye_path, xysize=eye_size)
            hover Transform(eye_path.removesuffix(".png") + "_hover.png", xysize=eye_size)
            xalign 1.0
            yalign 0.0
            offset (-32, 32)
            alt (_("Показать HUD") if hud_collapsed else _("Скрыть HUD"))
            action ToggleVariable("hud_collapsed")
            sensitive (not momo_morning_stage)

        if not hud_collapsed or momo_morning_stage:
            use hud_calendar(location_title)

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
                    sensitive (not momo_morning_stage)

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
                    ("hud_quests.png", _("Задания"), Show("academy_quests", journal=True)),
                ):
                    $ tutorial_inventory = icon == "hud_inventory.png" and momo_morning_stage in ("drink", "eat")
                    $ shortcut_action = Jump("momo_morning_inventory") if tutorial_inventory else shortcut
                    $ icon_path = "images/ui/hud/" + icon
                    $ hover_path = icon_path.removesuffix(".png") + "_hover.png"
                    if renpy.loadable(icon_path):
                        imagebutton:
                            id icon.removesuffix(".png")
                            idle Transform(icon_path, xysize=shortcut_size)
                            hover Transform(hover_path if renpy.loadable(hover_path) else icon_path, xysize=shortcut_size)
                            at Transform(alpha=1.0 if tutorial_inventory else 0.9)
                            alt title
                            action shortcut_action
                            sensitive (not momo_morning_stage or tutorial_inventory)
                    else:
                        textbutton title:
                            id icon.removesuffix(".png")
                            style "inventory_action_button"
                            text_size 26
                            xysize shortcut_size
                            at Transform(alpha=0.9)
                            action shortcut_action
                            sensitive (not momo_morning_stage)

            if not story_mode and quest_tracked:
                use quest_tracker()

            if momo_morning_stage in ("drink", "eat"):
                text _("Момо · Открой сумку ↑"):
                    pos (184, 421)
                    size 30
                    color "#FFE29A"
                    outlines [(2, "#21152B")]

        if day_01_completed and not story_mode:
            use academy_activity_buttons(guests if not momo_morning_stage else ())


screen academy_activity_buttons(guests):
    $ location = world_state["current_location"]
    $ period = game_calendar["time_of_day"]
    $ touch = renpy.variant("touch")
    $ travel_width = 710 if touch else 620
    $ next_location = momo_morning_next_location() if momo_morning_stage else quest_next_step(location)
    $ travel_options = academy_travel_options(location)
    $ activities = academy_room_interactions(location, period, guests)
    $ suggested_action = quest_local_action(location) if not momo_morning_stage else "kitchen_counter" if momo_morning_stage == "cook" else None

    vbox:
        xalign 1.0
        xoffset (-60 if touch else -36)
        ycenter 0.5
        xsize travel_width
        spacing (13 if touch else 10)
        at Transform(alpha=0.9)

        if not momo_morning_stage and location in ("academy_courtyard", "training_grounds"):
            $ map_guided = next_location is not None and not any(destination == next_location and enabled
                                                               for _, _, destination, enabled, _ in travel_options)
            use travel_button("academy_routes", _("Маршруты по академии"), Show("world_map"), travel_width, guided=map_guided)

        for button_id, title, destination, enabled, direction in travel_options:
            $ guided = destination == next_location and next_location is not None
            $ travel_action = None
            if enabled:
                if momo_morning_stage in momo_morning_travel_reminders:
                    $ travel_action = Jump("momo_morning_remind_before_leaving")
                elif momo_morning_stage and next_location is not None and destination != next_location:
                    $ travel_action = Jump("momo_morning_wrong_way")
                else:
                    $ travel_action = [SetDict(world_state, "current_location", destination), Jump("academy_location")]
            use travel_button(button_id, title, travel_action, travel_width, direction=direction, enabled=enabled, guided=guided)

    if activities or (not momo_morning_stage and location == "training_grounds"):
        vbox:
            xalign 0.49
            ycenter 0.69
            spacing 16
            at Transform(alpha=0.9)

            if location == "training_grounds":
                use academy_dungeon_tiles(training_permit and period in ("day", "evening"), touch, suggested_action)
            if activities:
                $ tile_size = 170 if touch else 154
                for start in range(0, len(activities), 3):
                    hbox:
                        xalign 0.5
                        spacing 26
                        for button_id, title, activity in activities[start:start + 3]:
                            use academy_interaction_tile(button_id, title, activity, tile_size,
                                                         guided=(button_id == suggested_action))


screen academy_interaction_tile(button_id, title, activity, size, guided=False):
    $ art_id = "academy_order" if button_id == "academy_route_order" else button_id
    $ path = "images/ui/dungeons/wait_until_noon.png" if art_id == "academy_wait_until_noon" else "images/ui/academy/" + art_id + ".png"
    $ label = renpy.translate_string(title)
    vbox:
        xsize (size + 28)
        spacing 8
        button:
            id button_id
            style "inventory_action_button"
            xalign 0.5
            xysize (size, size)
            if guided:
                background Solid("#3D6754")
                hover_background Solid("#50896E")
            action activity
            alt label
            if renpy.loadable(path):
                add Transform(path, xysize=(size - 20, size - 20), fit="contain") align (0.5, 0.5)
            else:
                text label:
                    align (0.5, 0.5)
                    text_align 0.5
                    xmaximum (size - 18)
                    size 25
                    color ("#FFF1C1" if activity is not None else "#C6B6CC")
                    substitute False
        text label:
            xalign 0.5
            text_align 0.5
            size 25
            color "#FFF1C1"
            outlines [(2, "#21152B")]
            substitute False


screen academy_dungeon_tiles(open_now, touch, suggested_action=None):
    $ tile_size = 232 if touch else 212

    grid 2 2:
        xalign 0.5
        spacing (18 if touch else 14)

        use academy_dungeon_tile("training_entry", _("Учебное подземелье"),
            Jump("training_dungeon_entry") if open_now else None, tile_size, touch,
            picture="images/locations/training_dungeon.png", guided=(suggested_action == "training_entry"))
        use academy_dungeon_tile("starter_cave_entry", _("Начальная пещера"),
            Jump("starter_cave_entry") if open_now else None, tile_size, touch,
            picture="images/locations/starter_cave_entrance.png", guided=(suggested_action == "starter_cave_entry"))
        use academy_dungeon_tile("toxic_dungeon", _("Токсичное подземелье"),
            None, tile_size, touch, tint="#263B2B")
        use academy_dungeon_tile("lava_dungeon", _("Лавовое подземелье"),
            None, tile_size, touch, tint="#4D2929")


screen academy_dungeon_tile(tile_id, title, tile_action, tile_size, touch,
                           picture=None, symbol=None, tint="#382A49", guided=False):
    $ available = tile_action is not None
    $ inner_size = tile_size - 12
    $ caption_width = (360 if symbol else tile_size)

    vbox:
        xalign 0.5
        spacing 4

        button:
            id tile_id
            style "inventory_action_button"
            if guided:
                background Solid("#376451")
                hover_background Solid("#4F856E")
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


screen academy_timetable_panel():
    modal True
    zorder 150
    key "game_menu" action Hide("academy_timetable_panel")
    add "gui/overlay/confirm.png"
    use academy_timetable(academy_current_lesson())
    textbutton _("Закрыть"):
        style "inventory_action_button"
        xalign 0.5
        yalign 0.93
        action Hide("academy_timetable_panel")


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

style location_activity_button is travel_button:
    xfill True

style location_activity_button_text is inventory_action_button_text:
    align (0.0, 0.5)
    size 32

style location_activity_button_text:
    variant "touch"
    size 37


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
