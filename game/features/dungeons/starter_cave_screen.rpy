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
    use dungeon_directions(room_id,room,interactive=interactive)
    if interactive and room_id=="entrance":
        use dungeon_exit_tile("starter_cave_leave",("flee",None))
    elif interactive and starter_cave_state["completed"] and not blocker:
        use dungeon_exit_tile("starter_cave_fast_exit",("flee",None))
    frame:
        xcenter 2195
        yanchor 1.
        ypos 755
        xsize 610
        padding (18,16)
        background Solid("#180f26dc")
        vbox:
            xfill True
            spacing 9
            text renpy.translate_string(room["name"]) style "starter_cave_finding_status" size 43
            if interactive and not equipment_lock_hint():
                textbutton _("Экипировка") style "inventory_tab_button" text_size 30 xfill True action Show("nyra_character_sheet", initial_tab="equipment")
            if room.get("boss") and starter_cave_state["completed"]:
                text _("Пещера пройдена") id "starter_cave_completed" style "starter_cave_finding_status" color "#a6e2b9"
            elif total_bosses>1:
                text _("Боссы побеждены · [defeated_bosses]/[total_bosses]") id "starter_cave_boss_progress" style "starter_cave_finding_status"
            if enemy_id:
                $ enemy_level = dungeon_enemy_stats(enemy_id,starter_cave_difficulty(),room.get("route_risk"))["level"]
                $ group_size = 1+len(squad_cave_pack(room_id,enemy_id,starter_cave_difficulty()))
                text (encyclopedia_name(enemy_id)+renpy.translate_string(_(" · Ур. "))+str(enemy_level)) style "starter_cave_finding_status" size 30 text_align .5
                if group_size>1:
                    text _("Противников в комнате: [group_size]") id "starter_cave_group_size" style "starter_cave_finding_status"
                if aggressive:
                    text _("Путь закрыт до победы") id "starter_cave_aggressive" style "starter_cave_finding_status" color "#ffad95"
    $ show_finds = interactive and not blocker and (finding_id or room.get("searchable") or room_id in ("ore_corridor","inner_passage"))
    if enemy_id:
        hbox:
            xcenter (2195 if show_finds else 1410)
            ycenter (1295 if show_finds else 1210)
            spacing 18
            use starter_cave_finding_tile("starter_cave_fight",_("Сразиться"),"attack",dungeon_attack_action(("fight",enemy_id)),interactive,244)
            if blocker and not aggressive and player_talent("stealth")=="invisibility":
                use starter_cave_finding_tile("starter_cave_bypass",_("Обойти · [training_invisibility_cost] MP"),"bypass",Return(("bypass",enemy_id)),interactive and player["mp"]>=training_invisibility_cost,244)
    if not blocker and (finding_id or show_finds):
        $ finds = room.get("vault") or ([room["finding"]] + room["extras"] if room.get("extras") else [finding_id])
        $ chests = [entry for entry in finds if starter_cave_state["findings"].get(entry) in ("found","depleted") and starter_cave_findings[entry].get("loot_profile")]
        for i, chest in enumerate(chests):
            $ center = 1380 + int((i - (len(chests)-1)/2.) * 450)
            use cave_world_chest(chest, center, finds.index(chest), interactive)
        $ other_finds = [(idx, entry) for idx, entry in enumerate(finds) if entry not in chests]
        if show_finds and other_finds:
            $ columns = min(2,len(other_finds))
            $ rows = (len(other_finds)+columns-1)//columns
            grid columns rows:
                xcenter 1380
                ycenter (360 if chests else 1190 if enemy_id else 720)
                spacing 24
                for index,entry in other_finds:
                    use starter_cave_finding_actions(room_id,entry,starter_cave_state["findings"].get(entry),index)
                if len(other_finds)%columns:
                    null width 1 height 1

