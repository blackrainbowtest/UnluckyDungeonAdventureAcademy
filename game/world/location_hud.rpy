init python:
    def academy_room_interactions(location, period, guests):
        if momo_morning_stage:
            if momo_morning_stage == "cook" and location == "dormitory_5_kitchen":
                return [("kitchen_counter", _("Кухонный столик"), Jump("dormitory_5_cook"))]
            if momo_morning_stage == "cafeteria_lunch" and location == "dining_hall":
                return [("academy_lunch_buy", _("Купить обед"), Jump("academy_first_cafeteria_lunch"))]
            if momo_morning_stage in ("first_lesson", "magic_lesson", "monsters_lesson") and location == "academy_classroom":
                return [("academy_timetable_open", _("Расписание"), Show("academy_timetable_panel")),
                        ("academy_visit_lesson", _("Посетить урок"), Jump("academy_attend_lesson"))]
            return []
        activities = [(guest + "_visit", dormitory_guest_details[guest][1], Jump(dormitory_guest_details[guest][2]))
                      for guest in guests]
        if location == "dormitory_5" and player.get("room_access"):
            activities.extend((
                ("room_storage", _("Склад"), Show("bedroom_storage")),
                ("room_trophies", _("Трофеи и альбом"), Show("bedroom_keepsakes")),
                ("room_bed", _("Кровать"), Jump("academy_room_rest")),
                ("room_computer", _("Компьютер"), Show("nyra_computer_desktop")),
                ("room_bookshelf", _("Книжная полка"), Jump("room_books")),
            ))
        elif location in ("dormitory_5_bathroom","school_shower"):
            activities.append(("take_shower", _("Принять душ"), Jump("academy_shower")))
        elif location == "dormitory_5_kitchen" and day_02_breakfast_cooked:
            activities.append(("kitchen_counter", _("Кухонный столик"), Jump("dormitory_5_cook")))
        elif location == "academy_courtyard":
            if aurelia_sewer_available():
                activities.append(("aurelia_sewer", _("Люк в канализацию"), Jump("aurelia_sewer_entry")))
        elif location == "academy_hall":
            activities.extend((
                ("academy_trade", _("Магазин академии"), Jump("academy_trader")),
                ("academy_order", _("Доска заданий"), Show("academy_quests") if academy_location_available("quest_board") else None),
            ))
        elif location == "academy_forge":
            activities.extend((
                ("ironclad_visit", _("Поговорить с Айронклад"), Jump("ironclad_visit")),
                ("forge_anvil", _("Работать у наковальни"), Jump("forge_anvil")),
                ("forge_recipes", _("Спросить о рецепте"), Jump("forge_lessons")),
                ("forge_supply", _("Купить инструменты и материалы"), Jump("forge_supplies")),
            ))
        elif location == "academy_alchemy":
            activities.extend((
                ("morvel_visit", _("Поговорить с Морвель"), Jump("morvel_visit")),
                ("academy_use_alchemy", _("Алхимический стол"), Jump("academy_use_alchemy")),
                ("morvel_recipes", _("Спросить о рецепте"), Jump("morvel_lessons")),
                ("morvel_supply", _("Инструменты и материалы"), Jump("morvel_supplies")),
            ))
        elif location == "academy_classroom":
            activities.append(("academy_timetable_open", _("Расписание"), Show("academy_timetable_panel")))
            if cael_available():
                activities.append(("cael_visit", _("Поговорить с Каэлем"), Jump("cael_visit")))
            if lirissa_available():
                activities.append(("lirissa_visit", _("Поговорить с Лириссой"), Jump("lirissa_visit")))
            if quest_status("academy_library_dust") == "ready":
                activities.append(("academy_library_report", _("Сдать поручение инструктору"), Jump("academy_library_report")))
            lesson = academy_attendable_slot()
            activities.append(("academy_visit_lesson", _("Посетить урок"), Jump("academy_attend_lesson") if lesson else None))
            if day_02_short_break_pending():
                activities.append(("academy_short_break", _("Перемена с Момо"), Jump("day_02_short_break")))
        elif location == "dining_hall":
            activities.extend((
                ("academy_lunch_buy", _("Купить обед"), Jump("academy_cafeteria_buy")),
                ("academy_lunch_sit", _("Сесть за стол"), Jump("academy_cafeteria_sit")),
            ))
            if academy_lunch_is_open():
                activities.append(("academy_lunch_wait", _("Дождаться занятия"), Jump("academy_cafeteria_wait")))
        elif location == "library":
            if quest_status("academy_library_dust") == "completed" or "library" in world_state["unlocked_locations"]:
                activities.append(("reading_room", _("Читальный зал"), Jump("reading_room")))
            if quest_status("academy_library_dust") == "accepted":
                activities.append(("library_dust", _("Протереть полки"), Jump("academy_library_clean")))
        elif location == "academy_guild":
            if web_stage=="done":
                if not embertail_joined and squad_editable():
                    activities.append(("embertail_visit", _("Эмбертейл"), Jump("embertail_visit")))
                activities.append(("field_patrol",_("Личные дела"),Jump("field_patrol")))
            activities.extend((
                ("guild_liriel", _("Поговорить с Лириэль"), Jump("guild_liriel_visit")),
                ("expedition_trade", _("Лавка экспедиций"), Jump("expedition_trader")),
                ("guild_board", _("Контракты гильдии"), Show("academy_quests", board="guild_board")),
                ("guild_routes", _("Карта вылазок"), Jump("guild_routes_visit")),
                ("guild_card", _("Гильдейская карточка"), Show("nyra_guild_card")),
            ))
            if quest_completed(guild_herb_order) and guild_herb_report:
                activities.append(("guild_herb_report", _("Отчёт о первой вылазке"), Jump("guild_read_herb_report")))
        elif location == "main_gate":
            if guild_registered:
                activities.append(("guild_forest_entry", _("Показать пропуск гильдии") if guild_gate_open() else _("Ворота · 06:00–22:00"), Jump("guild_gate_departure") if guild_gate_open() else None))
        elif location == "bus_stop":
            if beginner_forest_can_travel():
                title = renpy.translate_string(_("Лес новичков · {gold} золота")).format(gold=beginner_forest_fare)
                activities.append(("guild_stop_forest", title, Jump("beginner_forest_bus")))
            elif not forest_bus_running():
                activities.append(("guild_stop_forest", _("Рейсы · 06:00–22:00"), None))
            elif not quest_completed(guild_herb_order):
                activities.append(("guild_stop_forest", _("Первая поездка · 15:00–18:00 по поручению"), None))
        elif location == "beginner_forest":
            if not forest_bus_running():
                activities.append(("forest_tree_rest", _("Ночевать на дереве до 06:00"), Jump("forest_tree_rest")))
            if quest_completed(guild_herb_order):
                activities.append(("guild_forest_gather", _("Поляна · сбор ресурсов"), Jump("beginner_forest_free_gather")))
            if quest_current(guild_herb_order) and quest_status(guild_herb_order) in ("accepted", "progress"):
                action = Jump("beginner_forest_entry") if beginner_forest_can_leave() else None
                activities.append(("guild_forest_trail", _("К поляне через ручей"), action))
                if beginner_forest_stream_passed and "edge" in beginner_forest_herb_sites:
                    clearing = Jump("beginner_forest_clearing_entry") if action else None
                    activities.append(("guild_forest_clearing", _("Поляна серебролиста"), clearing))
            if quest_current(guild_beetle_order) and quest_status(guild_beetle_order) == "accepted":
                action = Jump("beginner_watchpost_visit") if guild_watchpost_can_leave() else None
                activities.append(("guild_watchpost", _("К лесной сторожке"), action))
            if quest_current(guild_spider_order) and quest_status(guild_spider_order) == "accepted":
                action = Jump("beginner_spider_hollow_visit") if guild_forest_contract_can_leave(guild_spider_order) else None
                activities.append(("guild_spider_hollow", _("Паучья ложбина"), action))
        elif location == "quest_board":
            activities.append(("academy_route_order", _("Доска заданий"), Show("academy_quests")))
        elif location == "training_grounds":
            if not training_permit:
                activities.append(("training_briefing", _("Инструктаж"), Jump("academy_practice_briefing")))
            if training_waiting_slime:
                activities.append(("training_claim", _("Забрать добычу"), Jump("training_claim_loot")))
            if starter_cave_waiting_loot:
                activities.append(("starter_cave_claim", _("Забрать предметы"), Jump("starter_cave_claim_loot")))
        chapter_invite_actions(location, activities)
        if location in ("academy_hall", "dining_hall") and guild_can_register():
            activities.append(("guild_first_invitation", _("Пойти с Аурелией в гильдию"), Jump("guild_late_registration")))
        bus_actions(location, activities)
        shelter_actions(location, activities)
        if after_class_options(location):
            activities.append(("after_class", _("После занятий"), Jump("after_class")))
        if day_01_completed and location in ("academy_hall","academy_courtyard","dining_hall"):
            activities.append(("campus_board",_("Жизнь академии"),Show("campus_board")))
        if spider_pact and location=="beginner_forest":
            activities.append(("silk_trade",_("Шёлк королевы"),Jump("silk_trade")))
        if room_chat_guests(location):
            activities.append(("room_chat", _("Кто рядом"), Jump("room_chat_choose")))
        return activities

