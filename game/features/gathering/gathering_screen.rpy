define forest_gathering_art = "images/ui/gathering/"

screen forest_gathering(session):
    modal True
    zorder 150
    default pointer = ForestBasketPointer(session)
    key "game_menu" action NullAction()
    key ["K_LEFT", "repeat_K_LEFT", "K_a", "repeat_K_a"] action Function(session.move, session.basket - 78)
    key ["K_RIGHT", "repeat_K_RIGHT", "K_d", "repeat_K_d"] action Function(session.move, session.basket + 78)

    if session.finished:
        timer 0.15 action Return(session.result())
    else:
        timer forest_gathering_duration action Return(session.result())
        timer forest_gathering_tick repeat True action Function(session.step)

    add Solid("#142118C9")
    fixed:
        align (0.5, 0.5)
        xysize (2200, 1200)
        add Frame(inventory_art + "inventory_panel.webp", 85, 85)
        text _("Сбор на поляне") pos (75, 46) size 56 color "#FFF1C1"
        text _("Перемещай корзину пальцем, мышью, стрелками или A / D."):
            pos (75, 117)
            size 32
            color "#E0C9EB"

        fixed:
            pos (75, 184)
            xysize (1500, 940)
            clipping True
            add Transform(forest_gathering_art + "clearing.webp", xysize=(1500, 940), fit="cover")
            fixed:
                id "forest_gather_basket"
                xcenter int(session.basket)
                ypos (forest_gathering_basket_y - 138)
                xysize (300, 300)
                add Transform(forest_gathering_art + "basket_back.webp", xysize=(300, 300))
            for item_id, x, y in session.falling:
                add Transform(forest_gathering_art + item_id + ".webp", xysize=(100, 100)) pos (x, y) anchor (0.5, 0.5)
            add Transform(forest_gathering_art + "basket_front.webp", xysize=(300, 300)):
                xcenter int(session.basket)
                ypos (forest_gathering_basket_y - 138)
            add pointer

        vbox:
            pos (1615, 184)
            xsize 500
            spacing 15
            text renpy.translate_string(_("{seconds} сек.")).format(seconds=max(0, forest_gathering_duration - int(session.ticks * forest_gathering_tick))) size 49 color "#FFD992"
            if session.target:
                text renpy.translate_string(_("Серебролист")) + " · {}/{}".format(session.count("silverleaf"), session.target) size 38 color "#DEF4C4"
            for index in range(4):
                frame:
                    xfill True
                    ysize 108
                    padding (16, 14)
                    background Solid("#352A3B")
                    if index < len(session.slots):
                        $ key, count = session.slots[index]
                        hbox:
                            yalign 0.5
                            spacing 12
                            add Transform(forest_gathering_art + key + ".webp", xysize=(64, 64))
                            text "{}  ×{}".format(renpy.translate_string(item_database[key]["name"]), count) yalign 0.5 size 34 color "#FFF1C1"
                    else:
                        text "—" yalign 0.5 size 36 color "#AA94AE"
            if not session.target:
                text _("Камни и сухие листья — хлам. Ветки приносят 1 зол. за штуку.") size 30 color "#E0C9EB"
            textbutton (_("Начать попытку заново") if session.target else _("Забрать собранное")):
                id "forest_gather_finish"
                style "inventory_action_button"
                yminimum 90
                text_size 32
                action Return(session.result())
