#   ____  ____  _     ___ _____ ____  _   _    _    ____  ____    ____ _____ _   _ ____ ___ ___
#  / ___||  _ \| |   |_ _|_   _/ ___|| | | |  / \  |  _ \|  _ \  / ___|_   _| | | |  _ \_ _/ _ \
#  \___ \| |_) | |    | |  | | \___ \| |_| | / _ \ | |_) | | | | \___ \ | | | | | | | | | | | | |
#   ___) |  __/| |___ | |  | |  ___) |  _  |/ ___ \|  _ <| |_| |  ___) || | | |_| | |_| | | |_| |
#  |____/|_|   |_____|___| |_| |____/|_| |_/_/   \_\_| \_\____/  |____/ |_|  \___/|____/___\___/

# /* ******************************************************************************************************** */
# /*                                                                                                          */
# /*   File: C:\renpy\games\UnluckyDungeonAdventureAcademy\game\hud.rpy                                       */
# /*                                                        /\_/\                                             */
# /*                                                       ( •.• )                                            */
# /*   By: unluckydungeonadventure.gmail.com                > ^ <                                             */
# /*                                                                                                          */
# /*   Created: 2026/11/29 15:19:11 by UDA                                                                    */
# /*   Updated: 2026/11/29 15:19:11 by UDA                                                                    */
# /*                                                                                                          */
# /* ******************************************************************************************************** */

default hud_collapsed = False

init python:
    def dialogue_ui_active():
        return (any(renpy.get_screen(name) is not None for name in ("say", "choice", "nvl"))
                or renpy.get_mode() in ("say", "menu", "nvl", "nvl_menu"))

    def exploration_ui_active():
        return (not main_menu and not _menu
                and not kitchen_open and not any(renpy.get_screen(name) for name in ("academy_quests", "academy_timetable_panel", "nyra_inventory", "nyra_character_sheet", "world_map"))
                and squad_battle is None and not dialogue_ui_active())


