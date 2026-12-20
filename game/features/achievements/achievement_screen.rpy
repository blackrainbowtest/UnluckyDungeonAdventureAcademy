init python:
    def achievement_rank_label(rank):
        numerals = ("I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X")
        return numerals[rank - 1] if rank <= len(numerals) else str(rank)

screen achievement_journal(panel_width, panel_height):
    $ visible = [(key, spec) for key, spec in achievement_catalog.items() if achievement_visible(key)]
    $ earned = sum(achievement_rank(key) for key, spec in visible)
    $ total = sum(len(spec["thresholds"]) for key, spec in achievement_catalog.items() if spec.get("available", True))
    vbox:
        xpos 87
        ypos 237
        xsize (panel_width - 174)
        spacing 18
        text renpy.translate_string(_("Получено уровней: {earned} / {total}")).format(earned=earned, total=total):
            id "achievement_total"
            size 38 color combat_gold
        vpgrid:
            id "achievement_list"
            cols 2
            spacing 14
            xfill True
            ysize (panel_height - 365)
            scrollbars "vertical"
            mousewheel True
            draggable True
            for key, spec in visible:
                use achievement_card(key, spec, (panel_width - 240) // 2)

screen achievement_card(key, spec, width):
    $ earned = achievement_rank(key)
    $ thresholds = spec["thresholds"]
    $ progress = spec["source"]()
    $ next_target = thresholds[min(earned, len(thresholds) - 1)]
    frame:
        id key
        xysize (width, 270)
        padding (22, 18)
        background Solid("#21182BF0")
        hbox:
            spacing 20
            use achievement_icon(spec, 88)
            vbox:
                spacing 7
                text achievement_categories[spec["category"]] size 24 color combat_muted
                text spec["title"] size 34 color combat_gold
                text spec["description"] size 26 color combat_ink xmaximum (width - 154)
                text renpy.translate_string(_("Прогресс: {value} / {target}")).format(value=progress, target=next_target) size 26 color combat_ink
                bar value min(progress, next_target) range next_target xysize (width - 156, 10)
                hbox:
                    spacing 10
                    for rank, threshold in enumerate(thresholds, 1):
                        $ unlocked = rank <= earned
                        frame:
                            background Solid("#55402D" if unlocked else "#2A2136")
                            padding (9, 5)
                            hbox:
                                spacing 6
                                add Transform("images/ui/encyclopedia/star_filled.webp" if unlocked else "images/ui/encyclopedia/star_empty.webp", xysize=(26, 26), fit="contain") yalign 0.5
                                text "{} · {}".format(achievement_rank_label(rank), threshold) size 23 color (combat_gold if unlocked else combat_muted)

screen achievement_icon(spec, edge):
    $ icon = "images/" + spec["icon"]
    add Transform(icon if renpy.loadable(icon) else "images/ui/encyclopedia/star_filled.webp", xysize=(edge, edge), fit="contain")

transform achievement_toast_motion:
    alpha 0.0
    easeout 0.22 alpha 1.0
    pause 2.65
    easein 0.33 alpha 0.0

screen achievement_toast(key, rank):
    $ spec = achievement_catalog[key]
    frame at achievement_toast_motion:
        id "achievement_toast"
        align (0.97, 0.08)
        xsize 690
        padding (22, 18)
        background Solid("#21182BF5")
        hbox:
            spacing 18
            use achievement_icon(spec, 86)
            vbox:
                spacing 6
                text _("Достижение получено") size 27 color combat_muted
                text renpy.translate_string(_("{title} · Уровень {rank}")).format(title=renpy.translate_string(spec["title"]), rank=achievement_rank_label(rank)) size 34 color combat_gold
                text "{} ({})".format(renpy.translate_string(spec["description"]), spec["thresholds"][rank - 1]) size 25 color combat_ink xmaximum 525
