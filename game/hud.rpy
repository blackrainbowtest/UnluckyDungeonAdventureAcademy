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


screen hud(story_mode=False, location_title=None):
    if not main_menu and not _menu:
        # The dialogue window can already be visible during its opening transition.
        $ dialogue_visible = any(renpy.get_screen(name) is not None for name in ("say", "choice", "nvl"))
        $ dialogue_active = dialogue_visible or renpy.get_mode() in ("say", "menu", "nvl", "nvl_menu")
        $ eye_path = "images/ui/hud/eye_closed.png" if hud_collapsed else "images/ui/hud/eye_open.png"
        $ eye_size = (128, 128) if renpy.variant("touch") else (96, 96)

        imagebutton:
            idle Transform(eye_path, xysize=eye_size)
            hover Transform(eye_path.removesuffix(".png") + "_hover.png", xysize=eye_size)
            xalign 1.0
            yalign 0.0
            offset (-32, 32)
            alt (_("Показать HUD") if hud_collapsed else _("Скрыть HUD"))
            action ToggleVariable("hud_collapsed")
            sensitive not dialogue_active

        if not hud_collapsed:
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
                    action Show("nyra_profile")
                    sensitive not dialogue_active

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

            $ shortcut_size = (128, 128) if renpy.variant("touch") else (120, 120)
            hbox:
                pos (32, 288)
                spacing 32

                for icon, title, shortcut in (
                    ("hud_map.png", _("Карта"), Show("world_map", story_mode=story_mode)),
                    ("hud_inventory.png", _("Инвентарь"), Show("nyra_inventory")),
                    ("hud_skills.png", _("Навыки"), Show("nyra_skills")),
                    ("hud_courtyard.png", _("Главный двор"), None),
                ):
                    $ icon_path = "images/ui/hud/" + icon
                    $ icon_image = Transform(icon_path, xysize=shortcut_size)
                    imagebutton:
                        idle icon_image
                        hover Transform(icon_path.removesuffix(".png") + "_hover.png", xysize=shortcut_size)
                        insensitive icon_image
                        alt title
                        action shortcut
                        sensitive (shortcut is not None and not dialogue_active)

        if day_01_completed and not story_mode and not dialogue_active:
            use academy_activity_buttons()


screen academy_activity_buttons():
    $ location = world_state["current_location"]
    $ period = game_calendar["time_of_day"]
    $ in_room = location == "dormitory_5" and player.get("room_access")
    $ touch_corridor = location == "dormitory_5_corridor" and renpy.variant("touch")

    vbox:
        xalign 1.0
        xoffset (-184 if touch_corridor else -32)
        ycenter 0.5
        spacing (28 if touch_corridor else 14)

        if location == "academy_hall":
            $ classes_label = "academy_daily_lesson" if "training_grounds" in world_state["unlocked_locations"] else "academy_first_classes"
            textbutton _("Занятия"):
                id "academy_classes"
                style "academy_activity_button"
                action Jump(classes_label)
            textbutton _("Торговец"):
                id "academy_trade"
                style "academy_activity_button"
                action Jump("academy_trader")
            textbutton _("Заказ академии"):
                id "academy_order"
                style "academy_activity_button"
                action Jump("academy_slime_order")
        elif location == "training_grounds":
            if training_permit:
                textbutton _("Учебное подземелье"):
                    id "training_entry"
                    style "academy_activity_button"
                    action Jump("training_dungeon_entry")
            else:
                textbutton _("Инструктаж"):
                    id "training_briefing"
                    style "academy_activity_button"
                    action Jump("academy_practice_briefing")
            if training_waiting_slime:
                textbutton _("Забрать добычу"):
                    id "training_claim"
                    style "academy_activity_button"
                    action Jump("training_claim_loot")
        elif location == "dormitory_5_corridor":
            textbutton _("Комната Найры"):
                id "corridor_nyra_room"
                style "dormitory_action_button"
                action [SetDict(world_state, "current_location", "dormitory_5"), Jump("academy_location")]
                sensitive bool(player.get("room_access"))
            for room_id, room in dormitory_5_shared_rooms.items():
                textbutton renpy.translate_string(room["name"]):
                    id ("corridor_" + room_id)
                    style "dormitory_action_button"
                    action [SetDict(world_state, "current_location", room_id), Jump("academy_location")]
            textbutton _("Выйти на площадь академии"):
                id "corridor_courtyard"
                style "dormitory_action_button"
                action [SetDict(world_state, "current_location", "academy_courtyard"), Jump("academy_location")]
        elif location in dormitory_5_shared_rooms:
            if location == "dormitory_5_kitchen" and day_02_breakfast_cooked:
                textbutton _("Кухонный столик"):
                    id "kitchen_counter"
                    style "dormitory_action_button"
                    action Jump("dormitory_5_cook")
            textbutton _("Выйти в коридор"):
                id "shared_room_to_corridor"
                style "dormitory_action_button"
                action [SetDict(world_state, "current_location", "dormitory_5_corridor"), Jump("academy_location")]
        elif in_room:
            if period == "morning" and "training_grounds" not in world_state["unlocked_locations"]:
                textbutton _("В главный корпус"):
                    id "room_to_class"
                    style "academy_activity_button"
                    action [SetDict(world_state, "current_location", "academy_hall"), Jump("academy_location")]
        if period == "morning" and "training_grounds" in world_state["unlocked_locations"]:
            textbutton _("Начать день"):
                id "academy_new_day"
                style "academy_activity_button"
                action Jump("academy_after_breakfast")

    if in_room:
        use nyra_room_actions()


