# Visible bounds of the full-body WebPs, then desired width in room coordinates.
# Keep the feet on the same floor plane despite different transparent margins.
define dungeon_room_profiles = {
    "acid_centipede": ((0,195,1024,633), 1000),
    "ash_salamander": ((62,344,900,460), 940),
    "basalt_construct": ((37,231,950,751), 940),
    "blade_stalker": ((11,195,1000,641), 860),
    "beetle": ((78,225,873,599), 745),
    "cave_mimic": ((108,72,1076,1134), 620),
    "cave_moth": ((8,132,1239,925), 820),
    "cave_rat": ((30,23,1475,935), 735),
    "crystal_crab": ((0,170,1024,668), 910),
    "ember_lizard": ((34,389,1184,596), 900),
    "forest_queen": ((37,282,950,700), 940),
    "frost_crawler": ((0,170,1024,684), 865),
    "mana_wisp": ((194,268,676,506), 680),
    "moss_slug": ((14,52,1234,929), 745),
    "rootling": ((0,170,1017,684), 740),
    "sewer_weaver": ((37,181,950,800), 930),
    "shade_hound": ((17,320,990,644), 855),
    "silk_spider": ((37,307,950,675), 790),
    "slime": ((143,345,736,367), 615),
    "sporecap": ((198,182,616,599), 640),
    "stone_guardian": ((27,48,1198,1173), 860),
    "venom_spider": ((20,262,1217,796), 800),
    "vishap": ((12,389,1000,580), 950),
}

# Offsets are relative to the floor, not the bottom of the transparent canvas.
# Contact points are fractions of the displayed width (x from left, y above bottom).
define dungeon_room_ground = {
    "beetle": (19, .98, .075, ((.005,.064),(.347,.111),(.38,.003),(.79,.035),(.995,.076))),
    "acid_centipede": (79, .96, .135, ((.28,.072),(.465,.119),(.52,.16),(.653,.157),(.73,.139),(.815,.133),(.88,.14),(.93,.146),(.97,.165))),
}
define dungeon_room_clearance = {"cave_bat": 115, "cave_moth": 155, "mana_wisp": 185}

init python:
    def dungeon_room_figure(enemy_id):
        profile = dungeon_room_profiles.get(enemy_id)
        art = enemy_combat_art(enemy_id) if profile else None
        if not art:
            # Preserve the bat's animated wing cycle and any future idle art.
            return Transform(dungeon_enemy_image(enemy_id), zoom=.83)
        bounds, width = profile
        height = round(width * bounds[3] / bounds[2])
        body = Transform(art, crop=bounds)
        return Transform(body, xysize=(width,height), xzoom=dungeon_idle_facing(enemy_id))

transform dungeon_room_enemy_position:
    xcenter 1410
    ypos 1060
    yanchor 1.0

define web_floor = {
    "entrance":dict(map_pos=(0,0),links={"forward":"silk"}),
    "silk":dict(map_pos=(0,-150),links={"back":"entrance","right":"nest"}),
    "nest":dict(map_pos=(150,-150),links={"left":"silk","forward":"queen"}),
    "queen":dict(map_pos=(150,-300),links={"back":"nest"},boss=True),
}

screen dungeon_room_subject(enemy_id, center=1410):
    $ room_x = center + {"acid_centipede": -24, "ash_salamander": 12}.get(enemy_id, 0)
    $ lift = dungeon_room_clearance.get(enemy_id, 0)
    $ body_width = dungeon_room_profiles.get(enemy_id, (None, 800))[1]
    $ drop, span, inset, contacts = dungeon_room_ground.get(enemy_id, (0, .46 if lift else .79, None, ()))
    $ bottom = 1060 + drop - lift
    $ shadow_y = bottom - round(body_width * inset) if inset else 1042
    add SquadGroundShadow(round(body_width * span)) xcenter room_x ycenter shadow_y
    for fx, fy in contacts:
        add SquadGroundShadow(round(body_width * .125)) xcenter (room_x + round(body_width * (fx - .5))) ycenter (bottom - round(body_width * fy))
    add dungeon_room_figure(enemy_id) at monster_idle_motion(enemy_id):
        xcenter room_x
        ypos bottom
        yanchor 1.0
        id "dungeon_room_enemy"

# Direct encounters have no exploration screen. Keep story backgrounds intact.
screen dungeon_encounter_glimpse(enemy_id, arena=None, encounter=None, artwork=None, roster=None):
    zorder 148
    if artwork:
        add artwork xysize (config.screen_width, config.screen_height)
    elif encounter == "field":
        if arena == "beginner_forest_stream":
            add "beginner_stream_bg"
        elif arena == "beginner_spider_hollow":
            add "beginner_spider_hollow_bg"
        else:
            add "beginner_forest_bg"
    elif encounter in ("story", "patrol"):
        if arena == "forest":
            add "beginner_forest_bg"
        else:
            add "images/locations/dungeons/plain_forward.webp" xysize (config.screen_width, config.screen_height)
    if encounter is not None:
        add "nyra holding_map" at nyra_courtyard_position
    use dungeon_room_subject(enemy_id)
    for guest in (roster or ()):
        if guest and guest not in squad_members:
            frame:
                id "encounter_story_guest"
                align (.5, .92)
                background modal_surface("#241732ee","#ffd992","#624472")
                padding (24,14)
                hbox:
                    spacing 20
                    add character_portrait(guest) xysize (112,112) fit "contain"
                    vbox:
                        yalign .5
                        text _("Сюжетный союзник") color "#FFD992" size 30
                        text character_name(guest) size 38 color "#FFF1DA" substitute False

