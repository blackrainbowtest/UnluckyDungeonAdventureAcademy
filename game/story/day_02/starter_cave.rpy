image starter_cave_nyra = day01_sprite("nyra", "holding_map", "Найра", renpy.list_files())
image starter_cave_bat = day01_sprite("cave_bat", "neutral", "Пещерная летучая мышь", renpy.list_files(), fallback=dungeon_enemy_placeholder())
image starter_cave_guardian = day01_sprite("stone_guardian", "neutral", "Каменный страж", renpy.list_files(), fallback=dungeon_enemy_placeholder())
image starter_cave_guardian neutral = "starter_cave_guardian"
image starter_cave_guardian arm_broken = day01_sprite("stone_guardian", "arm_broken", "Каменный страж", renpy.list_files(), fallback=dungeon_enemy_placeholder())
image starter_cave_guardian heavy_attack = day01_sprite("stone_guardian", "heavy_attack", "Каменный страж", renpy.list_files())
image starter_cave_mimic = day01_sprite("cave_mimic", "neutral", "Мимик", renpy.list_files(), fallback=dungeon_enemy_placeholder())

define stone_guardian_heavy_attack_available = renpy.loadable(
    "images/characters/stone_guardian/sprites/stone_guardian_heavy_attack.png"
)

define cave_bat_sprite_dir = "images/characters/cave_bat/sprites/"
define cave_bat_idle_available = all(renpy.loadable(cave_bat_sprite_dir + "cave_bat_" + pose + ".png")
                                    for pose in ("wings_up", "neutral", "wings_down"))

image starter_cave_bat_wings_up = day01_sprite("cave_bat", "wings_up", "Пещерная летучая мышь", renpy.list_files())
# Align the downstroke with the neutral pose before applying battle scale and mirroring.
image starter_cave_bat_wings_down = Transform(
    Composite((1330, 1330), (0, 48), cave_bat_sprite_dir + "cave_bat_wings_down.png"),
    xysize=(960, 1020), fit="contain", yalign=1.0, xzoom=-1.0,
) if cave_bat_idle_available else "starter_cave_bat"
image starter_cave_bat_idle:
    "starter_cave_bat_wings_up"
    pause 0.12
    "starter_cave_bat"
    pause 0.12
    "starter_cave_bat_wings_down"
    pause 0.12
    "starter_cave_bat"
    pause 0.12
    repeat

image starter_cave_bat flying = "starter_cave_bat_idle" if cave_bat_idle_available else "starter_cave_bat"

label starter_cave_entry:
    window auto
    if not training_permit:
        "Сначала нужно получить допуск у инструктора."
        jump academy_location
    if game_calendar["time_of_day"] not in ("day", "evening"):
        "Начальная пещера открыта днём и вечером."
        jump academy_location

    $ cave_level = player.get("level", 1)
    $ cave_normal_rooms = starter_cave_room_count(1, cave_level)
    $ cave_hard_rooms = starter_cave_room_count(2, cave_level)
    $ cave_dangerous_rooms = starter_cave_room_count(3, cave_level)
    menu:
        "Вход в Начальную пещеру стоит [starter_cave_entry_cost] ед. энергии."

        "Обычная · [cave_normal_rooms] комн.":
            $ cave_difficulty = 1
        "Средняя · [cave_hard_rooms] комн.":
            $ cave_difficulty = 2
        "Сложная · [cave_dangerous_rooms] комн.":
            $ cave_difficulty = 3
        "Остаться на площадке":
            jump academy_location

    if not starter_cave_enter(cave_difficulty):
        if nyra_energy["locked"]:
            "Энергия заблокирована до следующего дня."
        else:
            "Для входа не хватает энергии."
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
        $ starter_cave_move(cave_target)
    elif cave_action == "inspect":
        $ cave_description = starter_cave_discover(cave_target)
        show screen starter_cave_actions(interactive=False)
        window auto
        "[cave_description!t]"
        hide screen starter_cave_actions
    elif cave_action in ("harvest", "unlock_key", "lockpick"):
        if cave_action == "unlock_key" and not starter_cave_use_chest_key(cave_target):
            jump starter_cave_explore
        if cave_action == "lockpick":
            $ cave_finding = starter_cave_findings[cave_target]
            call start_lockpicking(cave_target, cave_finding["lock"]["rarity"], cave_finding["name"], starter_cave_state["locks"]) from starter_cave_after_lockpicking
            if not _return:
                jump starter_cave_explore
        $ cave_hazard = starter_cave_harvest(cave_target)
        if cave_hazard == "trap":
            window auto
            "Ловушка срабатывает. Найра теряет 12 HP." id starter_cave_trap_triggered
            if not player["hp"]:
                if dungeon_try_emergency_dash():
                    "[dungeon_dash_message!t]"
                    jump starter_cave_exit
                jump starter_cave_defeat
        elif cave_hazard == "mimic":
            window auto
            "Сундук раскрывает пасть. Это мимик!" id starter_cave_mimic_reveal
            $ cave_target = "cave_mimic"
            jump starter_cave_fight
    elif cave_action == "bypass":
        if starter_cave_bypass(cave_target):
            window auto
            "Найра становится невидимой и проскальзывает мимо противника." id starter_cave_invisible_pass
    elif cave_action == "fight":
        jump starter_cave_fight
    jump starter_cave_explore

