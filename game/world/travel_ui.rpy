define travel_arrows = {"enter":90,"right":90,"exit":270,"left":270,"forward":0,"back":180}

screen travel_button(button_id, title, travel_action, width, direction=None, enabled=True, guided=False, destination=None):
    $ residents = room_occupants(destination)
    $ label = renpy.translate_string(title)
    $ touch = renpy.variant("touch")
    $ badge_size = 52 if touch else 44
    $ icon_path = "images/ui/actions/" + button_id + ".webp" if button_id else None

    button:
        id button_id
        style "travel_button"
        xsize width
        alt label
        sensitive enabled
        if guided:
            background Solid("#376451")
            hover_background Solid("#4F856E")
        action travel_action

        hbox:
            yalign 0.5
            spacing 14
            fixed:
                xysize (badge_size, badge_size)
                yalign 0.5
                add Solid("#274638" if guided else "#211229")
                if enabled and guided and (momo_morning_stage or guild_gate_tutorial or (academy_first_school_day() and quest_tracked and quest_tracked.startswith("academy_story_"))):
                    use tutorial_marker(badge_size // 2, badge_size // 2)
                elif enabled and direction and not (icon_path and renpy.loadable(icon_path)):
                    add Transform("images/ui/dungeon_map/arrow.svg", rotate=travel_arrows.get(direction,90), rotate_pad=False, xysize=(badge_size-6,badge_size-6)) align (.5,.5)
                elif enabled:
                    add Transform(game_art(icon_path), xysize=(badge_size-6, badge_size-6), fit="contain") align (0.5, 0.5)
                elif icon_path and renpy.loadable(icon_path):
                    add Transform(icon_path, xysize=(badge_size-6,badge_size-6), fit="contain", alpha=.65) align (.5,.5)
                    add "images/ui/hud/ui_lock.webp" xysize (26,26) align (1.,1.)
                else:
                    add Transform("images/ui/hud/ui_lock.webp", xysize=(badge_size - 14, badge_size - 14)) align (0.5, 0.5)
                if enabled and guided and not (momo_morning_stage or guild_gate_tutorial):
                    add ForgeCircle(16,"#ff8b24") align (1.,0.)

            text label:
                yalign 0.5
                xmaximum (width - 62 - badge_size - len(residents)*(badge_size+14))
                size (37 if touch else 32)
                color ("#FFF1C1" if enabled else "#C6B6CC")
                substitute False
            for resident in residents:
                add Transform(resident_portrait(resident),xysize=(badge_size,badge_size),fit="contain") yalign .5

style travel_button is button:
    background Frame(inventory_art + "slot_idle.webp", 22, 22)
    hover_background Frame(inventory_art + "slot_hover.webp", 22, 22)
    insensitive_background Transform(Frame(inventory_art + "slot_idle.webp", 22, 22), alpha=0.55)
    xalign 1.0
    padding (24, 12)
    yminimum 82

style travel_button:
    variant "touch"
    yminimum 102

init python:
    def resident_portrait(key):
        portrait = character_portrait(key)
        if portrait and portrait != missing_art:
            return portrait
        sprite = character_sprite_path(key) if key in character_registry else None
        if sprite:
            return sprite
        name = character_short_name(key) if key in character_registry else key
        return Text(name[:1].upper(), size=38, color="#FFD992")

    def room_occupants(destination):
        if not destination:
            return ()
        guests = list(dormitory_guests(destination)) if not momo_morning_stage else []
        fixed = {"academy_forge":"ironclad","academy_alchemy":"morvel","director_office":"director","academy_guild":"liriel"}
        if destination == "academy_classroom" and cael_available():
            guests.append("cael")
        if destination == "academy_classroom" and lirissa_available():
            guests.append("lirissa")
        if destination in fixed:
            guests.append(fixed[destination])
        if academy_aurelia_at_table():
            guests = [key for key in guests if key!="aurelia"]
            if destination=="dining_hall":
                guests.append("aurelia")
        return tuple(dict.fromkeys(guests))
