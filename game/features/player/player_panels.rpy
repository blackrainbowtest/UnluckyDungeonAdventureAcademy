define nyra_sheet_tabs = (
    ("profile", _("Профиль")), ("squad", _("Отряд")), ("equipment", _("Экипировка")),
    ("inventory", _("Инвентарь")), ("skills", _("Развитие")),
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
        add opaque_panel
        if tab != "profile":
            text name xalign 0.5 ypos 45 color "#FFF1C1" size 56 substitute False
        textbutton "×":
            id ("inventory_close" if tab == "inventory" else "player_panel_close")
            style "modal_close_button"
            # Keep the hit area above the tabs, including the touch variant.
            xysize ((96, 96) if renpy.variant("touch") else (88, 88))
            anchor (1.0, 1.0)
            pos (panel_width - 36, 108)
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
                    padding (31, 6)
                    text_size (25 if len(renpy.translate_string(title)) >= 10 else 29 if renpy.variant("touch") else 26)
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
            use nyra_skills_content()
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
                add ("images/ui/combat/"+magic_type("nyra")+".svg") xysize (92,92) align (.9,.9)
            text class_caption("nyra") size 39 xalign .5 color "#f4d598"
            textbutton _("Активные эффекты") style "modal_filter_button" xysize (565,84) action Show("nyra_effects")
            if guild_registered:
                $ badge = guild_rank()
                textbutton (renpy.translate_string(_("Гильдейская карточка"))+"   ·   "+badge):
                    id "profile_guild_card"
                    style "modal_filter_button"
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
            use xp_meter(level_exp,level_cost)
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

screen nyra_skills_content():
    if player_points_tutorial:
        timer .1 action SetVariable("player_points_tutorial",False)
    fixed:
        pos (240,228)
        xysize (1810,1080)
        at Transform(zoom=.87,xanchor=0.)
        use growth_body("nyra", scroll_height=535)
    hbox:
        xalign .5
        ypos 1110
        spacing 30
        for skill,title in craft_mastery_labels:
            text "{} · {} · {} XP".format(title,craft_mastery_level(skill),craft_mastery.get(skill,0)) size 26

screen xp_meter(value,goal):
    fixed:
        xysize (1099,72)
        add "images/ui/hud/hud_hp_bg.webp" xysize (1099,72)
        bar:
            style "hud_resource_bar"
            ysize 72
            value StaticValue(max(0,value),max(1,goal))
            left_bar Transform("images/ui/hud/hud_hp_fill.webp",xysize=(1099,72),matrixcolor=TintMatrix("#ffbd36")*BrightnessMatrix(.4)*SaturationMatrix(0.))
        text "{} / {} XP".format(value,goal) align (.5,.5) size 35 color "#ffecaf" outlines [(3,"#2b1238",0,0)]

define effect_stat_art = {
    "max_hp": "images/ui/hud/hud_hp_icon.webp",
    "max_mp": "images/ui/hud/hud_mp_icon.webp",
    "loot": "images/ui/hud/hud_icon_inventory.webp",
    "friendship": "images/ui/hud/hud_icon_contacts.webp",
    "combat_hp_regen": "images/ui/combat/stats/heal_ally.webp",
}

screen nyra_effect_stat(stat, caption, amount):
    frame:
        background modal_list_panels["row"]
        padding (18,12)
        xsize 592
        side "l r c":
            xfill True
            spacing 14
            add (effect_stat_art.get(stat) or combat_symbol("stats",stat)) xysize (50,50) fit "contain" yalign .5
            text "{:+}".format(amount) size 34 bold True xalign 1.0 textalign 1.0 yalign .5 color ("#98e6bf" if amount>0 else "#ffaaa6")
            text renpy.translate_string(caption) size 30 xmaximum 392 yalign .5 color "#f4edf9"

screen nyra_effects():
    modal True
    zorder 185
    $ statuses = combat_statuses(squad_battle.units["nyra"]) if squad_battle is not None and "nyra" in squad_battle.units else []
    $ fullness = satiety_value()
    $ meals = [(k,t,daily_food_bonuses[k]) for k,t in food_bonus_labels if daily_food_bonuses.get(k)]
    $ panel_height = 1060 if statuses or len(meals) > 4 else 910
    use nyra_player_panel(_("Активные эффекты"), _("Закрыть"), Hide("nyra_effects"), (1480,panel_height)):
        viewport:
            pos (88,158)
            xysize (1304,panel_height-240)
            mousewheel True
            draggable True
            scrollbars "vertical"
            vscrollbar_unscrollable "hide"
            vbox:
                spacing 20
                if statuses:
                    text renpy.translate_string(_("Эффекты · {}")).format(len(statuses)) size 34 color "#ffda99"
                    for symbol,caption,duration,positive in statuses:
                        button:
                            style "modal_filter_button"
                            xsize 1272
                            action Show("combat_status_info",symbol=symbol,caption=caption,duration=duration)
                            hbox:
                                spacing 18
                                add combat_symbol("effects",symbol) xysize (58,58) yalign .5
                                text caption size 31 xsize 896 yalign .5 color ("#98e6bf" if positive else "#ffaaa6") substitute False
                                text renpy.translate_string(_("Ходов · {}")).format(duration or "—") size 29 xsize 230 textalign 1.0 yalign .5 color "#ffda99"
                frame:
                    background modal_list_panels["remove" if nyra_energy["locked"] else "member"]
                    padding (26,14)
                    xsize 1272
                    hbox:
                        spacing 20
                        add ("images/ui/hud/energy/energy_"+("unavailable" if nyra_energy["locked"] else "bonus")+".webp") xysize (64,64) fit "contain"
                        if nyra_energy["locked"]:
                            text _("Переутомление · энергия недоступна до завтра") size 32 yalign .5 color "#ffaaa6"
                        else:
                            text renpy.translate_string(_("Бонусная энергия · {}")).format(nyra_energy["bonus"]) size 32 yalign .5 color "#ffe2a8"
                hbox:
                    spacing 24
                    frame:
                        background modal_list_panels["member"]
                        padding (16,22)
                        xsize 624
                        vbox:
                            spacing 14
                            text renpy.translate_string(_("Сытость · {}%")).format(fullness) size 37 color "#ffda99" xalign .5
                            fixed:
                                xysize (552,16)
                                xalign .5
                                add Solid("#171121")
                                if fullness:
                                    add Solid("#87d9ba" if fullness>=satiety_full else "#ecb663") xsize int(552*fullness/satiety_max)
                                add Solid("#fff0cb") xpos int(552*satiety_full/satiety_max) xsize 4
                            text renpy.translate_string(_("Бонус от {}%  ·  Максимум {}%")).format(satiety_full,satiety_max) size 26 color "#d6c5e1" xalign .5
                            for stat, title in nyra_stat_labels:
                                if satiety_bonus("nyra",stat):
                                    use nyra_effect_stat(stat,title,satiety_bonus("nyra",stat))
                    frame:
                        background modal_list_panels["member"]
                        padding (16,22)
                        xsize 624
                        vbox:
                            spacing 14
                            text _("Еда · до конца дня") size 37 color "#ffda99" xalign .5
                            if not meals:
                                frame:
                                    background modal_list_panels["row"]
                                    xysize (592,176)
                                    text _("Бонусов блюд пока нет") size 30 color "#cdbedb" align (.5,.5)
                            for stat,title,amount in meals:
                                use nyra_effect_stat(stat,title,amount)

translate english strings:
    old "Ходов · {}"
    new "Turns · {}"
    old "Бонус от {}%  ·  Максимум {}%"
    new "Bonus at {}%  ·  Maximum {}%"