label starter_cave_fight:
    hide screen starter_cave_map
    hide starter_cave_nyra
    window auto
    call dungeon_combat(cave_target, difficulty=starter_cave_difficulty(), route_risk=starter_cave_current_rooms()[starter_cave_state["room"]].get("route_risk"), support=squad_cave_pack(starter_cave_state["room"], cave_target, starter_cave_difficulty())) from starter_cave_after_combat
    if _return == "defeated":
        jump starter_cave_defeat
    if _return == "retreat":
        jump starter_cave_exit
    if cave_target == "cave_mimic":
        $ starter_cave_award_enemy(cave_target)
        "Мимик побеждён. Найра забирает добычу." id starter_cave_mimic_defeated
        jump starter_cave_explore
    $ starter_cave_win(starter_cave_state["room"])
    python:
        for support_enemy in squad_battle_rewards:
            starter_cave_award_enemy(support_enemy)
    if starter_cave_current_rooms()[starter_cave_state["room"]].get("boss"):
        if starter_cave_boss_progress()[1] == 1:
            "Каменный страж рассыпается. Начальная пещера пройдена." id starter_cave_after_combat_dbdce210
        elif starter_cave_state["completed"]:
            "Оба босса побеждены. Начальная пещера пройдена." id starter_cave_both_bosses_defeated
        else:
            "Первый босс побеждён. На другой стороне пещеры остался второй." id starter_cave_first_boss_defeated
    elif cave_target == "cave_bat":
        "Летучая мышь побеждена. Теперь можно осмотреть коридор."
    else:
        "Противник побеждён. Найра может идти дальше." id starter_cave_depth_victory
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
    "Предметов получено: [cave_claimed]." id starter_cave_claim_loot_4bc7b4d5
    if starter_cave_waiting_loot:
        "В сумке пока нет места для остальной добычи."
    jump academy_location

screen starter_cave_actions(interactive=True):
    $ room_id = starter_cave_state["room"]
    $ room = starter_cave_current_rooms()[room_id]
    $ enemy_id = starter_cave_room_enemy(room_id)
    $ blocker = starter_cave_room_blocker(room_id)
    $ aggressive = starter_cave_enemy_aggressive(enemy_id, room_id)
    $ finding_id = starter_cave_room_finding(room_id)
    $ finding_status = starter_cave_state["findings"].get(finding_id)
    $ defeated_bosses, total_bosses = starter_cave_boss_progress()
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
                $ can_move = interactive and starter_cave_can_move(room_id, direction)
                $ direction_label = dungeon_direction_names[direction]
                $ risk = room.get("route_risks", {}).get(direction)
                if risk is not None and len(set(room["route_risks"].values())) > 1:
                    $ route_label = _("короткий путь") if risk == max(room["route_risks"].values()) else (_("усиленные враги") if risk else _("длинный путь"))
                    $ direction_label = "{} · {}".format(renpy.translate_string(direction_label), renpy.translate_string(route_label))
                use travel_button("starter_cave_" + direction, direction_label,
                                  Return(("move", destination)), travel_width, direction=direction, enabled=can_move)

            if enemy_id:
                $ enemy_level = dungeon_enemy_stats(enemy_id, starter_cave_difficulty(), room.get("route_risk"))["level"]
                text renpy.translate_string(_("{name} · Ур. {level}")).format(name=encyclopedia_name(enemy_id), level=enemy_level) color "#E9DCEF" size 32
                $ support_count = len(squad_cave_pack(room_id, enemy_id, starter_cave_difficulty()))
                if support_count:
                    $ group_size = support_count + 1
                    text _("Противников в комнате: [group_size]") id "starter_cave_group_size" color "#FFD992" size 29
                if aggressive:
                    text _("Агрессивный противник. Победи его, чтобы пройти дальше.") id "starter_cave_aggressive" color "#FFD891" size 26
                textbutton _("Сразиться"):
                    id "starter_cave_fight"
                    style "starter_cave_button"
                    sensitive interactive
                    action Return(("fight", enemy_id))
                if blocker and not aggressive and player_talent("stealth") == "invisibility":
                    textbutton _("Невидимость ([training_invisibility_cost] MP)"):
                        id "starter_cave_bypass"
                        style "starter_cave_button"
                        sensitive (interactive and player["mp"] >= training_invisibility_cost)
                        action Return(("bypass", enemy_id))

            if room_id == "entrance":
                use travel_button("starter_cave_leave", _("Выйти на площадку"), Return(("flee", None)),
                                  travel_width, direction="exit", enabled=interactive)
            if room.get("boss") and starter_cave_state["completed"]:
                text _("Пещера пройдена") id "starter_cave_completed" size 36 color "#A6E2B9"
            elif total_bosses > 1:
                text _("Боссы побеждены · [defeated_bosses]/[total_bosses]") id "starter_cave_boss_progress" size 30 color "#FFD891"


    if interactive and not blocker and (finding_id or room.get("searchable") or room_id in ("ore_corridor", "inner_passage")):
        use starter_cave_finding_actions(room_id, finding_id, finding_status)


