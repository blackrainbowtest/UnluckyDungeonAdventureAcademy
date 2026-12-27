# Centres of independent controls on the 1672 × 941 landscape.
define campus_points = (
    ("training_grounds",270,353,354),
    ("academy_hall",836,296,280),
    ("dormitory_5",1356,364,270),
    ("academy_courtyard",836,526,274),
    ("academy_garden",307,624,242),
    ("library",1334,657,230),
    ("bus_stop",202,837,319),
    ("main_gate",836,867,270),
)

init python:
    def campus_icon(room):
        prefix = "academy_to_" if room in ("academy_hall", "academy_courtyard", "bus_stop") else "academy_route_"
        return "images/ui/actions/" + prefix + room + ".webp"

    def campus_parent(room):
        if room in dormitory_5_shared_rooms or room=="dormitory_5_corridor":
            return "dormitory_5"
        if room in ("academy_classroom","academy_left_wing","academy_right_wing",
                    "dining_hall","quest_board","academy_guild","academy_workshop_hall",
                    "academy_alchemy","academy_forge","gym","director_office",
                    "staff_room","school_shower","changing_room"):
            return "academy_hall"
        if room=="greenhouse":
            return "academy_garden"
        return room

    def campus_residents():
        result = {}
        for room in location_database:
            for person in room_occupants(room):
                result.setdefault(campus_parent(room),{})[person] = room
        return result

    def campus_destinations():
        # Additional unlocked outdoor destinations stay reachable from the square.
        points = {key for key,x,y,w in campus_points}
        return [key for key in academy_courtyard_destinations
                if key not in points and academy_location_available(key)]

transform campus_hover:
    subpixel True
    on idle, insensitive:
        ease .13 zoom 1.0
    on hover:
        ease .13 zoom 1.045

screen world_map(story_mode=False):
    modal True
    zorder 150
    $ close_map = Function(tutorial_focus_miss,"world_map","map_main_gate") if guild_gate_tutorial else Hide("world_map")
    key "game_menu" action close_map
    $ current = world_state["current_location"]
    $ residents = campus_residents()
    $ guided = "main_gate" if guild_gate_tutorial else campus_parent(quest_waypoint())
    $ blocked = forest_map_blocked()
    $ others = campus_destinations()
    default expanded = False
    add Solid("#151222")
    fixed:
        xysize (1672,941)
        at Transform(zoom=1.5,align=(.5,.5))
        add "images/maps/academy_map.webp"
        for location_id,x,y,width in campus_points:
            $ target = location_database[location_id].get("map_destination",location_id)
            $ available = academy_location_available(location_id) and not blocked and not story_mode and (not guild_gate_tutorial or target=="main_gate")
            $ here = campus_parent(current)==location_id
            $ guide = available and guided==location_id
            $ title = _("Академия") if location_id=="academy_hall" else renpy.translate_string(location_database[location_id]["name"])
            $ tint = "#245c50" if guide else "#28436a" if here else "#281d40"
            $ border = "#90fbc4" if guide else "#9be4ff" if here else "#e1b977"
            if target==current:
                $ route = Hide("world_map")
            elif academy_refusal(target):
                $ route = [Hide("world_map"),SetVariable("academy_stay_reason",academy_refusal(target)),Jump("academy_stay")]
            else:
                $ route = [Hide("world_map"),SetDict(world_state,"current_location",target),SetVariable("guild_gate_tutorial",False),Jump("academy_location")]
            button:
                id ("map_"+location_id)
                at campus_hover
                xcenter x
                ycenter y
                xysize (width,64)
                padding (10,4)
                background modal_surface(tint,border,"#65547d")
                hover_background modal_surface("#513575","#fff0ae","#9676ad")
                insensitive_background modal_surface("#383545","#93899e","#554d63")
                sensitive available
                action route
                alt title
                hbox:
                    align (.5,.5)
                    spacing 8
                    fixed:
                        xysize (36,36)
                        yalign .5
                        add Transform(campus_icon(location_id), xysize=(36,36), alpha=1.0 if available else .55)
                        if not available:
                            add "images/ui/hud/ui_lock.webp" id ("map_lock_"+location_id) xysize (24,24) align (1.,1.)
                        elif here:
                            text "◆" color "#9be4ff" size 16 align (1.,1.)
                    text title size 21 color ("#fff2cc" if available else "#c6bfce") yalign .5 textalign .5 xmaximum (width-66)
            if residents.get(location_id):
                hbox:
                    xcenter x
                    ypos (y-100)
                    spacing 5
                    for person,room in residents[location_id].items():
                        frame:
                            id ("map_resident_"+person)
                            background modal_surface("#201735","#f9d797","#927345")
                            padding (4,4)
                            xysize (62,62)
                            add Transform(resident_portrait(person),xysize=(54,54),fit="contain") align (.5,.5)
            if guild_gate_tutorial and target=="main_gate":
                fixed:
                    pos (x-width//2,y-32)
                    xysize (width,64)
                    use tutorial_marker(12,32)
        textbutton "×":
            style "modal_close_button"
            align (1.,0.)
            offset (-18,12)
            xysize (76,76)
            alt _("Закрыть карту")
            action close_map
        if others and not (blocked or story_mode or guild_gate_tutorial):
            textbutton _("Другие места"):
                style "modal_button"
                text_size 22
                pos (24,20)
                action ToggleScreenVariable("expanded")
            if expanded:
                frame:
                    pos (24,82)
                    background Solid("#241932")
                    padding (12,12)
                    vbox:
                        spacing 6
                        for dest in others:
                            button:
                                style "modal_button"
                                action [Hide("world_map"),SetDict(world_state,"current_location",dest),Jump("academy_location")]
                                hbox:
                                    spacing 10
                                    add campus_icon(dest) xysize (34,34) yalign .5
                                    text location_database[dest]["name"] style "modal_button_text" size 22
        if blocked or story_mode:
            frame:
                xalign .5
                ypos 24
                background Solid("#241932ef")
                padding (22,10)
                text (_("До шести утра автобусов нет. Можно переночевать на дереве у опушки.") if blocked and not forest_bus_running() else _("Сначала закончим сбор серебролиста.") if blocked else _("Переходы недоступны во время сцены.")) size 23 color "#fff2cc"
    if guild_gate_tutorial:
        use tutorial_focus("world_map","map_main_gate","aurelia")