screen hud(story_mode=False, location_title=None):
    if not story_mode:
        on "show" action Function(campus_audio, world_state["current_location"], _update_screens=False)
        on "replace" action Function(campus_audio, world_state["current_location"], _update_screens=False)
        on "hide" action Function(campus_audio, _update_screens=False)
        on "replaced" action Function(campus_audio, _update_screens=False)
    if exploration_ui_active():
        $ eye_path = "images/ui/hud/eye_closed.webp" if hud_collapsed else "images/ui/hud/eye_open.webp"
        $ eye_size = (128, 128) if renpy.variant("touch") else (96, 96)
        $ guests = () if story_mode or momo_morning_stage else dormitory_guests(world_state["current_location"])

        if not story_mode and not momo_morning_stage:
            for npc in ("director","ironclad","morvel"):
                if renpy.showing(npc+" neutral"):
                    use poke_sprite(npc,npc,character_sprite(npc))
            if renpy.showing("aurelia_seated"):
                use poke_sprite("aurelia","aurelia_seated",Transform(game_art(character_sprite_path("aurelia","cafeteria_seated")),xysize=(config.screen_width,config.screen_height)))

        for index, guest in enumerate(guests):
            $ sprite, title, visit = dormitory_guest_details[guest]
            if not renpy.showing(sprite) and poke_visible(guest):
                for serial index serial in (poke_counts.get(guest,0),):
                    imagebutton:
                        id (guest + "_in_room")
                        idle character_sprite(guest)
                        at (sprite_shake if serial else sprite_idle)
                        xcenter (850 if len(guests) > 1 and index == 0 else 1530)
                        yalign 1.0
                        focus_mask True
                        alt character_short_name(guest)
                        action Function(poke_character,guest)

        imagebutton:
            idle Transform(eye_path, xysize=eye_size)
            hover Transform(eye_path.removesuffix(".webp") + "_hover.webp", xysize=eye_size)
            xalign 1.0
            yalign 0.0
            offset (-32, 32)
            alt (_("Показать HUD") if hud_collapsed else _("Скрыть HUD"))
            action ToggleVariable("hud_collapsed")
            sensitive (not momo_morning_stage)

        if not hud_collapsed or momo_morning_stage or guild_gate_tutorial:
            use hud_calendar(location_title)
            use hud_level_progress()

            $ avatar_path = character_portrait("nyra")
            $ max_hp = player.get("max_hp", player_start_max_hp)
            $ max_mp = player.get("max_mp", player_start_max_mp)

            fixed:
                xysize (2059, 573)
                at Transform(pos=(32, 32), zoom=0.4)

                # Use panel-native coordinates and put its decorative frame over the portrait.
                add Transform("images/ui/hud/hud_panel_avatar_bg.webp", xysize=(488, 488)):
                    pos (55, 45)

                if avatar_path:
                    add Transform(avatar_path, xysize=(488, 488), fit="contain"):
                        pos (55, 45)

                add "images/ui/hud/hud_panel.webp"

                button:
                    id "hud_profile"
                    pos (55, 45)
                    xysize (488, 488)
                    background None
                    hover_background Solid("#E9B2FF18")
                    alt _("Профиль Найры")
                    action Show("nyra_character_sheet", initial_tab="profile")
                    sensitive (not momo_morning_stage)

                $ satiety = satiety_value()
                hbox:
                    pos (625, 120)
                    yanchor 0.5
                    spacing 32

                    add Transform(
                        Text(player["name"], font=gui.name_text_font, size=56,
                             bold=True, color="#E9B2FF", substitute=False, layout="nobreak"),
                        xysize=(420, 76), fit="scale-down",
                    ) yalign 0.5
                    $ capsules = energy_capsules()

                    hbox:
                        yalign 0.5
                        spacing max(3,(398-34*len(capsules))//max(1,len(capsules)-1))

                        for capsule in capsules:
                            add Transform(
                                "images/ui/hud/energy/energy_" + capsule + ".webp",
                                xysize=(34, 76),
                            )

                    text renpy.translate_string(_("Сытость: {value}%")).format(value=satiety):
                        id "hud_satiety"
                        yalign 0.5
                        at Transform(xysize=(340, 76), fit="scale-down")
                        layout "nobreak"
                        size 51
                        color ("#FFA28F" if satiety < satiety_hungry else "#FFD992")

                use hud_resource_bar("hp", 250, player.get("hp", max_hp), max_hp)
                use hud_resource_bar("mp", 386, player.get("mp", max_mp), max_mp)
            $ shortcut_size = (128, 128) if renpy.variant("touch") else (120, 120)
            hbox:
                pos (32, 288)
                spacing 32

                for button_id, icon, title, shortcut in (
                    ("hud_map", "world_map", _("Карта"), Show("world_map", story_mode=story_mode)),
                    ("hud_inventory", "inventory", _("Инвентарь"), Show("nyra_character_sheet", initial_tab="inventory")),
                    ("hud_skills", "skills", _("Характеристики"), Show("nyra_character_sheet", initial_tab="skills")),
                    ("hud_contacts", "contacts", _("Контакты"), Show("nyra_character_sheet", initial_tab="contacts")),
                    ("hud_quests", "quests", _("Задания"), Show("nyra_character_sheet", initial_tab="quests")),
                    ("hud_settings", "settings", _("Игровое меню"), ShowMenu()),
                ):
                    $ tutorial_inventory = button_id == "hud_inventory" and momo_morning_stage in ("drink", "eat", "first_drink")
                    $ shortcut_action = Return(True) if tutorial_inventory and momo_morning_stage == "first_drink" else Jump("momo_morning_inventory") if tutorial_inventory else shortcut
                    $ guided = tutorial_inventory or (button_id == "hud_map" and guild_gate_tutorial) or (button_id == "hud_skills" and player_points_tutorial and not momo_morning_stage)
                    $ icon_size = (shortcut_size[0] * 3 // 4, shortcut_size[1] * 3 // 4)
                    $ icon_path = "images/ui/hud/hud_icon_" + icon + ".webp"
                    $ hover_icon_path = "images/ui/hud/hud_icon_quests_hover.webp" if icon == "quests" else icon_path
                    fixed:
                        xysize shortcut_size
                        imagebutton:
                            id button_id
                            style "button"
                            xysize shortcut_size
                            padding (0, 0)
                            background Transform("images/ui/hud/hud_button_idle.webp", xysize=shortcut_size)
                            hover_background Transform("images/ui/hud/hud_button_selected.webp", xysize=shortcut_size)
                            idle Transform(icon_path, xysize=icon_size, fit="contain", align=(0.5, 0.5))
                            hover Transform(hover_icon_path, xysize=icon_size, fit="contain", align=(0.5, 0.5))
                            alt title
                            action shortcut_action
                            sensitive (not momo_morning_stage or tutorial_inventory)
                        if guided or (button_id=="hud_skills" and growth_pending("nyra")):
                            use tutorial_marker(shortcut_size[0] // 2, color=("#D8B7F9" if button_id == "hud_skills" else "#FFDC56"))

            if quest_tracked and (not story_mode or momo_morning_stage):
                use quest_tracker()

            if momo_morning_stage in ("drink", "eat", "first_drink"):
                text _("Момо · Открой сумку ↑"):
                    pos (184, 421)
                    size 30
                    color "#FFE29A"
                    outlines [(2, "#21152B")]

        if day_01_completed and not story_mode:
            use academy_activity_buttons(tuple(g for g in guests if poke_visible(g)))

        use tutorial_focus("hud", momo_morning_hud_target(), "aurelia" if guild_gate_tutorial else "momo")


screen hud_level_progress():
    $ earned, goal = player_level_progress()
    $ filled = min(config.screen_width, max(0, config.screen_width * earned // max(1, goal)))
    fixed:
        xysize (config.screen_width, 8)
        pos (0, 0)
        add Solid("#24132F") xysize (config.screen_width, 8)
        if filled:
            add Solid("#FFB638") xysize (filled, 7)
            add Solid("#FFE69B") xysize (filled, 2)


screen hud_calendar(location_title=None, show_location=True):
    $ touch_layout = renpy.variant("touch")
    $ date_format = renpy.translate_string(_("День {day} · Месяц {month}"))
    $ date = date_format.format(day=game_calendar["day"], month=game_calendar["month"])
    $ weekday = renpy.translate_string(academy_weekdays[calendar_weekday()])
    $ current_title = location_title
    if show_location and current_title is None:
        $ current_location = world_state["current_location"]
        if current_location == "dormitory_5" and player.get("room_access"):
            $ current_title = _("Комната Найры")
        else:
            $ current_title = location_database[current_location]["name"]

    $ with_title = show_location and bool(current_title)
    frame:
        xpos (940 if with_title else 985)
        ypos 32
        padding (24, 14)
        background modal_surface("#21152BF5", "#986843", "#FFD382")
        hbox:
            spacing 24
            vbox:
                xsize 542
                yalign .5
                spacing 4

                add Transform(
                    Text("{} · {}".format(weekday, date), size=(42 if touch_layout else 36),
                         color="#FFF1C1", substitute=False, layout="nobreak"),
                    xysize=(542, 52 if touch_layout else 44), fit="scale-down",
                ):
                    id "calendar_date"
                    xalign 0.5

                hbox:
                    xalign 0.5
                    spacing 18

                    text "{:02d}:00".format(game_calendar["hour"]):
                        id "calendar_time"
                        yalign 0.5
                        size (48 if touch_layout else 40)
                        bold True
                        color "#FFF1C1"

                    text renpy.translate_string(calendar_period_names[game_calendar["time_of_day"]]):
                        id "calendar_period"
                        yalign 0.5
                        size (42 if touch_layout else 34)
                        color "#E9B2FF"

            if with_title:
                add Solid("#BD905C") xysize (3, 94) yalign .5
                add Transform(
                    Text(renpy.translate_string(current_title), size=(40 if touch_layout else 36),
                         color="#FFDF99", bold=True, text_align=.5, xmaximum=740, substitute=False),
                    xysize=(740, 106), fit="scale-down",
                ):
                    id "calendar_location"
                    align (.5, .5)


screen hud_resource_bar(resource, y, current, maximum, mirrored=False):
    $ asset = "images/ui/hud/hud_" + resource
    $ prefix = "enemy_hud_" if mirrored else "hud_"
    $ xzoom = -1.0 if mirrored else 1.0

    add Transform(asset + "_icon.webp", xzoom=xzoom) pos ((1311 if mirrored else 625), y - 13)

    fixed:
        pos ((205 if mirrored else 755), y)
        xysize (1099, 97)

        fixed:
            xysize (1099, 97)
            at Transform(xzoom=xzoom)
            add (asset + "_bg.webp")

            bar:
                id (prefix + resource + "_bar")
                style "hud_resource_bar"
                value StaticValue(current, max(1, maximum))
                left_bar (asset + "_fill.webp")

        text "{} / {}".format(current, maximum):
            id (prefix + resource + "_value")
            align (0.5, 0.5)
            size 72
            bold True
            color "#FFF8E8"
            outlines [(5, "#160D22", 0, 0)]


style hud_resource_bar is bar:
    xysize (1099, 97)
    right_bar Null(1099, 97)
    bar_resizing False
    fore_gutter 0
    aft_gutter 0
    thumb None
    thumb_shadow None
