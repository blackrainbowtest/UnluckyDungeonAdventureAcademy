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
    if exploration_ui_active():
        $ eye_path = "images/ui/hud/eye_closed.png" if hud_collapsed else "images/ui/hud/eye_open.png"
        $ eye_size = (128, 128) if renpy.variant("touch") else (96, 96)
        $ guests = () if story_mode or momo_morning_stage else dormitory_guests(world_state["current_location"])

        for index, guest in enumerate(guests):
            $ sprite, title, visit = dormitory_guest_details[guest]
            if not renpy.showing(sprite):
                imagebutton:
                    id (guest + "_in_room")
                    idle (sprite + " neutral")
                    xcenter (850 if len(guests) > 1 and index == 0 else 1530)
                    yalign 1.0
                    focus_mask True
                    alt title
                    action Jump(visit)

        imagebutton:
            idle Transform(eye_path, xysize=eye_size)
            hover Transform(eye_path.removesuffix(".png") + "_hover.png", xysize=eye_size)
            xalign 1.0
            yalign 0.0
            offset (-32, 32)
            alt (_("Показать HUD") if hud_collapsed else _("Скрыть HUD"))
            action ToggleVariable("hud_collapsed")
            sensitive (not momo_morning_stage)

        if not hud_collapsed or momo_morning_stage:
            use hud_calendar(location_title)

            $ avatar_path = nyra_avatars.get(player["avatar"])
            $ max_hp = player.get("max_hp", player_start_max_hp)
            $ max_mp = player.get("max_mp", player_start_max_mp)

            fixed:
                xysize (2059, 573)
                at Transform(pos=(32, 32), zoom=0.4)

                # Use panel-native coordinates and put its decorative frame over the portrait.
                add Transform("images/ui/hud/hud_panel_avatar_bg.png", xysize=(488, 488)):
                    pos (55, 45)

                if avatar_path:
                    add Transform(avatar_path, xysize=(488, 488), fit="contain"):
                        pos (55, 45)

                add "images/ui/hud/hud_panel.png"

                button:
                    id "hud_profile"
                    pos (55, 45)
                    xysize (488, 488)
                    background None
                    hover_background Solid("#E9B2FF18")
                    alt _("Профиль Найры")
                    action Show("nyra_character_sheet", initial_tab="profile")
                    sensitive (not momo_morning_stage)

                hbox:
                    pos (625, 120)
                    yanchor 0.5
                    spacing 32

                    add Transform(
                        Text(player["name"], font=gui.name_text_font, size=56,
                             bold=True, color="#E9B2FF", substitute=False, layout="nobreak"),
                        xysize=(840, 76), fit="scale-down",
                    ) yalign 0.5

                    hbox:
                        yalign 0.5
                        spacing 18

                        for capsule in energy_capsules():
                            add Transform(
                                "images/ui/hud/energy/energy_" + capsule + ".png",
                                xysize=(34, 76),
                            )

                use hud_resource_bar("hp", 250, player.get("hp", max_hp), max_hp)
                use hud_resource_bar("mp", 386, player.get("mp", max_mp), max_mp)
                $ satiety = satiety_value()
                text renpy.translate_string(_("Сытость: {value}%")).format(value=satiety):
                    id "hud_satiety"
                    pos (755, 483)
                    size 60
                    color ("#FFA28F" if satiety < satiety_hungry else "#FFD992")

            $ shortcut_size = (128, 128) if renpy.variant("touch") else (120, 120)
            hbox:
                pos (32, 288)
                spacing 32

                for icon, title, shortcut in (
                    ("hud_map.png", _("Карта"), Show("world_map", story_mode=story_mode)),
                    ("hud_inventory.png", _("Инвентарь"), Show("nyra_character_sheet", initial_tab="inventory")),
                    ("hud_skills.png", _("Навыки"), Show("nyra_character_sheet", initial_tab="skills")),
                    ("hud_quests.png", _("Задания"), Show("academy_quests", journal=True)),
                ):
                    $ tutorial_inventory = icon == "hud_inventory.png" and momo_morning_stage in ("drink", "eat")
                    $ shortcut_action = Jump("momo_morning_inventory") if tutorial_inventory else shortcut
                    $ icon_path = "images/ui/hud/" + icon
                    $ hover_path = icon_path.removesuffix(".png") + "_hover.png"
                    if renpy.loadable(icon_path):
                        imagebutton:
                            id icon.removesuffix(".png")
                            idle Transform(icon_path, xysize=shortcut_size)
                            hover Transform(hover_path if renpy.loadable(hover_path) else icon_path, xysize=shortcut_size)
                            at Transform(alpha=1.0 if tutorial_inventory else 0.9)
                            alt title
                            action shortcut_action
                            sensitive (not momo_morning_stage or tutorial_inventory)
                    else:
                        textbutton title:
                            id icon.removesuffix(".png")
                            style "inventory_action_button"
                            text_size 26
                            xysize shortcut_size
                            at Transform(alpha=0.9)
                            action shortcut_action
                            sensitive (not momo_morning_stage)

            if not story_mode and quest_tracked:
                use quest_tracker()

            if momo_morning_stage in ("drink", "eat"):
                text _("Момо · Открой сумку ↑"):
                    pos (184, 421)
                    size 30
                    color "#FFE29A"
                    outlines [(2, "#21152B")]

        if day_01_completed and not story_mode:
            use academy_activity_buttons(guests if not momo_morning_stage else ())


screen hud_calendar(location_title=None, show_location=True):
    $ touch_layout = renpy.variant("touch")
    $ date_format = renpy.translate_string(_("День {day} · Месяц {month}"))
    $ date = date_format.format(day=game_calendar["day"], month=game_calendar["month"])
    $ weekday = renpy.translate_string(academy_weekdays[calendar_weekday()])
    $ current_title = location_title
    if current_title is None:
        $ current_location = world_state["current_location"]
        if current_location == "dormitory_5" and player.get("room_access"):
            $ current_title = _("Комната Найры")
        else:
            $ current_title = location_database[current_location]["name"]

    frame:
        xalign 0.5
        ypos 32
        xsize 590
        padding (24, 14)
        background Solid("#21152BE8")

        vbox:
            xalign 0.5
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

    if show_location:
        frame:
            xpos (config.screen_width // 2 + 315)
            ypos 32
            xsize 760
            yminimum (142 if touch_layout else 122)
            padding (24, 14)
            background Solid("#21152BE8")

            text renpy.translate_string(current_title):
                id "calendar_location"
                align (0.5, 0.5)
                text_align 0.5
                size (46 if touch_layout else 38)
                color "#FFF1C1"


screen hud_resource_bar(resource, y, current, maximum, mirrored=False):
    $ asset = "images/ui/hud/hud_" + resource
    $ prefix = "enemy_hud_" if mirrored else "hud_"
    $ xzoom = -1.0 if mirrored else 1.0

    add Transform(asset + "_icon.png", xzoom=xzoom) pos ((1311 if mirrored else 625), y - 13)

    fixed:
        pos ((205 if mirrored else 755), y)
        xysize (1099, 97)

        fixed:
            xysize (1099, 97)
            at Transform(xzoom=xzoom)
            add (asset + "_bg.png")

            bar:
                id (prefix + resource + "_bar")
                style "hud_resource_bar"
                value StaticValue(current, max(1, maximum))
                left_bar (asset + "_fill.png")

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