screen academy_activity_buttons(guests):
    $ location = world_state["current_location"]
    if location=="dormitory_5" and player.get("room_access") and not momo_morning_stage:
        use keepsake_decor
    $ period = game_calendar["time_of_day"]
    $ touch = renpy.variant("touch")
    $ travel_width = 710 if touch else 620
    $ next_location = momo_morning_next_location() if momo_morning_stage else quest_next_step(location)
    $ travel_options = academy_travel_options(location)
    $ activities = academy_room_interactions(location, period, guests)
    $ suggested_action = momo_morning_hud_target() if momo_morning_stage else quest_local_action(location)

    if location=="academy_courtyard" and len(travel_options)>7:
        viewport:
            align (.98,.52)
            xysize (travel_width+46,960)
            mousewheel True
            draggable True
            scrollbars "vertical"
            use academy_route_list(location,travel_options,next_location,travel_width,touch)
    else:
        use academy_route_list(location,travel_options,next_location,travel_width,touch)
    if activities or (not momo_morning_stage and location in ("training_grounds","beginner_forest")):
        vbox:
            xalign 0.49
            ycenter (0.5 if location=="training_grounds" and not training_permit else 0.69)
            spacing 16
            at Transform(alpha=0.9)

            if location == "training_grounds" and training_permit:
                use academy_dungeon_tiles(training_permit and period in ("day", "evening"), touch, suggested_action,
                                         can_wait=(training_permit and period == "morning"))
            if location=="beginner_forest" and not momo_morning_stage:
                $ forest_size = 290 if touch else 265
                hbox:
                    xalign .5
                    spacing 18
                    if trail_available():
                        use academy_interaction_tile("shelter_raid", _("Тайник бандитов") if trail_chests else _("Лагерь бандитов"), Jump("shelter_raid"), forest_size, guided=(suggested_action=="shelter_raid"), icon_id="guild_watchpost")
                    use academy_interaction_tile("web_nest", _("Логово пауков"), Jump("web_enter") if web_stage in ("hunt","done","loot") else None, forest_size, guided=(suggested_action=="web_nest"), show_lock=True)
                    use academy_interaction_tile("guild_forest_edge", _("Окраина леса · лёгкая"), Jump("beginner_forest_edge_visit") if guild_rank() in ("F","E") and beginner_forest_route_clear() else None, forest_size, show_lock=True)
            if activities:
                $ tile_size = 213 if touch else 193
                for start in range(0, len(activities), 3):
                    hbox:
                        xalign 0.5
                        spacing 26
                        for button_id, title, activity in activities[start:start + 3]:
                            use academy_interaction_tile(button_id, title, activity, tile_size,
                                                         guided=(button_id == suggested_action))


