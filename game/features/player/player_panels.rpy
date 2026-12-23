define nyra_sheet_tabs = (
    ("profile", _("Профиль")), ("squad", _("Отряд")), ("equipment", _("Экипировка")),
    ("inventory", _("Инвентарь")), ("skills", _("Навыки")),
    ("talents", _("Таланты")), ("contacts", _("Контакты")), ("quests", _("Задания")),
    ("achievements", _("Достижения")),
)

screen nyra_character_sheet(initial_tab="profile", battle=None):
    modal True
    zorder 150
    use nyra_character_sheet_content(initial_tab, "nyra_character_sheet", battle=battle)

screen nyra_profile():
    modal True
    zorder 150
    use nyra_character_sheet_content("profile", "nyra_profile")

screen nyra_skills():
    modal True
    zorder 150
    use nyra_character_sheet_content("skills", "nyra_skills")

screen nyra_talents():
    modal True
    zorder 150
    use nyra_character_sheet_content("talents", "nyra_talents")

screen nyra_character_sheet_content(initial_tab, owner, tutorial_food=None, battle=None):
    default skill_draft = {}
    default sheet = {"tab": initial_tab, "inventory_category": "resources",
                     "inventory_selected": None, "equipment_slot": None, "equipment_selected": None}
    $ tab = sheet["tab"]
    $ selected_stack = inventory["slots"]["resources"][sheet["inventory_selected"]] if tutorial_food and sheet["inventory_selected"] is not None else None
    $ tutorial_target = "inventory_consume" if selected_stack and selected_stack[0] == tutorial_food else "inventory_select_tutorial"
    $ close = Function(tutorial_focus_miss, owner, tutorial_target) if tutorial_food else Hide(owner)
    $ panel_width, panel_height = (2180, 1260) if renpy.variant("touch") else (2100, 1200)
    $ side_margin = (config.screen_width - panel_width) // 2
    $ top_margin = (config.screen_height - panel_height) // 2
    $ name = character_name("nyra")
    key "game_menu" action close
    add "gui/overlay/confirm.png"

    for area in ((0, 0, config.screen_width, top_margin),
                 (0, top_margin + panel_height, config.screen_width, top_margin),
                 (0, top_margin, side_margin, panel_height),
                 (side_margin + panel_width, top_margin, side_margin, panel_height)):
        button:
            pos area[:2]
            xysize area[2:]
            background None
            keyboard_focus False
            action close

    fixed:
        align (0.5, 0.5)
        xysize (panel_width, panel_height)
        add Frame(inventory_art + "inventory_panel.webp", 85, 85)
        if tab != "profile":
            text name xalign 0.5 ypos 45 color "#FFF1C1" size 56 substitute False
        textbutton "×":
            id ("inventory_close" if tab == "inventory" else "player_panel_close")
            style "modal_close_button"
            pos (panel_width - (166 if renpy.variant("touch") else 124), 28)
            alt _("Закрыть")
            action close

        hbox:
            xalign 0.5
            ypos 118
            spacing 14
            for tab_id, title in nyra_sheet_tabs:
                textbutton title:
                    id ("nyra_sheet_tab_" + tab_id)
                    style "inventory_tab_button"
                    xysize (216, 100 if renpy.variant("touch") else 72)
                    padding (4, 6)
                    text_size (30 if renpy.variant("touch") else 26)
                    text_xalign 0.5
                    selected (tab == tab_id)
                    sensitive (not (tutorial_food or battle) or tab_id == "inventory") and (tab_id != "quests" or squad_battle is None)
                    action SetDict(sheet, "tab", tab_id)

        if player_points_tutorial and tab != "skills":
            fixed:
                xysize (216, 48)
                xalign 0.5
                ypos 126
                use tutorial_marker(108)

        if tab == "inventory":
            use nyra_inventory_contents(sheet, owner, tutorial_food, panel_width, panel_height, battle=battle)
        elif tab == "squad":
            use nyra_squad_contents(panel_width, panel_height)
        elif tab == "equipment":
            use nyra_equipment_contents(sheet, panel_width, panel_height)
        elif tab == "skills":
            use nyra_skills_content(skill_draft)
        elif tab == "talents":
            use nyra_talents_content(panel_height)
        elif tab == "achievements":
            use achievement_journal(panel_width, panel_height)
        elif tab == "quests":
            use academy_quest_contents((panel_width, panel_height - 84), journal=True, top=84)
        elif tab == "contacts":
            use nyra_contacts_content(panel_width, panel_height)
        else:
            use nyra_profile_content()

    if tutorial_food:
        use tutorial_focus(owner, tutorial_target)

