screen starter_cave_actions(interactive=True):
    if interactive:
        use poke_sprite("nyra","nyra","nyra holding_map")
    $ room_id = starter_cave_state["room"]
    $ room = starter_cave_current_rooms()[room_id]
    $ enemy_id = starter_cave_room_enemy(room_id)
    $ blocker = starter_cave_room_blocker(room_id)
    $ aggressive = starter_cave_enemy_aggressive(enemy_id, room_id) or bool(enemy_id and room.get("boss"))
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
        background Frame(inventory_art+"inventory_panel.webp",85,85)

        vbox:
            spacing 14
            text renpy.translate_string(room["name"]) size 48 color "#FFF1C1" xalign 0.5
            add Solid("#A48F6B") xysize (travel_width, 2)

            for direction in ("forward","left","right"):
                if direction in room["links"]:
                    use cave_travel_link(room_id,room,direction,travel_width,interactive)

            if enemy_id:
                $ enemy_level = dungeon_enemy_stats(enemy_id, starter_cave_difficulty(), room.get("route_risk"))["level"]
                text renpy.translate_string(_("{name} · Ур. {level}")).format(name=encyclopedia_name(enemy_id), level=enemy_level) color "#E9DCEF" size 32
                $ support_count = len(squad_cave_pack(room_id, enemy_id, starter_cave_difficulty()))
                if support_count:
                    $ group_size = support_count + 1
                    text _("Противников в комнате: [group_size]") id "starter_cave_group_size" color "#FFD992" size 29
                if aggressive:
                    text _("Агрессивный противник. Победи его, чтобы пройти дальше.") id "starter_cave_aggressive" color "#FFD891" size 26
                use travel_button("starter_cave_fight", _("Сразиться"), Return(("fight",enemy_id)),travel_width,enabled=interactive)
                if blocker and not aggressive and not room.get("boss") and player_talent("stealth") == "invisibility":
                    use travel_button("starter_cave_bypass", _("Невидимость ([training_invisibility_cost] MP)"), Return(("bypass",enemy_id)),travel_width,enabled=interactive and player["mp"]>=training_invisibility_cost)

            if room_id == "entrance":
                use travel_button("starter_cave_leave", _("Выйти на площадку"), Return(("flee", None)),
                                  travel_width, direction="exit", enabled=interactive)
            elif starter_cave_state["completed"]:
                use travel_button("starter_cave_fast_exit", _("Идти на выход"), Return(("flee", None)),
                                  travel_width, direction="exit", enabled=interactive)
            if room.get("boss") and starter_cave_state["completed"]:
                text _("Пещера пройдена") id "starter_cave_completed" size 36 color "#A6E2B9"
            elif total_bosses > 1:
                text _("Боссы побеждены · [defeated_bosses]/[total_bosses]") id "starter_cave_boss_progress" size 30 color "#FFD891"


            if "back" in room["links"]:
                use cave_travel_link(room_id,room,"back",travel_width,interactive)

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
            if finding.get("tool") or finding.get("map_icon")=="potion.webp":
                add Transform(cave_empty_art(finding),xysize=(size*2,size*2),fit="contain")
            else:
                text renpy.translate_string(finding["depleted_text"]) style "starter_cave_finding_status"
        elif room_id not in starter_cave_state.get("empty_searched", ()):
            use starter_cave_finding_tile("starter_cave_inspect", _("Осмотреться"), "inspect",
                Return(("inspect", finding_id)), True, size)


screen starter_cave_finding_tile(button_id, title, art_name, tile_action, enabled, size):
    $ art_path = "images/ui/dungeon_findings/" + art_name + ".webp"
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
            add Transform(game_art(art_path), xysize=(size - 22, size - 78), fit="contain") align (0.5, 0.0)
            text renpy.translate_string(title):
                style "starter_cave_finding_status"
                align (0.5, 1.0)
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
            $ markers[room_id] = ("boss.webp", "◆", "#E2C681", (10, 10), 1.0)
        $ finding_id = starter_cave_room_finding(room_id)
        $ status = starter_cave_state["findings"].get(finding_id)
        if room.get("treasure") and starter_cave_room_enemy(room_id):
            $ markers[room_id] = ("chest.webp","", "#ffce58",(39,39),1.)
        if cave_door_locked(room_id) and not room.get("boss"):
            $ markers[room_id] = ("lock.webp","", "#ffce58",(39,39),1.)
        if status and room_id not in markers:
            $ finding_icon = starter_cave_findings[finding_id]["map_icon"]
            $ markers[room_id] = (finding_icon, "■", "#BFDCE5", (68, 68), 0.35 if status == "depleted" else 1.0)
    use dungeon_room_map(rooms, current_room, "starter_cave", markers, starter_cave_room_enemy(current_room))

screen starter_cave_map_icon(room_id, filename, symbol, tint, offset, opacity=1.0):
    $ path = "images/ui/hud/ui_lock.webp" if filename=="lock.webp" else "images/ui/starter_cave/" + filename
    fixed:
        id ("starter_cave_icon_" + room_id)
        pos offset
        xysize (34, 34)
        at Transform(alpha=opacity)
        add Transform(game_art(path), xysize=(34, 34), fit="contain")

style starter_cave_button is academy_activity_button:
    xfill True
    background Solid("#29313C")
    hover_background Solid("#465159")
    insensitive_background Solid("#20262D")

style starter_cave_button_text is academy_activity_button_text:
    align (0.5, 0.5)

screen cave_travel_link(room_id,room,direction,travel_width,interactive):
    $ destination = room["links"][direction]
    $ can_move = interactive and starter_cave_can_move(room_id, direction)
    $ direction_label = dungeon_direction_names[direction]
    $ risk = room.get("route_risks", {}).get(direction)
    if risk is not None and len(set(room["route_risks"].values())) > 1:
        $ route_label = _("короткий путь") if risk == max(room["route_risks"].values()) else (_("усиленные враги") if risk else _("длинный путь"))
        $ direction_label = "{} · {}".format(renpy.translate_string(direction_label), renpy.translate_string(route_label))
    if cave_door_locked(destination):
        if not starter_cave_room_enemy(room_id):
            use travel_button("starter_cave_door_"+direction,renpy.translate_string(direction_label)+_(" · Замок"),Return(("door",destination)),travel_width,enabled=interactive)
    else:
        if starter_cave_current_rooms()[destination].get("vault"):
            $ direction_label = _("В кладовую")
        if can_move or not interactive:
            use travel_button("starter_cave_" + direction, direction_label,
                      Return(("move", destination)), travel_width, direction=direction, enabled=can_move)

screen cave_door_choice(dest):
    modal True
    zorder 180
    key "game_menu" action Return("cancel")
    add Solid("#10091eb0")
    $ strength = max(1,player_stat_value("atk"))
    $ remaining = 6+4*starter_cave_difficulty()-starter_cave_state.get("door_damage",{}).get(dest,0)
    frame:
        align (.5,.5)
        background Frame(inventory_art+"inventory_panel.webp",85,85)
        padding (74,64)
        vbox:
            spacing 22
            text _("Запертая дверь") size 54 color "#FFD992"
            text _("Прочность [remaining]  ·  Атака Найры [strength]") size 34
            textbutton _("Выбить · ударить") id "door_force" style "modal_primary_button" xfill True action Return("force")
            textbutton _("Вскрыть отмычкой") id "door_pick" style "modal_action_button" xfill True sensitive inventory_has("lockpick") action Return("pick")
            textbutton _("Отойти") id "door_cancel" style "modal_action_button" xfill True action Return("cancel")
