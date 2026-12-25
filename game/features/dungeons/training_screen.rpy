screen training_dungeon_map():
    $ current_room = training_run.get("room", "entrance")
    use dungeon_room_map(training_dungeon_rooms, current_room, "training", enemy_id=training_room_enemy(current_room))

screen training_dungeon_actions():
    use poke_sprite("nyra","nyra","nyra curious")
    $ room_id = training_run["room"]
    $ room = training_dungeon_rooms[room_id]
    $ enemy_id = training_room_enemy(room_id)
    $ blocker = training_room_blocker(room_id)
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

            for direction in ("forward","left","right"):
                if direction in room["links"]:
                    use training_travel_link(room,blocker,direction,travel_width)

            if room_id == "slime_hall" and not blocker and not training_run["niche_checked"]:
                textbutton _("Осмотреть нишу"):
                    id "training_inspect_niche"
                    style "starter_cave_button"
                    action Return(("niche", None))
            if enemy_id:
                text encyclopedia_name(enemy_id) color "#E9DCEF" size 32
                use travel_button("training_room_encounter", _("К противнику"), Return(("fight", enemy_id)), travel_width)
            if room_id == "side_room" and not training_run["side_collected"]:
                textbutton _("Осмотреться"):
                    id "training_search_side"
                    style "starter_cave_button"
                    action Return(("search_side", None))
            if room.get("exit") and not blocker:
                use travel_button("training_room_exit", _("Выйти с добычей"), Return(("leave", None)),
                                  travel_width, direction="exit")
            if "back" in room["links"]:
                use training_travel_link(room,blocker,"back",travel_width)

screen training_travel_link(room,blocker,direction,travel_width):
    $ destination = room["links"][direction]
    $ title = renpy.translate_string(dungeon_direction_names[direction])
    if destination == "side_room" and not training_run["side_open"]:
        $ title = renpy.translate_string(_("Направо · {cost} ед. энергии")).format(cost=training_side_cost)
    $ can_move = not (blocker and direction == room.get("blocked"))
    use travel_button("training_move_" + direction, title, Return(("move", destination)),
                      travel_width, direction=direction, enabled=can_move)