screen starter_cave_finding_actions(room_id, finding_id, status):
    $ finding = starter_cave_findings.get(finding_id)
    $ size = 216 if renpy.variant("touch") else 186

    vbox:
        align (0.5, 0.5)
        spacing 12

        if status == "found":
            $ problem = starter_cave_finding_problem(finding_id)
            $ hazard = starter_cave_state.get("hazards", {}).get(finding_id) if player_talent("cat") == "cat_vision" else None
            if hazard:
                text (_("Замечена ловушка") if hazard == "trap" else _("В сундуке мимик")):
                    id "starter_cave_hazard_detected"
                    style "starter_cave_finding_status"
                    color "#FFD891"

            if starter_cave_finding_locked(finding_id):
                $ key_id = finding["lock"].get("key")
                $ has_key = bool(key_id and inventory_has(key_id))
                $ has_picks = inventory_has("lockpick")
                hbox:
                    xalign 0.5
                    spacing 16
                    if key_id:
                        use starter_cave_finding_tile("starter_cave_unlock_key", _("Открыть ключом"), "unlock_key",
                            Return(("unlock_key", finding_id)), has_key, size)
                    use starter_cave_finding_tile("starter_cave_lockpick", _("Взломать замок"), "lockpick",
                        Return(("lockpick", finding_id)), has_picks, size)
                if not has_key and not has_picks:
                    text _("Нужны отмычки или подходящий ключ.") style "starter_cave_finding_status"
            else:
                use starter_cave_finding_tile("starter_cave_harvest", finding["action"], finding.get("art_name", finding_id),
                    Return(("harvest", finding_id)), not problem, size)
            if problem:
                text renpy.translate_string(problem) id "starter_cave_harvest_problem" style "starter_cave_finding_status"
        elif status == "depleted":
            text renpy.translate_string(finding["depleted_text"]) style "starter_cave_finding_status"
        elif room_id not in starter_cave_state.get("empty_searched", ()):
            use starter_cave_finding_tile("starter_cave_inspect", _("Осмотреться"), "inspect",
                Return(("inspect", finding_id)), True, size)


screen starter_cave_finding_tile(button_id, title, art_name, tile_action, enabled, size):
    $ art_path = "images/ui/dungeon_findings/" + art_name + ".png"
    $ has_art = renpy.loadable(art_path)
    button:
        id button_id
        style "inventory_action_button"
        xalign 0.5
        xysize (size, size)
        padding (10, 10)
        alt renpy.translate_string(title)
        action tile_action
        sensitive enabled
        fixed:
            xysize (size - 20, size - 20)
            if has_art:
                add Transform(art_path, xysize=(size - 22, size - 78), fit="contain"):
                    align (0.5, 0.0)
            text renpy.translate_string(title):
                style "starter_cave_finding_status"
                align (0.5, 1.0 if has_art else 0.5)
                xmaximum (size - 20)
                text_align 0.5
                color ("#FFF1C1" if enabled else "#B6A5BF")


style starter_cave_finding_status:
    xalign 0.5
    size 28
    color "#FFF1C1"
    outlines [(2, "#15111C", 0, 0)]