screen dungeon_room_map(rooms, current_room, id_prefix, markers=None, enemy_id=None):
    if enemy_id:
        use dungeon_room_subject(enemy_id, 1140 if id_prefix == "web" else 1410)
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

init python:
    def floor_grid(rooms):
        xs,ys = zip(*(r["map_pos"] for r in rooms.values()))
        cols = max(13, (max(xs)-min(xs)+149)//150+3)
        rows = max(7, (max(ys)-min(ys)+149)//150+3)
        ox = (cols-(max(xs)-min(xs))//150)//2*150+75-min(xs)
        oy = (rows-(max(ys)-min(ys))//150)//2*150+75-min(ys)
        cells = [(i*150+75,j*150+75) for i in range(cols) for j in range(rows)
                 if all(abs(i*150+75-x-ox)>=115 or abs(j*150+75-y-oy)>=115 for x,y in zip(xs,ys))]
        return cols,rows,(ox,oy),cells

transform dungeon_watcher(delay, direction, tint):
    anchor (.5,.5)
    subpixel True
    matrixcolor TintMatrix(tint)
    alpha 0.
    pause delay
    block:
        xoffset (-33*direction) yoffset 15
        ease .42 alpha .74
        ease 1.65 xoffset (32*direction) yoffset 5 knot -31
        ease .48 alpha 0.
        pause (3.5+delay*.19)
        repeat

screen dungeon_floor_plan(rooms,current_room,id_prefix,markers=None):
    modal True
    zorder 190
    default last_tap = (None,0)
    key "game_menu" action Hide("dungeon_floor_plan")
    default grid = floor_grid(rooms)
    $ cols,rows,origin,empty_cells = grid
    $ scale = min(2040./(150*cols),1000./(150*rows))
    button:
        background Solid("#10091ed9")
        xfill True
        yfill True
        action Hide("dungeon_floor_plan")
    frame:
        modal True
        align (.5,.5)
        xysize (2200,1320)
        background opaque_panel
        padding (0,0)
        text (_("Начальная пещера") if id_prefix=="starter_cave" else _("Логово пауков") if id_prefix=="web" else _("Учебное подземелье")) xalign .5 ypos 54 color "#ffd992" size 52
        textbutton "×" id "floor_close" align (.965,.045) style "modal_action_button" action Hide("dungeon_floor_plan")
        fixed:
            align (.5,.5)
            xysize (cols*150,rows*150)
            at Transform(zoom=scale)
            add Tile("images/ui/dungeon_map/fog.svg")
            for i,tint in enumerate(("#ffda56","#ff484c","#73ff92","#ff9f51","#a8ff91")):
                if i < len(empty_cells):
                    $ point = empty_cells[(i*len(empty_cells))//min(5,len(empty_cells))]
                    add "images/ui/dungeon_map/eyes.svg" pos point at dungeon_watcher(.25+.46*i,1 if i%2 else -1,tint)
            use dungeon_map_nodes(rooms,current_room,id_prefix,markers,origin)
        if id_prefix=="starter_cave":
            text _("Двойное нажатие — идти в комнату по свободному пути") align (.5,.95) size 34 color "#ffedc9"

        elif id_prefix=="web":
            text renpy.translate_string(web_rooms[min(web_wave,len(web_rooms)-1)]) align (.5,.95) size 36 color "#ffedc9"
        else:
            text renpy.translate_string(rooms[current_room]["name"]) align (.5,.95) size 36 color "#ffedc9"

screen dungeon_map_nodes(rooms, current_room, id_prefix, markers, origin):
    fixed:
        for room_id, room in rooms.items():
            $ x, y = room["map_pos"]
            for destination in room["links"].values():
                if room_id < destination:
                    $ next_x, next_y = rooms[destination]["map_pos"]
                    add Solid("#d1ac78", xysize=(abs(next_x - x) or 6, abs(next_y - y) or 6)):
                        xcenter ((x + next_x) // 2 + origin[0])
                        ycenter ((y + next_y) // 2 + origin[1])

        for room_id, room in rooms.items():
            $ x, y = room["map_pos"]
            $ active = room_id == current_room
            fixed:
                xcenter (x + origin[0])
                ycenter (y + origin[1])
                xysize (112, 112)
                $ rim = "#72f0b2" if active else "#ef7079" if room.get("boss") else "#dcb775" if room.get("treasure") else "#9286ad"
                add Solid(rim)
                add Solid("#23453f" if active else "#332845") align (0.5, 0.5) xysize (104, 104)
                if room_id=="entrance" and not active:
                    text _("Вход") align (.5,.5) size 27 color "#ffe4af"
                if id_prefix=="starter_cave" and room.get("boss") and not active and cave_door_locked(room_id):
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
