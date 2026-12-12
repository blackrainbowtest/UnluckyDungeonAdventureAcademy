screen nyra_player_panel(title, close_label, close_action, panel_size):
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
            id "player_panel_close"
            pos (panel_size[0] - 122, 36)
            xysize (86, 86)
            text_size 52
            alt close_label
            action close_action

        transclude


screen nyra_profile():
    modal True
    zorder 150

    $ portrait = nyra_avatars.get(player["avatar"])
    $ hero_name = player["name"] or renpy.translate_string(_("Найра"))
    $ level = player.get("level", 1)
    $ level_exp, level_cost = player_level_progress()
    $ progress_format = renpy.translate_string(_("{progress} / {cost} XP до уровня {level}"))

    use nyra_player_panel(_("Профиль"), _("Закрыть профиль"), Hide("nyra_profile"), inventory_panel_size):
        vbox:
            xalign 0.5
            ypos 190
            spacing 34

            fixed:
                xalign 0.5
                xysize (360, 360)
                add Transform("images/ui/hud/hud_panel_avatar_bg.png", xysize=(360, 360))
                if portrait and renpy.loadable(portrait):
                    add Transform(portrait, xysize=(360, 360), fit="contain") align (0.5, 0.5)

            text hero_name:
                id "profile_name"
                xalign 0.5
                xmaximum 630
                text_align 0.5
                substitute False
                size 54
                bold True
                color "#FFF1C1"

            text renpy.translate_string(_("Уровень {}")).format(level):
                id "profile_level"
                xalign 0.5
                size 46
                color "#E9B2FF"

            text renpy.translate_string(_("Опыт: {} XP")).format(player.get("exp", 0)):
                id "profile_xp"
                xalign 0.5
                size 46
                color "#FFF1C1"

            text progress_format.format(progress=level_exp, cost=level_cost, level=level + 1):
                id "profile_level_progress"
                xalign 0.5
                xmaximum 630
                text_align 0.5
                size 37
                color "#E9B2FF"


screen nyra_skills():
    modal True
    zorder 150

    use nyra_player_panel(_("Навыки"), _("Закрыть навыки"), Hide("nyra_skills"), (1440, 1110)):
        text renpy.translate_string(_("Свободные очки: {}")).format(player["free_points"]):
            id "skills_free_points"
            xalign 0.5
            ypos 143
            size 44
            color "#E9B2FF"

        textbutton _("Таланты"):
            id "open_nyra_talents"
            xpos 1070
            ypos 137
            xysize (252, 72)
            style "inventory_action_button"
            action Show("nyra_talents")

        grid 2 4:
            xalign 0.5
            ypos 236
            spacing 18

            for stat_key, stat_label in nyra_stat_labels:
                fixed:
                    xysize (620, 178)
                    add Solid("#422547")

                    text renpy.translate_string(stat_label):
                        xpos 24
                        xsize 360
                        yalign 0.5
                        size 39
                        color "#FFF1DA"

                    text str(player_stat_value(stat_key)):
                        id ("skill_value_" + stat_key)
                        xpos 414
                        xanchor 0.5
                        yalign 0.5
                        size 49
                        color "#FFF1C1"

                    use nyra_stat_plus(stat_key, stat_label, (461, 7), (152, 164), label_size=58, retain_on_load=True)

        if momo_bond_earned:
            text _("Дружба с Момо · +[momo_bond_attack] к атаке"):
                xalign 0.5
                ypos 1024
                size 32
                color "#E9B2FF"


screen nyra_talents():
    modal True
    zorder 151

    use nyra_player_panel(_("Таланты"), _("Закрыть навыки"), Hide("nyra_talents"), (1440, 1110)):
        viewport:
            xalign 0.5
            ypos 145
            xysize (1260, 880)
            mousewheel True
            draggable True
            scrollbars "vertical"
            vbox:
                spacing 12
                for category in talent_categories:
                    text category["name"] size 39 color "#DDBBFA"
                    for talent_id, title in category["options"]:
                        $ chosen = player_talent(category["key"]) == talent_id
                        frame:
                            xfill True
                            padding (18, 14)
                            background Solid("#412653" if chosen else "#302137")
                            hbox:
                                spacing 16
                                if not chosen:
                                    add Transform("images/ui/hud/ui_lock.png", xysize=(34, 34), fit="contain")
                                vbox:
                                    text title size 35 color ("#FFE2A3" if chosen else "#DECFE4")
                                    text talent_descriptions[talent_id] size 29 color "#E9DCEF"
