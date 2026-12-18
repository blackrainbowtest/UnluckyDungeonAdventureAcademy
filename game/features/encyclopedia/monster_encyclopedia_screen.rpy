screen monster_encyclopedia():
    modal True
    zorder 150

    default query = ""
    default applied_query = ""
    default selected_monster = None
    default catalog_scroll = ui.adjustment()

    $ close_encyclopedia = Hide("monster_encyclopedia")
    $ back_to_catalog = SetScreenVariable("selected_monster", None)
    $ search_input = ScreenVariableInputValue("query", default=False)
    $ submit_search = [SetScreenVariable("applied_query", query), Function(catalog_scroll.change, 0), search_input.Disable()]

    add "gui/overlay/confirm.png"
    if renpy.loadable(encyclopedia_art + "monitor.png"):
        add Transform(encyclopedia_art + "monitor.png", xysize=(2560, 1440))

    fixed:
        align (0.5, 0.5)
        xysize (1980, 1120)
        add Solid("#17182B")

        text _("Энциклопедия монстров"):
            pos (42, 28)
            size 57
            bold True
            color "#F6E6B9"

        hbox:
            xalign 1.0
            offset (-42, 24)
            spacing 14

            if selected_monster is not None:
                textbutton _("К списку"):
                    id "encyclopedia_back"
                    style "encyclopedia_control"
                    action back_to_catalog

            textbutton _("Закрыть"):
                id "encyclopedia_close"
                style "encyclopedia_control"
                action close_encyclopedia

        add Solid("#564668") pos (42, 119) xysize (1896, 2)

        if selected_monster is None:
            hbox:
                pos (42, 148)
                spacing 16

                button:
                    id "encyclopedia_search_field"
                    xysize (1560, 96)
                    padding (22, 12)
                    background Solid("#25273D")
                    hover_background Solid("#302C48")
                    action search_input.Enable()
                    alt _("Поиск по имени монстра")

                    hbox:
                        yalign 0.5
                        spacing 30
                        text _("Имя монстра") size 35 color "#C5B9D3" yalign 0.5
                        input:
                            id "encyclopedia_query"
                            value search_input
                            action submit_search
                            length 48
                            pixel_width 1150
                            size 43
                            color "#FFF1D3"
                            yalign 0.5

                button:
                    id "encyclopedia_search"
                    style "encyclopedia_control"
                    xysize (320, 96)
                    alt _("Найти")
                    action submit_search

                    hbox:
                        align (0.5, 0.5)
                        spacing 14
                        if renpy.loadable(encyclopedia_art + "search.png"):
                            add Transform(encyclopedia_art + "search.png", xysize=(45, 45), fit="contain") yalign 0.5
                        elif renpy.loadable("images/ui/dungeon_findings/inspect.png"):
                            add Transform("images/ui/dungeon_findings/inspect.png", xysize=(45, 45), fit="contain") yalign 0.5
                        text _("Найти") style "encyclopedia_control_text" yalign 0.5

            viewport:
                id "encyclopedia_catalog"
                pos (42, 271)
                xysize (1896, 805)
                yadjustment catalog_scroll
                scrollbars "vertical"
                mousewheel True
                draggable True

                vbox:
                    xfill True
                    spacing 14

                    $ matches = encyclopedia_matches(applied_query)
                    if not matches:
                        if encyclopedia_knowledge:
                            text _("По этому имени ничего не найдено.") size 40 color "#D4C8DF"
                        else:
                            text _("Пока нет известных монстров. Сведения появятся после победы или открытия нового факта."):
                                size 40
                                color "#D4C8DF"

                    for monster_id in matches:
                        button:
                            id ("encyclopedia_card_" + monster_id)
                            xfill True
                            padding (18, 16)
                            background Solid("#22243B")
                            hover_background Solid("#36304F")
                            alt encyclopedia_name(monster_id)
                            action SetScreenVariable("selected_monster", monster_id)

                            use encyclopedia_monster_summary(monster_id, 146)
        else:
            viewport:
                id "encyclopedia_record"
                pos (42, 148)
                xysize (1896, 928)
                scrollbars "vertical"
                mousewheel True
                draggable True

                vbox:
                    xfill True
                    spacing 20

                    use encyclopedia_monster_summary(selected_monster, 235)
                    text _("Известные сведения") size 43 color "#F6E6B9" bold True

                    for fact_id in encyclopedia_knowledge[selected_monster]:
                        $ fact_rarity = encyclopedia_monsters[selected_monster]["facts"][fact_id][0]
                        frame:
                            xfill True
                            padding (24, 16)
                            background Solid("#25263D")

                            vbox:
                                spacing 7
                                text renpy.translate_string(encyclopedia_fact_rarities[fact_rarity]) size 30 color "#E6BEEB"
                                text encyclopedia_fact_text(selected_monster, fact_id) size 38 color "#FFF1D3"

    key "game_menu" action (close_encyclopedia if selected_monster is None else back_to_catalog)


screen encyclopedia_monster_summary(monster_id, portrait_size):
    $ entry = encyclopedia_monsters[monster_id]
    $ metadata = renpy.translate_string(_("Редкость: {rarity} · Ранг опасности: {rank}"))
    $ star_count = encyclopedia_stars(monster_id)

    hbox:
        spacing 24

        fixed:
            xysize (portrait_size, portrait_size)
            add Solid("#302B49")
            use encyclopedia_glyph(monster_id + ".png", "?", portrait_size, "#BBA6D9")

        vbox:
            yalign 0.5
            spacing 5

            text encyclopedia_name(monster_id) size 49 color "#FFF1D3" bold True
            text metadata.format(rarity=renpy.translate_string(entry["rarity"]), rank=entry["rank"]) size 36 color "#D4C8DF"

            hbox:
                spacing 7
                for star_index in range(encyclopedia_max_stars):
                    if star_index < star_count:
                        use encyclopedia_glyph("star_filled.png", "★", 40, "#FFD27F")
                    else:
                        use encyclopedia_glyph("star_empty.png", "☆", 40, "#B0A0C6")


screen encyclopedia_glyph(filename, symbol, side, tint):
    fixed:
        xysize (side, side)
        if renpy.loadable(encyclopedia_art + filename):
            add Transform(encyclopedia_art + filename, xysize=(side, side), fit="contain")
        else:
            text symbol align (0.5, 0.5) size (int(side * 0.85)) color tint


style encyclopedia_control is button:
    yminimum 78
    padding (24, 12)
    background Solid("#37304E")
    hover_background Solid("#514167")

style encyclopedia_control_text is button_text:
    align (0.5, 0.5)
    size 38
    color "#FFF1D3"