screen cave_world_chest(entry, center, index, interactive):
    $ finding = starter_cave_findings[entry]
    $ art = finding.get("art_name", entry)
    $ ornate = art == "guardian_chest"
    $ empty = starter_cave_state["findings"][entry] == "depleted"
    $ opened = empty or entry in starter_cave_state.get("chests", {})
    $ locked = not opened and starter_cave_finding_locked(entry)
    $ path = "images/ui/dungeon_findings/" + art + ("_empty" if empty else "_open" if opened else "") + ".webp"
    # Fit visible bounds, including the raised lid, to the same floor contact.
    $ span = 395 if ornate else 320
    $ art_width, baseline = (((210,252) if opened else (243,230)) if ornate else ((214,250) if opened else (230,232)))
    $ side = round(span * 256 / art_width)
    $ top = 1060 - round(side * baseline / 256)
    $ suffix = ("_"+entry) if index else ""
    add SquadGroundShadow(span+36) xcenter center ycenter 1044
    if interactive and not empty and not locked:
        imagebutton:
            id ("starter_cave_harvest"+suffix)
            idle Transform(game_art(path), xysize=(side,side))
            hover Transform(game_art(path), xysize=(side,side), matrixcolor=BrightnessMatrix(.10))
            focus_mask True
            xcenter center
            ypos top
            alt renpy.translate_string(finding["action"])
            action Return(("harvest",entry))
    else:
        add game_art(path) xysize (side,side) xcenter center ypos top
    if empty:
        add "images/ui/dungeon_findings/searched.svg" xysize (62,62) xcenter (center+span//2-16) ycenter 1030
    elif interactive and locked:
        vbox:
            xcenter center
            ypos 1090
            spacing 6
            use starter_cave_finding_actions(starter_cave_state["room"],entry,"found",index)

screen starter_cave_finding_actions(room_id, finding_id, status, index=0):
    $ finding = starter_cave_findings.get(finding_id)
    $ size = 216 if renpy.variant("touch") else 186
    $ suffix = ("_"+finding_id) if index else ""
    vbox:
        xalign .5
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
                use starter_cave_finding_tile("starter_cave_harvest"+suffix, finding["action"], finding.get("art_name", finding_id),
                    Return(("harvest", finding_id)), not problem, size)
            if problem:
                text renpy.translate_string(problem) id "starter_cave_harvest_problem" style "starter_cave_finding_status"
        elif status == "depleted":
            fixed:
                xysize (size,size)
                add Transform(cave_empty_art(finding_id),xysize=(size,size),fit="contain")
                add "images/ui/dungeon_findings/searched.svg" align (1.,1.) xysize (66,66)
        elif room_id not in starter_cave_state.get("empty_searched", ()):
            use starter_cave_finding_tile("starter_cave_inspect", _("Осмотреться"), "inspect",
                Return(("inspect", finding_id)), True, size)


screen starter_cave_finding_tile(button_id, title, art_name, tile_action, enabled, size):
    $ art_path = "images/ui/dungeon_findings/" + art_name + ".webp"
    if art_name=="attack":
        $ art_path = "images/ui/combat/attack.webp"
    elif art_name=="bypass":
        $ art_path = "images/ui/dungeon_map/bypass.svg"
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
    $ side = 70 if filename=="boss.webp" else 34
    fixed:
        id ("starter_cave_icon_" + room_id)
        pos ((21,21) if side==70 else offset)
        xysize (side,side)
        at Transform(alpha=opacity)
        add Transform(game_art(path), xysize=(side,side), fit="contain")

style starter_cave_button is academy_activity_button:
    xfill True
    background Solid("#29313C")
    hover_background Solid("#465159")
    insensitive_background Solid("#20262D")

style starter_cave_button_text is academy_activity_button_text:
    align (0.5, 0.5)

screen cave_door_choice(dest):
    modal True
    zorder 180
    key "game_menu" action Return("cancel")
    add Solid("#10091eb0")
    $ strength = max(1,player_stat_value("atk"))
    $ remaining, maximum = cave_door_hp(dest)
    $ required_atk = cave_door_requirement(dest)
    $ strikes = (remaining + strength - 1) // strength
    frame:
        align (.5,.5)
        background opaque_panel
        padding (74,64)
        vbox:
            spacing 22
            text _("Запертая дверь") size 54 color "#FFD992"
            bar value StaticValue(remaining,maximum) xysize (820,24) left_bar Solid("#f7b856") right_bar Solid("#503347") thumb None
            text _("Прочность [remaining]/[maximum] · Атака [strength]") size 34
            if strength < required_atk:
                text _("Нужно [required_atk] атаки. Используйте отмычку.") size 30 color "#FF998C"
            else:
                text _("Ударов до разрушения: [strikes]") size 30 color "#AAEDBD"
                if strikes > 1:
                    $ recoil = cave_door_recoil(strength, remaining)
                    text _("Отдача за этот удар: −[recoil] HP") size 30 color "#FFB697"
                    if recoil >= player["hp"]:
                        text _("Найра потеряет сознание!") size 30 color "#FF706F"
            textbutton _("Выбить · ударить") id "door_force" style "modal_primary_button" xfill True sensitive (strength >= required_atk) action Return("force")
            textbutton _("Вскрыть отмычкой") id "door_pick" style "modal_action_button" xfill True sensitive inventory_has("lockpick") action Return("pick")
            textbutton _("Отойти") id "door_cancel" style "modal_action_button" xfill True action Return("cancel")

screen cave_difficulty_picker(level):
    modal True
    key "game_menu" action Return(0)
    use nyra_player_panel(_("Начальная пещера"),_("Назад"),Return(0),(1550,1140)):
        vbox:
            pos (95,164)
            spacing 18
            for difficulty,title,icon,rank in ((1,_("Обычная"),"ore_vein",""),(2,_("Средняя"),"common_chest","D"),(3,_("Сложная"),"guardian_chest","C")):
                $ cost = expedition_cost(difficulty)
                $ low,high = cave_room_range(difficulty,level)
                $ allowed = guild_cave_difficulty_allowed(difficulty)
                $ ready = allowed and energy_can_spend(cost)
                button:
                    style "modal_button"
                    xysize (1360,150)
                    sensitive ready
                    action Return(difficulty)
                    fixed:
                        add ("images/ui/dungeon_findings/"+icon+".webp") xysize (118,118) yalign .5
                        vbox:
                            xpos 142
                            yalign .5
                            text title size 38 color ("#ffeda8" if ready else "#b7a8b9")
                            text "{}–{} комнат".format(low,high) size 28
                        if not ready:
                            add "images/ui/hud/ui_lock.webp" xysize (72,72) align (.5,.5)
                            text (("Ранг "+rank) if not allowed else _("Мало энергии")) pos (724,.5) yanchor .5 size 27
                        hbox:
                            align (.97,.5)
                            spacing 8
                            text str(cost) size 42 color "#ffdb75" yalign .5
                            for n in range(4):
                                add ("images/ui/hud/energy/energy_"+("active" if n<cost else "empty")+".webp") xysize (43,97)
            text _("Возможная добыча · шёлк, клыки, руда, экипировка, рецепты") size 30 color "#ffda81"
            for tier in (1,2,3):
                if tier not in first_cave_clears:
                    text _("Первая зачистка · сложность [tier] · +[tier]0 зол.") size 27
            if pinned_blueprint:
                text blueprint_shortage() size 27 xmaximum 1340
            text _("Энергия списывается один раз за спуск. Тайные комнаты не входят в расчёт.") size 29 xalign .5
            textbutton _("Остаться на площадке") style "modal_button" xalign .5 action Return(0)
