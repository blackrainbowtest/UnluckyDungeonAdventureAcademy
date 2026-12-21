define computer_monitor_art = "images/ui/computer/monitor.webp"

screen computer_monitor():
    add "gui/overlay/confirm.png"
    add Transform(computer_monitor_art, xysize=(2560, 1440))

    fixed:
        align (0.5, 0.5)
        xysize (1980, 1120)
        transclude


screen nyra_computer_desktop():
    modal True
    zorder 149

    default game_open = False
    $ leave_page = SetScreenVariable("game_open", False) if game_open else Hide("nyra_computer_desktop")

    use computer_monitor:
        add Solid("#1C2143")

        text (_("Игра") if game_open else _("Компьютер Найры")):
            pos (42, 28)
            size 57
            bold True
            color "#F6E6B9"

        textbutton (_("На рабочий стол") if game_open else _("Закрыть компьютер")):
            id "computer_back"
            align (1.0, 0.0)
            offset (-42, 24)
            style "encyclopedia_control"
            action leave_page

        if game_open:
            text _("Игра в разработке"):
                id "computer_game_notice"
                align (0.5, 0.5)
                size 52
                color "#FFF1C1"
        else:
            hbox:
                pos (42, 158)
                spacing 32
                button:
                    id "computer_game"
                    xysize (254, 254)
                    style "inventory_tab_button"
                    action SetScreenVariable("game_open", True)
                    vbox:
                        align (0.5, 0.5)
                        spacing 12
                        add Solid("#716785", xysize=(92, 92)) xalign 0.5
                        text _("Игра") xalign 0.5 size 34 color "#FFF1C1"
                        text _("В разработке") xalign 0.5 size 25 color "#C4BBD2"
                button:
                    id "computer_encyclopedia"
                    xysize (310, 254)
                    style "inventory_tab_button"
                    action Show("monster_encyclopedia")
                    vbox:
                        align (0.5, 0.5)
                        spacing 14
                        text "W" xalign 0.5 size 90 bold True color "#FFD992"
                        text _("Энциклопедия") xalign 0.5 size 31 color "#FFF1C1"

    key "game_menu" action leave_page