screen nyra_room_actions():
    $ touch_layout = renpy.variant("touch")
    if touch_layout:
        $ positions = ((700, 1000), (1860, 1000), (700, 1212), (1860, 1212))
    else:
        # Stagger the labels for the two objects that sit close together.
        $ positions = ((245, 1130), (590, 1234), (1190, 1130), (2180, 1130))

    for index, (button_id, title, room_action) in enumerate((
        ("room_door", _("Выйти в коридор"), [SetDict(world_state, "current_location", "dormitory_5_corridor"), Jump("academy_location")]),
        ("room_bookshelf", _("Книжная полка"), None),
        ("room_bed", _("Кровать"), Jump("academy_room_rest")),
        ("room_computer", _("Компьютер"), Show("monster_encyclopedia")),
    )):
        textbutton title:
            id button_id
            style "dormitory_action_button"
            xcenter positions[index][0]
            ypos positions[index][1]
            xsize (1072 if touch_layout else None)
            action room_action
            sensitive (room_action is not None)


style dormitory_action_button is academy_activity_button:
    insensitive_background Solid("#21152BE8")

style dormitory_action_button:
    variant "touch"
    yminimum 180

style dormitory_action_button_text is academy_activity_button_text:
    insensitive_color "#B6A5BF"
    align (0.5, 0.5)

style dormitory_action_button_text:
    variant "touch"
    size 58


style academy_activity_button is button:
    xalign 1.0
    yminimum 76
    padding (24, 12)
    background Solid("#21152BE8")
    hover_background Solid("#67365B")

style academy_activity_button_text is button_text:
    size 42
    color "#FFF1C1"


screen hud_calendar(location_title=None):
    $ touch_layout = renpy.variant("touch")
    $ date_format = renpy.translate_string(_("День {day} · Месяц {month}"))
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

            text date_format.format(day=game_calendar["day"], month=game_calendar["month"]):
                id "calendar_date"
                xalign 0.5
                size (46 if touch_layout else 38)
                color "#FFF1C1"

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


screen hud_resource_bar(resource, y, current, maximum):
    $ asset = "images/ui/hud/hud_" + resource

    add (asset + "_icon.png") pos (625, y - 13)

    fixed:
        pos (755, y)
        xysize (1099, 97)
        add (asset + "_bg.png")

        bar:
            id ("hud_" + resource + "_bar")
            style "hud_resource_bar"
            value StaticValue(current, maximum)
            left_bar (asset + "_fill.png")

        text "{} / {}".format(current, maximum):
            id ("hud_" + resource + "_value")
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
