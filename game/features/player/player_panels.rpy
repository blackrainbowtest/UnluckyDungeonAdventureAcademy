define nyra_sheet_tabs = (
    ("profile", _("Профиль")), ("squad", _("Отряд")), ("equipment", _("Экипировка")),
    ("inventory", _("Инвентарь")), ("skills", _("Характеристики")),
    ("contacts", _("Контакты")), ("quests", _("Задания")),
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
    key "game_menu" action (SetDict(sheet, "inventory_selected", None) if sheet["inventory_selected"] is not None else close)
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
                $ pending = (tab_id=="skills" and growth_pending("nyra")) or (tab_id=="squad" and squad_growth_pending())
                textbutton renpy.translate_string(title):
                    text_color ("#FFDA70" if pending else "#FFF1DA")
                    text_outlines ([(3,"#905415")] if pending else [])
                    id ("nyra_sheet_tab_" + tab_id)
                    style "inventory_tab_button"
                    xysize (242, 100 if renpy.variant("touch") else 72)
                    padding (4, 6)
                    text_size (30 if renpy.variant("touch") else 26)
                    text_xalign 0.5
                    selected (tab == tab_id)
                    sensitive (not (tutorial_food or battle) or tab_id == "inventory") and (tab_id != "quests" or squad_battle is None)
                    action SetDict(sheet, "tab", tab_id)

        if squad_growth_pending():
            use tutorial_marker(panel_width//2-640,120)
        if growth_pending("nyra") and not player_points_tutorial:
            use tutorial_marker(panel_width//2+128,120,color="#D8B7F9")
        if player_points_tutorial and tab != "skills":
            fixed:
                xysize (216, 48)
                xalign 0.5
                ypos 126
                xoffset 128
                use tutorial_marker(108)

        if tab == "inventory":
            use nyra_inventory_contents(sheet, owner, tutorial_food, panel_width, panel_height, battle=battle)
        elif tab == "squad":
            use nyra_squad_contents(panel_width, panel_height)
        elif tab == "equipment":
            use nyra_equipment_contents(sheet, panel_width, panel_height)
        elif tab == "skills":
            use nyra_skills_content(skill_draft)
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
    hbox:
        pos (120,252)
        spacing 76
        vbox:
            xsize 565
            spacing 22
            fixed:
                xysize (565,520)
                add "images/ui/hud/hud_panel_avatar_bg.webp" xysize (520,520) xalign .5
                add Transform(game_art(portrait),xysize=(500,500),fit="contain") align (.5,.5)
            text renpy.translate_string(growth_roles[player["role"]][0]) size 39 xalign .5 color "#f4d598"
            if guild_registered:
                $ badge = guild_rank()
                textbutton (renpy.translate_string(_("Гильдейская карточка"))+"   ·   "+badge):
                    id "profile_guild_card"
                    style "modal_action_button"
                    xysize (565,105)
                    text_color guild_card_colors.get(badge,"#ffe5b2")
                    text_size 34
                    action Show("nyra_guild_card")
        vbox:
            xsize 1200
            spacing 12
            fixed:
                xysize (1200,88)
                text character_name("nyra") id "profile_name" size 64 bold True color "#fff1c1" substitute False
                text renpy.translate_string(_("Уровень {}")).format(level) id "profile_level" size 44 color "#e9b2ff" align (1.,.5)
            fixed:
                xysize (1200,54)
                text renpy.translate_string(_("Опыт: {} XP")).format(player.get("exp",0)) id "profile_xp" size 35 color "#ffe6b0"
                text progress_format.format(progress=level_exp,cost=level_cost,level=level+1) id "profile_level_progress" size 35 color "#efceff" xalign 1.
            bar:
                value StaticValue(level_exp,max(1,level_cost))
                xysize (1200,22)
                left_bar Solid("#f6c379")
                right_bar Solid("#50345c")
                thumb None
            null height 10
            for stat_id, title, value in stats:
                frame:
                    xysize (1200,72)
                    padding (24,5)
                    background Solid("#392449" if stat_id in ("days","bosses","ore","met") else "#2e1b39")
                    fixed:
                        add Solid("#b488cc") xysize (5,42) yalign .5
                        text title pos (28,0.5) yanchor .5 size 37 color "#f3e5ff"
                        text str(value) id ("profile_stat_"+stat_id) align (1.,.5) size 42 bold True color "#ffe1a2"

screen nyra_skills_content(draft):
    $ pending_points = sum(draft.values())
    $ remaining = player["free_points"] - pending_points
    textbutton renpy.translate_string(_("Навыки · {}")).format(character_skill_points["nyra"]):
        id "nyra_open_skills"
        style "modal_action_button"
        pos (1360,926)
        text_size 32
        sensitive (not pending_points)
        action Show("member_growth", owner="nyra", open_skills=True)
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
            text "{} · {} · {} XP".format(renpy.translate_string(title), craft_mastery_level(skill), craft_mastery.get(skill, 0)):
                id ("craft_mastery_" + skill)
                size 29
                color "#E9B2FF"
