transform dungeon_room_enemy_position:
    xcenter 1650
    yalign 1.0
    yoffset -76
    zoom 0.72

screen dungeon_room_map(rooms, current_room, id_prefix, markers=None, enemy_id=None):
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
                use dungeon_map_nodes(rooms, current_room, id_prefix, markers,
                                      (pane_width // 2 - min_x, pane_height // 2 - min_y))
        textbutton _("К Найре"):
            id (id_prefix + "_map_center")
            style "starter_cave_button"
            xalign 0.5
            xfill False
            xpadding 24
            action [Function(map_x.change, focus_x), Function(map_y.change, focus_y)]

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
    hide nyra
    hide screen starter_cave_map
    hide training_slime_sprite
    hide training_beetle_sprite
    hide screen training_dungeon_map
    return
