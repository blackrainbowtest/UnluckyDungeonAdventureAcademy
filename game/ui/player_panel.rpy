screen nyra_player_panel(title, close_label, close_action, panel_size, close_id="player_panel_close"):
    key "game_menu" action close_action
    add "gui/overlay/confirm.png"

    fixed:
        align (0.5, 0.5)
        xysize panel_size
        add Frame(inventory_art + "inventory_panel.png", 85, 85)

        text title:
            xalign 0.5
            ypos 48
            size 56
            color "#FFF1C1"

        textbutton "×":
            id close_id
            pos (panel_size[0] - 122, 36)
            xysize (86, 86)
            text_size 52
            alt close_label
            action close_action

        transclude