screen starter_cave_map():
    $ current_room = starter_cave_state["room"]
    $ rooms = starter_cave_current_rooms()
    $ markers = {}
    for room_id, room in rooms.items():
        if room.get("boss") and starter_cave_room_enemy(room_id):
            $ markers[room_id] = ("boss.png", "◆", "#E2C681", (10, 10), 1.0)
        $ finding_id = starter_cave_room_finding(room_id)
        $ status = starter_cave_state["findings"].get(finding_id)
        if status and room_id not in markers:
            $ finding_icon = starter_cave_findings[finding_id]["map_icon"]
            $ markers[room_id] = (finding_icon, "■", "#BFDCE5", (68, 68), 0.35 if status == "depleted" else 1.0)
    use dungeon_room_map(rooms, current_room, "starter_cave", markers, starter_cave_room_enemy(current_room), starter_cave_room_enemy, starter_cave_route(current_room))

transform dungeon_room_enemy_position:
    xcenter 1650
    yalign 1.0
    yoffset -76
    zoom 0.72

screen dungeon_room_map(rooms, current_room, id_prefix, markers=None, enemy_id=None, enemy_at=None, route=()):
    default map_x = ui.adjustment()
    default map_y = ui.adjustment()
    $ pane_width, pane_height = 300, 534
    $ min_x = min(room["map_pos"][0] for room in rooms.values())
    $ min_y = min(room["map_pos"][1] for room in rooms.values())
    $ width = max(room["map_pos"][0] for room in rooms.values()) - min_x
    $ height = max(room["map_pos"][1] for room in rooms.values()) - min_y
    $ focus_x, focus_y = rooms[current_room]["map_pos"]
    $ focus_x, focus_y = focus_x - min_x, focus_y - min_y

    if enemy_id:
        add dungeon_enemy_image(enemy_id) at dungeon_room_enemy_position:
            id "dungeon_room_enemy"

    vbox:
        align (0.025, 0.56)
        xsize pane_width
        spacing 12
        viewport:
            id (id_prefix + "_map_viewport")
            xysize (pane_width, pane_height)
            child_size (pane_width + width, pane_height + height)
            xadjustment map_x
            yadjustment map_y
            xinitial (width // 2 if width + 112 <= pane_width else focus_x)
            yinitial (height // 2 if height + 112 <= pane_height else focus_y)
            mousewheel True
            draggable True
            fixed:
                xysize (pane_width + width, pane_height + height)
                use dungeon_map_nodes(rooms, current_room, id_prefix, markers, enemy_at, route,
                                      (pane_width // 2 - min_x, pane_height // 2 - min_y))
        textbutton _("К Найре"):
            id (id_prefix + "_map_center")
            style "starter_cave_button"
            xalign 0.5
            xfill False
            xpadding 24
            action [Function(map_x.change, focus_x), Function(map_y.change, focus_y)]

screen dungeon_map_nodes(rooms, current_room, id_prefix, markers, enemy_at, route, origin):
    $ route_edges = set(zip(route, route[1:]))
    fixed:
        for room_id, room in rooms.items():
            $ x, y = room["map_pos"]
            for destination in room["links"].values():
                if room_id < destination:
                    $ next_x, next_y = rooms[destination]["map_pos"]
                    $ on_route = (room_id, destination) in route_edges or (destination, room_id) in route_edges
                    add Solid("#78DF99A6" if on_route else "#87979D", xysize=(abs(next_x - x) or 6, abs(next_y - y) or 6)):
                        xcenter ((x + next_x) // 2 + origin[0])
                        ycenter ((y + next_y) // 2 + origin[1])

        for room_id, room in rooms.items():
            $ x, y = room["map_pos"]
            $ active = room_id == current_room
            fixed:
                xcenter (x + origin[0])
                ycenter (y + origin[1])
                xysize (112, 112)
                add Solid("#E2C681" if active else "#70848D")
                add Solid("#253740") align (0.5, 0.5) xysize (104, 104)
                if room_id in route:
                    add Solid("#62D58955") align (0.5, 0.5) xysize (104, 104)
                if markers and room_id in markers:
                    use starter_cave_map_icon(room_id, *markers[room_id])
                if active:
                    text "●":
                        id (id_prefix + "_map_current_" + room_id)
                        align (0.5, 0.5)
                        size 46
                        color "#58EB78"
                if enemy_at and player_talent("cat") == "hearing" and not active:
                    text ("1" if enemy_at(room_id) else "0"):
                        id (id_prefix + "_heard_" + room_id)
                        align (0.75, 0.25)
                        size 28
                        color "#FFD891"

screen starter_cave_map_icon(room_id, filename, symbol, tint, offset, opacity=1.0):
    $ path = "images/ui/starter_cave/" + filename
    fixed:
        id ("starter_cave_icon_" + room_id)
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