screen academy_interaction_tile(button_id, title, activity, size, guided=False, icon_id=None, show_lock=False):
    $ art_id = "academy_order" if button_id == "academy_route_order" else (icon_id or button_id)
    $ art_id = {"room_trophies":"room_bookshelf","campus_board":"guild_board","silk_trade":"guild_board","ironclad_visit": "ironclad_talk", "shelter_visit":"guild_board", "shelter_grave":"guild_stop_forest"}.get(art_id, art_id)
    $ path = "images/ui/hud/hud_icon_contacts.webp" if button_id in ("after_class","room_chat") else action_icon_path(art_id)
    $ label = renpy.translate_string(title)
    $ tile_frame = nyra_creation_art + "portraits/slot_empty.webp"
    $ tile_tint = TintMatrix("#A1E6BE") if guided else IdentityMatrix()
    vbox:
        xsize (size + 28)
        spacing 8
        button:
            id button_id
            style "inventory_action_button"
            padding (0,0)
            xalign 0.5
            xysize (size, size)
            background Transform(tile_frame, xysize=(size, size), fit="contain", matrixcolor=tile_tint)
            hover_background Transform(tile_frame, xysize=(size, size), fit="contain", matrixcolor=tile_tint * BrightnessMatrix(0.14))
            insensitive_background Transform(tile_frame, xysize=(size, size), fit="contain", alpha=0.55)
            action activity
            alt label
            fixed:
                xysize (size,size)
                add Transform(game_art(path), xysize=(size - 20, size - 20), fit="contain",
                              alpha=(0.55 if show_lock and activity is None else 1.0)) align (0.5, 0.5)
                if show_lock and activity is None:
                    add Transform("images/ui/hud/ui_lock.webp", xysize=(76, 76), fit="contain") align (0.5, 0.5)
                if guided and (momo_morning_stage or guild_gate_tutorial):
                    use tutorial_marker(size // 2, 24)
                elif guided and activity is not None:
                    add ForgeCircle(30,"#ff8b24") align (.94,.06)
        text label:
            xalign 0.5
            text_align 0.5
            size 25
            color "#FFF1C1"
            outlines [(2, "#21152B")]
            substitute False


screen academy_dungeon_tiles(open_now, touch, suggested_action=None, can_wait=False):
    $ tile_size = 290 if touch else 265

    grid 3 2:
        allow_underfull True
        xalign 0.5
        spacing (18 if touch else 14)

        use academy_interaction_tile("training_entry", _("Учебное подземелье"),
            Jump("training_dungeon_entry") if open_now else None, tile_size,
            guided=(suggested_action == "training_entry"), icon_id="training_dungeon", show_lock=True)
        use academy_interaction_tile("starter_cave_entry", _("Начальная пещера"),
            Jump("starter_cave_entry") if open_now else None, tile_size,
            guided=(suggested_action == "starter_cave_entry"), icon_id="common_dungeon", show_lock=True)
        use academy_interaction_tile("toxic_dungeon", _("Токсичное подземелье"),
            None, tile_size, show_lock=True)
        use academy_interaction_tile("lava_dungeon", _("Лавовое подземелье"),
            None, tile_size, show_lock=True)
        if can_wait:
            use academy_interaction_tile("academy_wait_until_noon", _("Дождаться 12:00"),
                Jump("academy_wait_until_noon"), tile_size, guided=(suggested_action == "academy_wait_until_noon"))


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
                $ available = not forest_map_blocked() and academy_location_available(route_id)
                button:
                    id ("academy_route_" + route_id)
                    style "modal_action_button"
                    xysize (route_width, 154 if touch else 100)
                    sensitive available
                    action ([close_routes, SetVariable("academy_stay_reason", academy_refusal(destination)), Jump("academy_stay")] if academy_refusal(destination) else [close_routes, SetDict(world_state, "current_location", destination), Jump("academy_location")])

                    hbox:
                        align (.5,.5)
                        spacing 16
                        add campus_icon(route_id) xysize (64,64) yalign .5
                        text renpy.translate_string(route["name"]) style "modal_action_button_text" xmaximum (route_width-128)

        vbar:
            style "nyra_inventory_scrollbar"
            pos (78 + grid_width, 150)
            xysize (36, grid_height)
            unscrollable "hide"
            value YScrollValue("academy_routes_grid")

        textbutton _("Назад"):
            id "academy_routes_back"
            style "modal_action_button"
            xsize 460
            align (0.5, 1.0)
            yoffset -50
            action close_routes


screen academy_timetable_panel():
    modal True
    zorder 150
    use nyra_player_panel(_("Расписание на неделю"), _("Закрыть"), Hide("academy_timetable_panel"), (2220,1260), close_id="timetable_close"):
        use academy_timetable(academy_current_lesson())


screen academy_timetable(lesson):
    $ today = calendar_weekday()
    $ next_day, next_start, next_end, next_subject = academy_next_lesson()
    $ next_lesson_text = renpy.translate_string(_("Ближайшее занятие: {day}, {start:02d}:00–{end:02d}:00 · {subject}"))
    $ time_headers = ["{:02d}:00–{:02d}:00".format(start, end) for start, end in academy_lesson_hours]

    fixed:
        id "academy_timetable"
        pos (90,174)
        xysize (2040,1010)
        frame:
            xysize (2040,100)
            background modal_surface("#332050","#AC8052","#583458")
            padding (32,0)
            text next_lesson_text.format(
                day=renpy.translate_string(academy_weekdays[next_day]),
                start=next_start, end=next_end,
                subject=renpy.translate_string(academy_subject_names[next_subject])
            ) id "timetable_next" align (.5,.5) size 40 bold True color "#FFDF97"

        vbox:
            ypos 126
            use academy_timetable_row([_("День недели")] + time_headers, "#DBBAFF")
            for weekday, subjects in enumerate(academy_weekly_schedule):
                $ current = weekday == today
                $ day_subjects = [academy_subject_names[key] for key in subjects] or [_("Выходной")]
                $ next_column = 1 + academy_lesson_hours.index((next_start,next_end)) if weekday == next_day else None
                add Solid("#70517C") xysize (2040,2)
                fixed:
                    xysize (2040,84)
                    if current:
                        add Solid("#56305D")
                        add Solid("#FFD383") xysize (8,84)
                    elif weekday % 2:
                        add Solid("#FFFFFF09")
                    use academy_timetable_row([academy_weekdays[weekday]] + day_subjects, "#FFE6AC" if current else "#F1E7FF", current, next_column)
            add Solid("#A67D54") xysize (2040,3)

        text renpy.translate_string(academy_classroom_status(lesson)) id "academy_classroom_status" xalign .5 ypos 855 size 39 color "#FFE2A5"
        $ break_times = renpy.translate_string(_("{0:02d}:00–{1:02d}:00 · короткая перемена     {2:02d}:00–{3:02d}:00 · обеденная перемена     С {4:02d}:00 · свободное время"))
        text break_times.format(
            academy_lesson_hours[0][1], academy_lesson_hours[1][0],
            academy_lesson_hours[1][1], academy_lesson_hours[2][0],
            academy_lesson_hours[2][1]
        ) xalign .5 ypos 940 xmaximum 2020 text_align .5 size 31 color "#D9C6EF"


screen academy_timetable_row(cells, text_color, current_day=False, next_column=None):
    hbox:
        for index, cell in enumerate(cells):
            fixed:
                xysize ((390 if index == 0 else 1650 if len(cells)==2 else 550),84)
                if index == next_column:
                    add Solid("#FFCF7629")
                    add Solid("#FFCE78") xysize (550,4) yalign 1.
                if index:
                    add Solid("#85669299") xysize (2,84)
                text renpy.translate_string(cell):
                    align (.5,.5)
                    size 34
                    color ("#FFD180" if index==next_column else text_color)
                    bold (current_day or index==next_column)


style academy_activity_button is button:
    xalign 1.0
    yminimum 76
    padding (24, 12)
    properties academy_faces["secondary"]

style academy_activity_button_text is button_text:
    size 42
    color "#FFF1C1"
    insensitive_color "#B6A5BF"

style location_activity_button is travel_button:
    xfill True

style location_activity_button_text is academy_activity_button_text:
    align (0.0, 0.5)
    size 32

style location_activity_button_text:
    variant "touch"
    size 37

screen academy_route_list(location,travel_options,next_location,travel_width,touch):
    vbox:
        xalign 1.0
        xoffset (-60 if touch else -36)
        yalign (0.0 if location=="academy_courtyard" and len(travel_options)>7 else 0.5)
        xsize travel_width
        spacing (13 if touch else 10)
        at Transform(alpha=0.9)

        if not momo_morning_stage and location in ("academy_courtyard", "training_grounds"):
            $ map_guided = next_location is not None and not any(destination == next_location and enabled
                                                               for _, _, destination, enabled, _ in travel_options)
            use travel_button("academy_routes", _("Маршруты по академии"), Show("world_map"), travel_width, direction="forward", guided=(map_guided or guild_gate_tutorial))

        for button_id, title, destination, enabled, direction in travel_options:
            $ guided = destination == next_location and next_location is not None
            $ travel_action = None
            if enabled:
                if momo_morning_stage in momo_morning_travel_reminders:
                    $ travel_action = Jump("momo_morning_remind_before_leaving")
                elif momo_morning_stage and next_location is not None and destination != next_location:
                    $ travel_action = Jump("momo_morning_wrong_way")
                elif academy_refusal(destination):
                    $ travel_action = [SetVariable("academy_stay_reason", academy_refusal(destination)), Jump("academy_stay")]
                else:
                    $ travel_action = [SetDict(world_state, "current_location", destination), Jump("academy_location")]
            use travel_button(button_id, title, travel_action, travel_width, direction=direction, enabled=enabled, guided=guided, destination=destination)
