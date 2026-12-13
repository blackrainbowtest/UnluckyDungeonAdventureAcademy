#   ____  ____  _     ___ _____ ____  _   _    _    ____  ____    ____ _____ _   _ ____ ___ ___  
#  / ___||  _ \| |   |_ _|_   _/ ___|| | | |  / \  |  _ \|  _ \  / ___|_   _| | | |  _ \_ _/ _ \ 
#  \___ \| |_) | |    | |  | | \___ \| |_| | / _ \ | |_) | | | | \___ \ | | | | | | | | | | | | |
#   ___) |  __/| |___ | |  | |  ___) |  _  |/ ___ \|  _ <| |_| |  ___) || | | |_| | |_| | | |_| |
#  |____/|_|   |_____|___| |_| |____/|_| |_/_/   \_\_| \_\____/  |____/ |_|  \___/|____/___\___/ 

# /* ******************************************************************************************************** */
# /*                                                                                                          */
# /*   File: C:\renpy\games\UnluckyDungeonAdventureAcademy\game\dialogue.rpy                                  */
# /*                                                        /\_/\                                             */
# /*                                                       ( •.• )                                            */
# /*   By: unluckydungeonadventure.gmail.com                > ^ <                                             */
# /*                                                                                                          */
# /*   Created: 2026/11/29 19:10:06 by UDA                                                                    */
# /*   Updated: 2026/11/29 19:10:06 by UDA                                                                    */
# /*                                                                                                          */
# /* ******************************************************************************************************** */


init python:
    def collect_npc_dialogue_portraits():
        portraits = {}
        for path in renpy.list_files():
            parts = path.split("/")
            if len(parts) == 5 and parts[:2] == ["images", "characters"] and parts[3] == "avatars":
                npc_id = parts[2]
                if parts[4] == npc_id + ".png":
                    portraits[npc_id] = path
        return portraits

    def current_npc_dialogue_portrait():
        npc_id = renpy.get_say_image_tag()
        if npc_id:
            return npc_dialogue_portraits.get(npc_id)

        # Untagged characters can use their store variable as the portrait ID.
        speaker = renpy.last_say().who
        if speaker is not None:
            for npc_id, path in npc_dialogue_portraits.items():
                if getattr(renpy.store, npc_id, None) is speaker:
                    return path


define npc_dialogue_portraits = collect_npc_dialogue_portraits()


screen dialogue_panel(who, what, is_nyra=False, portrait=None, on_dismiss=None, show_controls=False):
    $ speaker_on_right = who is not None and not is_nyra
    $ touch_layout = renpy.variant("touch")
    $ panel_zoom = (0.85 if touch_layout else 0.65) if on_dismiss else (1.16 if touch_layout else 1.0)
    $ skip_clearance = 64 if show_controls and touch_layout and not speaker_on_right else 0
    if is_nyra:
        $ portrait = nyra_avatars.get(player["avatar"])
    elif who is not None and portrait is None:
        $ portrait = SideImage()

    window:
        id "window"
        background None
        padding (0, 0)
        xfill False
        xysize (2121, 460)
        at Transform(zoom=panel_zoom, align=(0.5, 1.0), yoffset=(-16 if on_dismiss else -64))

        fixed:
            add Transform("images/dialogue/dialogue_window.png", xzoom=(-1.0 if speaker_on_right else 1.0))

            if on_dismiss:
                button:
                    xysize (2121, 460)
                    background None
                    action on_dismiss

            if who is not None:
                fixed:
                    id "namebox"
                    xcenter (1676 if speaker_on_right else 445)
                    ycenter 54
                    xysize (520, 94)

                    text who:
                        id "who"
                        align (0.5, 0.5)
                        size (54 if on_dismiss else 42)
                        color "#E9B2FF"
                        textalign 0.5
                        substitute False

            if portrait is not None:
                add Transform(portrait, xysize=(250, 250), fit="contain"):
                    pos (1751 if speaker_on_right else 120, 128)

            viewport:
                id "dialogue_scroll"
                pos (115 if speaker_on_right or who is None else 390, 132)
                xysize ((1615 if who is not None else 1890) - skip_clearance, 254)
                scrollbars "vertical"
                mousewheel True
                vscrollbar_xsize (36 if touch_layout else 24)
                vscrollbar_unscrollable "hide"

                text what:
                    id "what"
                    xpos 0
                    ypos 0
                    xsize ((1555 if who is not None else 1830) - skip_clearance)
                    size (66 if on_dismiss else gui.text_size)
                    color "#FFF1C1"

            if show_controls:
                use dialogue_quick_controls(touch_layout)

    if show_controls:
        use dialogue_skip_button()


screen dialogue_quick_controls(touch):
    $ auto_action = Preference("auto-forward", "toggle")
    $ actions = (
        ("back", _("Назад"), _("Назад"), Rollback()),
        ("auto", _("Авто"), _("Авто"), auto_action),
        ("options", _("Меню"), _("Меню"), ShowMenu()),
    ) if touch else (
        ("back", _("Назад"), _("Назад"), Rollback()),
        ("history", _("История"), _("История"), ShowMenu("history")),
        ("auto", _("Авто"), _("Авто"), auto_action),
        ("save", _("Сохранить"), _("Сохр."), ShowMenu("save")),
        ("quick_save", _("Б.Сохр"), _("Б.Сохр"), QuickSave()),
        ("quick_load", _("Б.Загр"), _("Б.Загр"), QuickLoad()),
        ("options", _("Опции"), _("Опции"), ShowMenu("preferences")),
    )

    hbox:
        xalign 0.5
        ycenter 57
        spacing (14 if touch else 8)
        for icon, title, short_title, button_action in actions:
            use dialogue_quick_button(icon, title, short_title, button_action, 100 if touch else 78)


screen dialogue_skip_button():
    $ touch = renpy.variant("touch")
    $ button_size = 128 if touch else 104
    fixed:
        id "dialogue_skip_position"
        align (1.0, 1.0)
        offset ((-96, -80) if touch else (-56, -52))
        xysize (button_size, button_size)
        use dialogue_quick_button("skip", _("Пропуск"), _("Пропуск"), Skip(), button_size,
            alternate_action=Skip(fast=True, confirm=True))


screen dialogue_quick_button(icon, title, short_title, button_action, button_size, alternate_action=None):
    $ path = "images/ui/dialogue/" + icon + ".png"
    button:
        id ("dialogue_quick_" + icon)
        style "inventory_action_button"
        xysize (button_size, button_size)
        padding (4, 4)
        alt title
        action button_action
        alternate alternate_action
        if renpy.loadable(path):
            add Transform(path, xysize=(button_size - 20, button_size - 20), fit="contain"):
                align (0.5, 0.5)
        else:
            text short_title:
                style "dialogue_quick_label"
                size (22 if button_size >= 100 else 18)


style dialogue_quick_label:
    align (0.5, 0.5)
    text_align 0.5
    color "#FFF1C1"
    hover_color "#FFF8E8"
    insensitive_color "#B6A5BF"
