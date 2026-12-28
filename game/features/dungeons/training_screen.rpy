screen training_dungeon_map():
    $ current_room = training_run.get("room", "entrance")
    use dungeon_room_map(training_dungeon_rooms, current_room, "training", enemy_id=training_room_enemy(current_room))

screen training_dungeon_actions():
    use poke_sprite("nyra","nyra","nyra curious")
    $ room_id = training_run["room"]
    $ room = training_dungeon_rooms[room_id]
    $ enemy_id = training_room_enemy(room_id)
    $ blocker = training_room_blocker(room_id)
    use dungeon_directions(room_id,room,training=True)
    if room.get("exit") and not blocker:
        use dungeon_exit_tile("training_room_exit",("leave",None))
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
            if not equipment_lock_hint():
                textbutton _("Экипировка") style "inventory_tab_button" text_size 30 xfill True action Show("nyra_character_sheet", initial_tab="equipment")
            if enemy_id:
                text encyclopedia_name(enemy_id) style "starter_cave_finding_status" size 32
    hbox:
        xcenter (1410 if enemy_id else 1280)
        ycenter (1210 if enemy_id else 720)
        spacing 18
        if enemy_id:
            use starter_cave_finding_tile("training_room_encounter",_("К противнику"),"attack",dungeon_attack_action(("fight",enemy_id)),True,260)
        if room_id=="slime_hall" and not blocker and not training_run["niche_checked"]:
            use starter_cave_finding_tile("training_inspect_niche",_("Осмотреть нишу"),"inspect",Return(("niche",None)),True,260)
        if room_id=="side_room" and not training_run["side_collected"]:
            use starter_cave_finding_tile("training_search_side",_("Осмотреться"),"inspect",Return(("search_side",None)),True,260)
