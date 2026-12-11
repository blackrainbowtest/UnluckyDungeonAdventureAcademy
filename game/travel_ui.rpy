define travel_arrows = {
    "enter": "→",
    "forward": "↑",
    "back": "↓",
    "left": "←",
    "right": "→",
    "exit": "←",
}

screen travel_button(button_id, title, travel_action, width, direction="enter", enabled=True):
    $ label = renpy.translate_string(title)
    $ touch = renpy.variant("touch")
    $ badge_size = 52 if touch else 44

    button:
        id button_id
        style "travel_button"
        xsize width
        yminimum (102 if touch else 82)
        alt label
        sensitive enabled
        action travel_action

        hbox:
            yalign 0.5
            spacing 14
            fixed:
                xysize (badge_size, badge_size)
                yalign 0.5
                add Solid("#211229")
                if enabled:
                    text travel_arrows[direction]:
                        align (0.5, 0.5)
                        size (39 if touch else 34)
                        color "#FFD891"
                else:
                    add Transform("images/ui/hud/ui_lock.png", xysize=(badge_size - 14, badge_size - 14)) align (0.5, 0.5)

            text label:
                yalign 0.5
                xmaximum (width - 48 - badge_size - 14)
                size (37 if touch else 32)
                color ("#FFF1C1" if enabled else "#C6B6CC")
                substitute False

style travel_button is inventory_action_button:
    xalign 1.0
    padding (24, 12)
