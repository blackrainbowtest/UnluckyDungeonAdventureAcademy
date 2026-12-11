image starter_cave_nyra = day01_sprite("nyra", "holding_map", "Найра", renpy.list_files())
image starter_cave_bat = day01_sprite("cave_bat", "neutral", "Пещерная летучая мышь", renpy.list_files())
image starter_cave_guardian = day01_sprite("stone_guardian", "neutral", "Каменный страж", renpy.list_files())

label starter_cave_entry:
    window auto
    if not training_permit:
        "Сначала нужно получить допуск у инструктора."
        jump academy_location
    if game_calendar["time_of_day"] not in ("day", "evening"):
        "Начальная пещера открыта днём и вечером."
        jump academy_location

    menu:
        "Вход в Начальную пещеру стоит [starter_cave_entry_cost] ед. энергии."

        "Войти":
            if not starter_cave_enter():
                if nyra_energy["locked"]:
                    "Энергия заблокирована до следующего дня."
                else:
                    "Для входа не хватает энергии."
                jump academy_location
        "Остаться на площадке":
            jump academy_location

    show screen hud(story_mode=True, location_title=_("Начальная пещера"))

label starter_cave_explore:
    scene expression starter_cave_backdrop(starter_cave_state["room"])
    show starter_cave_nyra at nyra_courtyard_position
    show screen starter_cave_map
    window hide
    call screen starter_cave_actions
    $ cave_action, cave_target = _return

    if cave_action == "flee":
        jump starter_cave_exit
    if cave_action == "move":
        $ starter_cave_state["room"] = cave_target
    elif cave_action == "inspect":
        $ cave_description = starter_cave_discover(cave_target)
        show screen starter_cave_actions(interactive=False)
        window auto
        "[cave_description!t]"
        hide screen starter_cave_actions
    elif cave_action == "harvest":
        $ starter_cave_harvest(cave_target)
    elif cave_action == "fight":
        jump starter_cave_fight
    jump starter_cave_explore

label starter_cave_fight:
    hide screen starter_cave_map
    show day01_nyra_sprite serious at nyra_courtyard_position
    hide starter_cave_nyra
    if cave_target == "cave_bat":
        show starter_cave_bat at day01_partner_position
    else:
        show starter_cave_guardian at day01_partner_position
    window auto
    call dungeon_combat(cave_target) from starter_cave_after_combat
    if _return == "defeated":
        jump starter_cave_defeat
    if _return == "retreat":
        jump starter_cave_exit
    $ starter_cave_win(starter_cave_state["room"])
    if starter_cave_state["completed"]:
        "Каменный страж рассыпается. Начальная пещера пройдена."
    else:
        "Летучая мышь побеждена. Теперь можно осмотреть коридор."
    jump starter_cave_explore

label starter_cave_exit:
    $ cave_gold, cave_items = starter_cave_finish()
    hide screen starter_cave_map
    hide screen hud
    call training_show_grounds from starter_cave_exit_grounds
    window auto
    "Добыча из пещеры · золото: [cave_gold], предметы в сумке: [cave_items]."
    if starter_cave_waiting_loot:
        "Часть добычи оставлена у инструктора. За ней можно вернуться, освободив место в сумке."
    jump academy_location

label starter_cave_defeat:
    $ starter_cave_finish(defeated=True)
    hide screen starter_cave_map
    hide screen hud
    call training_show_grounds from starter_cave_defeat_grounds
    "Инструктор помогает Найре вернуться на площадку. Добыча этой вылазки потеряна."
    jump academy_location

label starter_cave_claim_loot:
    window auto
    $ cave_claimed = starter_cave_collect_loot()
    "Предметов из пещеры получено: [cave_claimed]."
    if starter_cave_waiting_loot:
        "В сумке пока нет места для остальной добычи."
    jump academy_location

