screen world_map():
    modal True
    zorder 150

    key "game_menu" action Hide("world_map")

    add "gui/overlay/confirm.png"

    fixed:
        align (0.5, 0.5)
        xysize (1200, 540)

        add "gui/confirm/confirm_panel.png"

        text _("Карта мира"):
            xalign 0.5
            ypos 155
            size 54
            color "#FFF1C1"

        text _("Карта находится в разработке"):
            align (0.5, 0.5)
            size 42
            color "#FFF1C1"

        textbutton "X":
            style "page_button"
            text_style "page_button_text"
            align (1.0, 0.0)
            offset (-32, 32)
            action Hide("world_map")