screen nyra_profile_content():
    $ portrait = character_portrait("nyra")
    $ level = player.get("level", 1)
    $ level_exp, level_cost = player_level_progress()
    $ progress_format = renpy.translate_string(_("{progress} / {cost} XP до уровня {level}"))
    $ met = sum(nyra_character_has_met(npc_id) for npc_id in nyra_discoverable_characters)
    $ stats = (
        ("days", _("Прожито дней"), calendar_elapsed_days()),
        ("enemies", _("Побеждено врагов"), total_monster_victories()),
        ("bosses", _("Побеждено боссов"), nyra_boss_victories()),
        ("chests", _("Открыто сундуков"), nyra_adventure_stats.get("chests_opened", 0)),
        ("ore", _("Добыто руды"), nyra_adventure_stats.get("ore_mined", 0)),
        ("gold", _("Потрачено золота"), nyra_adventure_stats.get("gold_spent", 0)),
        ("met", _("Встречено персонажей"), "{}/{}".format(met, len(nyra_discoverable_characters))),
    )
    if guild_registered:
        textbutton _("Гильдейская карточка"):
            id "profile_guild_card"
            xalign 0.05
            ypos 870
            style "inventory_action_button"
            text_size 33
            action Show("nyra_guild_card")
    hbox:
        xalign 0.5
        ypos 255
        spacing 64
        fixed:
            xysize (540, 540)
            add Transform("images/ui/hud/hud_panel_avatar_bg.webp", xysize=(540, 540))
            if portrait and renpy.loadable(portrait):
                add Transform(portrait, xysize=(540, 540), fit="contain") align (0.5, 0.5)
        vbox:
            xsize 1080
            spacing 14
            text character_name("nyra"):
                id "profile_name"
                size 58
                bold True
                color "#FFF1C1"
                substitute False
            text renpy.translate_string(_("Уровень {}")).format(level):
                id "profile_level"
                size 42
                color "#E9B2FF"
            hbox:
                spacing 36
                text renpy.translate_string(_("Опыт: {} XP")).format(player.get("exp", 0)):
                    id "profile_xp"
                    size 36
                    color "#FFF1C1"
                text progress_format.format(progress=level_exp, cost=level_cost, level=level + 1):
                    id "profile_level_progress"
                    size 36
                    color "#E9B2FF"
            for stat_id, title, value in stats:
                frame:
                    xfill True
                    ysize 62
                    padding (20, 8)
                    background Solid("#422547")
                    fixed:
                        text title align (0.0, 0.5) size 37 color "#E9DCEF"
                        text str(value) id ("profile_stat_" + stat_id) align (1.0, 0.5) size 37 color "#FFF1C1"

screen nyra_talents_content(panel_height):
    viewport:
        id "nyra_talents_list"
        xalign 0.5
        ypos 244
        xysize (1420, panel_height - 300)
        mousewheel True
        draggable True
        scrollbars "vertical"
        vbox:
            spacing 12
            for category in talent_categories:
                text category["name"] size 39 color "#DDBBFA"
                if category["key"] == "passive":
                    textbutton _("Выбрать пассивную способность"):
                        id "nyra_passive_settings"
                        style "inventory_action_button"
                        text_size 31
                        action Show("squad_passive_picker", npc_id="nyra")
                for talent_id, title in category["options"]:
                    $ chosen = player_talent(category["key"]) == talent_id
                    frame:
                        xfill True
                        padding (18, 14)
                        background Solid("#412653" if chosen else "#302137")
                        hbox:
                            spacing 16
                            if not chosen:
                                add Transform("images/ui/hud/ui_lock.webp", xysize=(34, 34), fit="contain")
                            vbox:
                                text title size 35 color ("#FFE2A3" if chosen else "#DECFE4")
                                text talent_descriptions[talent_id] size 29 color "#E9DCEF"

screen nyra_skills_content(draft):
    $ pending_points = sum(draft.values())
    $ remaining = player["free_points"] - pending_points
    if player_points_tutorial:
        timer 0.1 action SetVariable("player_points_tutorial", False)
    if player["free_points"]:
        text _("Распредели очки кнопками + и −, затем нажми «Сохранить».") xalign 0.5 ypos 222 size 26 color "#FFD992"
    text renpy.translate_string(_("Свободные очки: {}")).format(remaining):
        id "skills_free_points"
        xalign 0.5
        ypos 255
        size 44
        color "#E9B2FF"
    grid 2 5:
        xalign 0.5
        ypos 322
        spacing 14
        for stat_key, stat_label in nyra_stat_labels:
            $ invested = draft.get(stat_key, 0)
            fixed:
                xysize (680, 106)
                add Transform(nyra_creation_art + "stats/stat_row_bg.webp", xysize=(680, 106))
                text renpy.translate_string(stat_label):
                    xpos 24
                    xsize 350
                    yalign 0.5
                    size 36
                    color "#FFF1DA"
                use nyra_creation_stat_button(stat_key, stat_label, False, 390,
                    SetDict(draft, stat_key, invested - 1), invested > 0)
                add Transform(nyra_creation_art + "stats/stat_value.webp", xysize=(108, 58)) xcenter 526 yalign 0.5
                text str(player_stat_value(stat_key, invested)):
                    id ("skill_value_" + stat_key)
                    xpos 526
                    xanchor 0.5
                    yalign 0.5
                    size 42
                    color ("#AEE8A8" if invested else "#FFF1C1")
                use nyra_creation_stat_button(stat_key, stat_label, True, 592,
                    SetDict(draft, stat_key, invested + 1), remaining > 0)
        null
    textbutton _("Сохранить"):
        id "skills_save_allocation"
        style "inventory_action_button"
        xalign 0.5
        ypos 926
        xysize (320, 88)
        text_size 38
        sensitive (0 < pending_points <= player["free_points"])
        action Function(player_save_stat_allocation, draft)
    if momo_bond_earned:
        text _("Дружба с Момо · +[momo_bond_attack] к атаке"):
            xalign 0.5
            ypos 1042
            size 32
            color "#E9B2FF"
    hbox:
        xalign 0.5
        ypos 1102
        spacing 36
        for skill, title in craft_mastery_labels:
            text "{} · {} · {}/5 XP".format(renpy.translate_string(title), craft_mastery_level(skill), craft_mastery.get(skill, 0) % 5):
                id ("craft_mastery_" + skill)
                size 29
                color "#E9B2FF"