screen starter_cave_actions(interactive=True):
    $ room_id = starter_cave_state["room"]
    $ room = starter_cave_rooms[room_id]
    $ enemy_id = starter_cave_room_enemy(room_id)
    $ finding_id = room.get("finding")
    $ finding_status = starter_cave_state["findings"].get(finding_id)
    $ panel_width = 710 if renpy.variant("touch") else 630
    $ travel_width = panel_width - 48

    frame:
        xalign 0.98
        yalign 0.43
        xsize panel_width
        padding (24, 22)
        background Solid("#141C25F5")

        vbox:
            spacing 14
            text renpy.translate_string(room["name"]) size 48 color "#FFF1C1" xalign 0.5
            add Solid("#A48F6B") xysize (travel_width, 2)

            for direction, destination in room["links"].items():
                $ can_move = interactive and not (enemy_id and direction in room.get("blocks", ()))
                use travel_button("starter_cave_" + direction, dungeon_direction_names[direction],
                                  Return(("move", destination)), travel_width, direction=direction, enabled=can_move)

            if enemy_id:
                text encyclopedia_name(enemy_id) color "#E9DCEF" size 32
                textbutton _("Сразиться"):
                    id "starter_cave_fight"
                    style "starter_cave_button"
                    sensitive interactive
                    action Return(("fight", enemy_id))

            if finding_id and not enemy_id:
                $ finding = starter_cave_findings[finding_id]
                if finding_status != "depleted":
                    textbutton _("Осмотреться"):
                        id "starter_cave_inspect"
                        style "starter_cave_button"
                        sensitive interactive
                        action Return(("inspect", finding_id))
                if finding_status == "found":
                    $ problem = starter_cave_finding_problem(finding)
                    textbutton renpy.translate_string(finding["action"]):
                        id "starter_cave_harvest"
                        style "starter_cave_button"
                        sensitive (interactive and not problem)
                        action Return(("harvest", finding_id))
                    if problem:
                        text renpy.translate_string(problem) id "starter_cave_harvest_problem" size 28 color "#DFC4AD"
                elif finding_status == "depleted":
                    text renpy.translate_string(finding["depleted_text"]) size 32 color "#DFC4AD"

            if room_id == "entrance":
                use travel_button("starter_cave_leave", _("Выйти на площадку"), Return(("flee", None)),
                                  travel_width, direction="exit", enabled=interactive)
            if room.get("boss") and starter_cave_state["completed"]:
                text _("Пещера пройдена") id "starter_cave_completed" size 36 color "#A6E2B9"

screen starter_cave_map():
    $ current_room = starter_cave_state["room"]
    $ markers = {}
    for room_id, room in starter_cave_rooms.items():
        if room.get("boss") and not starter_cave_state["completed"]:
            $ markers[room_id] = ("boss.png", "◆", "#E2C681", (10, 10), 1.0)
        $ finding_id = room.get("finding")
        $ status = starter_cave_state["findings"].get(finding_id)
        if status:
            $ ore_icon = starter_cave_findings[finding_id]["map_icon"]
            $ markers[room_id] = (ore_icon, "■", "#BFDCE5", (68, 68), 0.35 if status == "depleted" else 1.0)
    use dungeon_room_map(starter_cave_rooms, current_room, "starter_cave", markers, starter_cave_room_enemy(current_room))

transform dungeon_room_enemy_position:
    xcenter 1650
    yalign 1.0
    yoffset -76
    zoom 0.72

screen dungeon_room_map(rooms, current_room, id_prefix, markers=None, enemy_id=None):
    if enemy_id:
        add dungeon_enemy_sprite_tags[enemy_id] at dungeon_room_enemy_position:
            id "dungeon_room_enemy"

    frame:
        xalign 0.50
        yalign 0.36
        padding (18, 18)
        background Solid("#121A22EB")

        fixed:
            xysize (260, 610)
            text _("Карта") xalign 0.5 ypos 2 size 36 color "#FFF1C1"

            for room_id, room in rooms.items():
                $ x, y = room["map_pos"]
                for destination in room["links"].values():
                    if room_id < destination:
                        $ next_x, next_y = rooms[destination]["map_pos"]
                        add Solid("#87979D", xysize=(abs(next_x - x) or 6, abs(next_y - y) or 6)):
                            xcenter ((x + next_x) // 2)
                            ycenter ((y + next_y) // 2)

            for room_id, room in rooms.items():
                $ x, y = room["map_pos"]
                $ active = room_id == current_room
                fixed:
                    xcenter x
                    ycenter y
                    xysize (112, 112)
                    add Solid("#E2C681" if active else "#70848D")
                    add Solid("#253740") align (0.5, 0.5) xysize (104, 104)
                    if markers and room_id in markers:
                        use starter_cave_map_icon(*markers[room_id])
                    if active:
                        text "●":
                            id (id_prefix + "_map_current_" + room_id)
                            align (0.5, 0.5)
                            size 46
                            color "#58EB78"

screen starter_cave_map_icon(filename, symbol, tint, offset, opacity=1.0):
    $ path = "images/ui/starter_cave/" + filename
    fixed:
        id ("starter_cave_icon_" + filename)
        pos offset
        xysize (34, 34)
        at Transform(alpha=opacity)
        if renpy.loadable(path):
            add Transform(path, xysize=(34, 34), fit="contain")
        else:
            text symbol align (0.5, 0.5) size 30 color tint

style starter_cave_button is academy_activity_button:
    xfill True
    background Solid("#29313C")
    hover_background Solid("#465159")
    insensitive_background Solid("#20262D")

style starter_cave_button_text is academy_activity_button_text:
    align (0.5, 0.5)
