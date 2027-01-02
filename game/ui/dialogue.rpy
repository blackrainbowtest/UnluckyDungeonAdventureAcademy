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


# Literal speakers have no Character tag. Keep their original translation IDs.
define dialogue_guest_portraits = {
    name: "images/characters/{0}/avatars/{0}.webp".format(key)
    for key, names in (
        ("wounded_adventurer", ("Авантюрист", "Adventurer")),
        ("lost_student", ("Студентка", "Student")),
        ("silk_trader", ("Торговка", "Merchant")),
        ("queue_mother", ("Женщина из очереди", "Woman in line")),
        ("cage_contact", ("Человек у клетки", "Man by the cage")),
        ("hooded_voice", ("Голос под капюшоном", "Hooded voice", "A voice under the hood")),
        ("blacktail_scout", ("Разведчик", "scout", "Scout")),
        ("bus_mother", ("Женщина", "Woman")),
        ("bus_boy", ("Мальчик", "Boy")),
    ) for name in names
}

init python:
    def current_npc_dialogue_portrait():
        npc_id = renpy.get_say_image_tag()
        if npc_id:
            return npc_dialogue_portraits.get(npc_id)

        # Untagged characters can use their store variable as the portrait ID.
        speaker = renpy.last_say().who
        if speaker is not None:
            for npc_id, path in npc_dialogue_portraits.items():
                if character_registry[npc_id]["character"] is speaker:
                    return path

    def momo_dialogue_portrait():
        attributes = renpy.get_attributes("day01_momo_sprite")
        if attributes:
            emotion = attributes[0]
            path = character_sprite_path("momo", emotion)
            if path and renpy.loadable(path):
                return Transform(path, crop=(150, 0, 760, 760), xzoom=-1.0)
        return npc_dialogue_portraits.get("momo")


define 20 npc_dialogue_portraits = {
    key: data["portrait"] for key, data in character_registry.items() if data["portrait"]
}


screen dialogue_panel(who, what, is_nyra=False, portrait=None, on_dismiss=None, show_controls=False):
    $ speaker_on_right = who is not None and not is_nyra
    $ touch_layout = renpy.variant("touch")
    $ panel_zoom = (0.85 if touch_layout else 0.65) if on_dismiss else (1.16 if touch_layout else 1.0)
    if is_nyra:
        $ portrait = character_portrait("nyra")
    elif who is not None and portrait is None:
        $ portrait = dialogue_guest_portraits.get(who) or current_npc_dialogue_portrait() or missing_art

    window:
        id "window"
        background None
        padding (0, 0)
        xfill False
        xysize (2121, 460)
        at Transform(zoom=panel_zoom, align=(0.5, 1.0), yoffset=(-16 if on_dismiss else -64))

        fixed:
            add Transform("images/dialogue/dialogue_window.webp", xzoom=(-1.0 if speaker_on_right else 1.0))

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
                xysize (1615 if who is not None else 1890, 254)
                scrollbars "vertical"
                mousewheel True
                draggable True
                vscrollbar_xsize (36 if touch_layout else 24)
                vscrollbar_unscrollable "hide"

                text what:
                    id "what"
                    xpos 0
                    ypos 0
                    xsize (1555 if who is not None else 1830)
                    size (66 if on_dismiss else gui.text_size)
                    color "#FFF1C1"

            if show_controls:
                use dialogue_quick_controls(touch_layout)


screen dialogue_quick_controls(touch):
    $ actions = (
        ("back", _("Назад"), _("Назад"), Rollback()),
        ("save", _("Сохранить"), _("Сохр."), ShowMenu("save")),
        ("quick_save", _("Быстро сохранить"), _("Б.Сохр"), QuickSave(message=_("Сохранено"))),
    )

    $ side = 100 if touch else 78
    hbox:
        id "dialogue_control_row"
        xalign 0.5
        ycenter 57
        spacing (14 if touch else 8)
        for icon, title, short_title, button_action in actions:
            use dialogue_quick_button(icon, title, short_title, button_action, side)
        if _skipping and not battle_screen_visible():
            null width (30 if touch else 20)
            use dialogue_skip_control(side)


screen dialogue_skip_button():
    if _skipping and not battle_screen_visible():
        $ touch = renpy.variant("touch")
        fixed:
            id "dialogue_skip_position"
            align (1.0, 1.0)
            offset ((-96, -80) if touch else (-56, -52))
            xysize ((128, 128) if touch else (104, 104))
            use dialogue_skip_control(128 if touch else 104)


screen dialogue_skip_control(side):
    use dialogue_quick_button("skip", _("Пропуск"), _("Пропуск"), Skip(), side,
        alternate_action=Skip(fast=True, confirm=True))


screen dialogue_quick_button(icon, title, short_title, button_action, button_size, alternate_action=None):
    $ path = "images/ui/dialogue/" + icon + ".webp"
    button:
        id ("dialogue_quick_" + icon)
        style "academy_square"
        xysize (button_size, button_size)
        padding (0, 0)
        alt title
        action button_action
        alternate alternate_action
        if icon == "skip":
            # Centre the visible arrows, excluding the asymmetric glow margins.
            add Transform(Crop((245, 30, 992, 992), game_art(path)), xysize=(button_size - 16, button_size - 16)) align (.5, .5)
        else:
            add Transform(game_art(path), xysize=(button_size - 20, button_size - 20), fit="contain") align (.5, .5)


style dialogue_quick_label:
    align (0.5, 0.5)
    text_align 0.5
    color "#FFF1C1"
    hover_color "#FFF8E8"
    insensitive_color "#B6A5BF"
