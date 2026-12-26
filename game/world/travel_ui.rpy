define travel_arrows = {
    "enter": "→",
    "forward": "↑",
    "back": "↓",
    "left": "←",
    "right": "→",
    "exit": "←",
}

screen travel_button(button_id, title, travel_action, width, direction="enter", enabled=True, guided=False):
    $ label = renpy.translate_string(title)
    $ touch = renpy.variant("touch")
    $ badge_size = 52 if touch else 44
    $ icon_path = "images/ui/actions/" + button_id + ".webp" if button_id else None

    if button_id=="starter_cave_fight":
        $ icon_path = "images/ui/combat/attack.webp"
    elif button_id and button_id.startswith("starter_cave_door_"):
        $ icon_path = "images/ui/dungeon_findings/door_locked.svg"
    elif button_id in ("starter_cave_forward","starter_cave_back","starter_cave_right","starter_cave_left"):
        $ icon_path = "images/ui/dungeon_findings/door.svg"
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
                elif enabled:
                    add Transform(game_art(icon_path), xysize=(badge_size, badge_size), fit="contain") align (0.5, 0.5)
                else:
                    add Transform("images/ui/hud/ui_lock.webp", xysize=(badge_size - 14, badge_size - 14)) align (0.5, 0.5)

            text label:
                yalign 0.5
                xmaximum (width - 48 - badge_size - 14)
                size (37 if touch else 32)
                color ("#FFF1C1" if enabled else "#C6B6CC")
                substitute False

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
