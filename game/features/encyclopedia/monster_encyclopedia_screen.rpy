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

    use computer_monitor:
        add Solid("#17182B")

        text _("Энциклопедия монстров"):
            pos (42, 28)
            size 57
            bold True
            color "#F6E6B9"

        hbox:
            xalign 1.0
            offset (-42, 10)
            spacing 14

            if selected_monster is not None:
                textbutton _("К списку"):
                    id "encyclopedia_back"
                    style "modal_action_button"
                    xysize (330, 100)
                    action back_to_catalog

            textbutton "×":
                alt _("Закрыть")
                id "encyclopedia_close"
                style "modal_close_button"
                xysize (100, 100)
                action close_encyclopedia

        add Solid("#BF9558") pos (42, 119) xysize (1896, 2)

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
                    alt _("Поиск по монстру, месту или материалу")

                    hbox:
                        yalign 0.5
                        spacing 30
                        text _("Монстр, место, материал") size 35 color "#C5B9D3" yalign 0.5
                        input:
                            id "encyclopedia_query"
                            value search_input
                            action submit_search
                            length 48
                            pixel_width 980
                            size 43
                            color "#FFF1D3"
                            yalign 0.5

                button:
                    id "encyclopedia_search"
                    style "modal_primary_button"
                    xysize (320, 96)
                    alt _("Найти")
                    action submit_search

                    hbox:
                        align (0.5, 0.5)
                        spacing 14
                        add Transform(game_art(encyclopedia_art + "search.webp"), xysize=(45, 45), fit="contain") yalign 0.5
                        text _("Найти") style "modal_primary_button_text" yalign 0.5

            viewport:
                id "encyclopedia_catalog"
                pos (42, 271)
                xysize (1896, 805)
                yadjustment catalog_scroll
                scrollbars "vertical"
                vscrollbar_unscrollable "hide"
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
                            padding (24, 18)
                            background Solid("#22243B")
                            hover_background Solid("#36304F")
                            alt encyclopedia_name(monster_id)
                            action SetScreenVariable("selected_monster", monster_id)

                            use encyclopedia_monster_summary(monster_id)
        else:
            viewport:
                id "encyclopedia_record"
                pos (42, 148)
                xysize (1896, 928)
                scrollbars "vertical"
                vscrollbar_unscrollable "hide"
                mousewheel True
                draggable True

                vbox:
                    xfill True
                    spacing 20

                    frame:
                        xfill True
                        padding (24, 18)
                        background Solid("#22243B")
                        use encyclopedia_monster_summary(selected_monster)
                    use field_guide(selected_monster)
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


screen encyclopedia_monster_summary(monster_id):
    $ portrait_size = 164
    $ entry = encyclopedia_monsters[monster_id]
    $ metadata = renpy.translate_string(_("Редкость: {rarity} · Ранг опасности: {rank}"))
    $ star_count = encyclopedia_stars(monster_id)

    hbox:
        spacing 24

        fixed:
            xysize (portrait_size, portrait_size)
            add modal_surface("#302B49", "#95724F", "#F2CB86")
            use encyclopedia_glyph(monster_id + ".webp", "?", portrait_size - 12, "#BBA6D9")

        vbox:
            yalign 0.5
            spacing 5

            text encyclopedia_name(monster_id) size 48 color "#FFDB90" bold True xmaximum 1490
            text metadata.format(rarity=renpy.translate_string(entry["rarity"]), rank="{b}{color=#FFDA83}" + entry["rank"] + "{/color}{/b}") size 36 color "#E7DDF5"

            hbox:
                spacing 7
                for star_index in range(encyclopedia_max_stars):
                    if star_index < star_count:
                        use encyclopedia_glyph("star_filled.webp", "★", 40, "#FFD27F")
                    else:
                        use encyclopedia_glyph("star_empty.webp", "☆", 40, "#B0A0C6")


screen encyclopedia_glyph(filename, symbol, side, tint):
    fixed:
        xysize (side, side)
        align (0.5, 0.5)
        add Transform(game_art(monster_icon_file(filename)), xysize=(side, side), fit="contain")

style encyclopedia_control is button:
    yminimum 78
    padding (24, 12)
    background Solid("#37304E")
    hover_background Solid("#514167")

style encyclopedia_control_text is button_text:
    align (0.5, 0.5)
    size 38
    color "#FFF1D3"
