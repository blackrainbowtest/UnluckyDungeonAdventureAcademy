transform dungeon_room_enemy_position:
    xcenter 1650
    yalign 1.0
    yoffset -76
    zoom 0.72

screen dungeon_room_map(rooms, current_room, id_prefix, markers=None, enemy_id=None):
    if enemy_id:
        add dungeon_enemy_image(enemy_id) at dungeon_room_enemy_position:
            id "dungeon_room_enemy"
    button:
        id (id_prefix+"_map_open")
        align (.025,.5)
        style "modal_primary_button"
        xysize (210,210)
        action Show("dungeon_floor_plan",rooms=rooms,current_room=current_room,id_prefix=id_prefix,markers=markers)
        vbox:
            align (.5,.5)
            add Transform("images/ui/hud/hud_icon_world_map.webp",xysize=(112,112),fit="contain") xalign .5
            text _("Карта") xalign .5 size 38 color "#ffe6af"

screen dungeon_floor_plan(rooms,current_room,id_prefix,markers=None):
    modal True
    zorder 190
    default last_tap = (None,0)
    key "game_menu" action Hide("dungeon_floor_plan")
    $ xs = [r["map_pos"][0] for r in rooms.values()]
    $ ys = [r["map_pos"][1] for r in rooms.values()]
    $ span_x,span_y = max(xs)-min(xs)+132,max(ys)-min(ys)+132
    $ scale = min(1.55,2010./span_x,970./span_y)
    button:
        background Solid("#10091ed9")
        xfill True
        yfill True
        action Hide("dungeon_floor_plan")
    frame:
        align (.5,.5)
        xysize (2200,1320)
        background Frame(inventory_art+"inventory_panel.webp",85,85)
        padding (0,0)
        text _("Карта этажа") xalign .5 ypos 54 color "#ffd992" size 52
        textbutton "×" id "floor_close" align (.965,.045) style "modal_action_button" action Hide("dungeon_floor_plan")
        fixed:
            align (.5,.5)
            xysize (span_x,span_y)
            at Transform(zoom=scale)
            use dungeon_map_nodes(rooms,current_room,id_prefix,markers,(66-min(xs),66-min(ys)))
        if id_prefix=="starter_cave":
            text _("Двойное нажатие — идти в комнату по свободному пути") align (.5,.95) size 34 color "#ffedc9"

screen dungeon_map_nodes(rooms, current_room, id_prefix, markers, origin):
    fixed:
        for room_id, room in rooms.items():
            $ x, y = room["map_pos"]
            for destination in room["links"].values():
                if room_id < destination:
                    $ next_x, next_y = rooms[destination]["map_pos"]
                    add Solid("#87979D", xysize=(abs(next_x - x) or 6, abs(next_y - y) or 6)):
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
                if room_id=="entrance" and not active:
                    text _("Вход") align (.5,.5) size 27 color "#ffe4af"
                if room.get("boss") and not active and cave_door_locked(room_id):
                    add Transform("images/ui/hud/ui_lock.webp",xysize=(36,36)) align (.92,.92)
                if markers and room_id in markers:
                    use starter_cave_map_icon(room_id, *markers[room_id])
                if active:
                    text "●":
                        id (id_prefix + "_map_current_" + room_id)
                        align (0.5, 0.5)
                        size 46
                        color "#58EB78"

                if id_prefix=="starter_cave" and not active:
                    button:
                        id ("cave_node_"+room_id)
                        xysize (112,112)
                        background None
                        hover_background Solid("#ffda7b35")
                        action Function(cave_double_tap,room_id)

label dungeon_hide_expedition_scene:
    hide nyra
    hide screen dungeon_floor_plan
    hide screen starter_cave_map
    hide training_slime_sprite
    hide training_beetle_sprite
    hide screen training_dungeon_map
    return
