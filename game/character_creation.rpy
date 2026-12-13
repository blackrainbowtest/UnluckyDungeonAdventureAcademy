#   ____  ____  _     ___ _____ ____  _   _    _    ____  ____    ____ _____ _   _ ____ ___ ___
#  / ___||  _ \| |   |_ _|_   _/ ___|| | | |  / \  |  _ \|  _ \  / ___|_   _| | | |  _ \_ _/ _ \
#  \___ \| |_) | |    | |  | | \___ \| |_| | / _ \ | |_) | | | | \___ \ | | | | | | | | | | | | |
#   ___) |  __/| |___ | |  | |  ___) |  _  |/ ___ \|  _ <| |_| |  ___) || | | |_| | |_| | | |_| |
#  |____/|_|   |_____|___| |_| |____/|_| |_/_/   \_\_| \_\____/  |____/ |_|  \___/|____/___\___/

# /* ******************************************************************************************************** */
# /*                                                                                                          */
# /*   File: C:\renpy\games\UnluckyDungeonAdventureAcademy\game\character_creation.rpy                        */
# /*                                                        /\_/\                                             */
# /*                                                       ( •.• )                                            */
# /*   By: unluckydungeonadventure.gmail.com                > ^ <                                             */
# /*                                                                                                          */
# /*   Created: 2026/11/27 01:09:19 by UDA                                                                    */
# /*   Updated: 2026/11/27 01:09:19 by UDA                                                                    */
# /*                                                                                                          */
# /* ******************************************************************************************************** */


# game/character_creation.rpy

define nyra_name_max_length = 20

# Названия характеристик.
define nyra_stat_labels = [
    ("atk", _("Атака")),
    ("def", _("Защита")),
    ("matk", _("Магическая атака")),
    ("mdef", _("Магическая защита")),
    ("eva", _("Уклонение")),
    ("spd", _("Скорость")),
    ("vit", _("Выносливость")),
    ("mana", _("Магический запас"))
]


init python:

    def change_nyra_stat(stat, amount, retain_on_load=False):

        if stat not in player["stats"]:
            return

        current = player["stats"][stat]
        points = player["free_points"]

        if amount == 1:
            if points <= 0:
                return

        elif amount == -1:
            if current <= 5:
                return

        else:
            return

        player["stats"][stat] += amount
        player["free_points"] -= amount
        if stat == "mana":
            had_full_mana = player["mp"] >= player.get("max_mp", player_start_max_mp)
            player_sync_mana_capacity()
            if had_full_mana:
                change_player_mp(player["max_mp"])
        if retain_on_load:
            renpy.retain_after_load()

    def valid_nyra_name(name):
        if len(name) > nyra_name_max_length:
            return False

        name = name.strip()
        if not name:
            return True

        for char in name:
            if not (char.isalpha() or char in " -"):
                return False

        return any(char.isalpha() for char in name)



screen nyra_stat_plus(stat_key, stat_label, position, button_size, label_size=38, retain_on_load=False):
    textbutton "+":
        id ("stat_plus_" + stat_key)
        pos position
        xysize button_size
        text_size label_size
        text_align (0.5, 0.5)
        text_color "#FFF1DA"
        alt renpy.translate_string(_("Повысить: {}")).format(renpy.translate_string(stat_label))
        sensitive player["free_points"] > 0
        action Function(change_nyra_stat, stat_key, 1, retain_on_load=retain_on_load)


screen create_nyra():

    modal True

    default open_category = None
    default editing_name = False
    $ touch_input = renpy.variant("touch")
    $ name_width = 400 if touch_input else 540
    $ name_text = player["name"].replace("{", "{{")
    $ name_text_width = Text(name_text, font=gui.name_text_font, size=48, layout="nobreak", substitute=False).size()[0]
    $ name_font_size = min(48, int(48 * (name_width - 20) / max(1, name_text_width)))

    add "gui/character_creation/backgrounds/character_creation_bg.png"

    text _("Создание персонажа"):
        pos (540, 148)
        anchor (0.5, 0.5)
        size 42

    $ selected_avatar = nyra_avatars.get(player["avatar"])
    fixed:
        pos (542, 384)
        anchor (0.5, 0.5)
        xysize (400, 358)

        if selected_avatar and renpy.loadable(selected_avatar):
            add Transform(selected_avatar, xysize=(400, 358), fit="contain"):
                align (0.5, 0.5)
        else:
            text player["avatar"]:
                align (0.5, 0.5)
                size 32

    hbox:
        pos (314, 591)
        spacing 44

        for avatar_id, avatar_path in nyra_avatars.items():
            button:
                xysize (124, 124)
                padding (0, 0)
                background ("#77519CAA" if player["avatar"] == avatar_id else None)
                hover_background "#77519C88"
                action SetDict(player, "avatar", avatar_id)

                if renpy.loadable(avatar_path):
                    add Transform(avatar_path, xysize=(112, 112), fit="contain"):
                        align (0.5, 0.5)
                else:
                    text avatar_id:
                        align (0.5, 0.5)
                        size 22

    text _("Имя героини"):
        pos (540, 731)
        anchor (0.5, 0.5)
        size 26

    if not touch_input or editing_name:
        input:
            id "nyra_name_input"
            pos (270, 748)
            value DictInputValue(player, "name")
            length nyra_name_max_length
            xysize (name_width, 72)
            font gui.name_text_font
            size name_font_size
            layout "nobreak"
            textalign 0.5
            action (SetScreenVariable("editing_name", False) if touch_input else None)
    else:
        textbutton (name_text.replace("[", "[[") or _("Введите имя")):
            id "nyra_name_edit"
            pos (240, 744)
            xysize (600, 74)
            text_size name_font_size
            text_align (0.5, 0.5)
            action SetScreenVariable("editing_name", True)

    if touch_input and editing_name:
        textbutton _("Готово"):
            pos (670, 744)
            xysize (170, 74)
            text_size 30
            text_align (0.5, 0.5)
            action SetScreenVariable("editing_name", False)

        key ["game_menu", "K_AC_BACK"] action SetScreenVariable("editing_name", False)

    textbutton "−":
        pos (332, 830)
        xysize (80, 68)
        text_color "#0000"
        text_hover_color "#0000"
        text_insensitive_color "#0000"
        hover_background "#FFFFFF22"
        sensitive player["age"] > 18
        action SetDict(player, "age", player["age"] - 1)

    text renpy.translate_string("Возраст") + " " + str(player["age"]):
        pos (540, 865)
        anchor (0.5, 0.5)
        size 30

    textbutton "+":
        pos (666, 830)
        xysize (80, 68)
        text_color "#0000"
        text_hover_color "#0000"
        text_insensitive_color "#0000"
        hover_background "#FFFFFF22"
        sensitive player["age"] < 42
        action SetDict(player, "age", player["age"] + 1)

    text _("Характеристики"):
        pos (1630, 148)
        anchor (0.5, 0.5)
        size 44

    text renpy.translate_string("Свободные очки: {}").format(player["free_points"]) + " / 6":
        pos (1598, 228)
        anchor (0.5, 0.5)
        size 34

    grid 2 4:
        pos (960, 295)
        transpose True
        xspacing 132
        yspacing 35

        for stat_key, stat_label in nyra_stat_labels:
            fixed:
                xysize (608, 82)

                text stat_label:
                    xpos 14
                    xsize 304
                    size 32
                    yalign 0.5

                textbutton "−":
                    xpos 318
                    xysize (72, 82)
                    text_size 38
                    text_align (0.5, 0.5)
                    text_color "#FFF1DA"
                    sensitive player["stats"][stat_key] > 5
                    action Function(change_nyra_stat, stat_key, -1)

                text str(player["stats"][stat_key]):
                    xpos 455
                    xanchor 0.5
                    size 36
                    yalign 0.5

                use nyra_stat_plus(stat_key, stat_label, (522, 0), (72, 82))

    hbox:
        pos (270, 992)
        spacing 120

        for category in talent_categories:
            $ category_key = category["key"]
            button:
                id ("create_talent_" + category_key)
                xysize (600, 172)
                padding (0, 0)
                background None
                hover_background None
                action SetScreenVariable("open_category", category)
                vbox:
                    align (0.5, 0.5)
                    spacing 12
                    text category["name"] size 31 color "#D9B3F2" xalign 0.5
                    text get_talent_name(category, player_talent(category_key)) size 40 color "#FFF1DA" xalign 0.5

    textbutton _("Подтвердить персонажа"):
        pos (1280, 1251)
        anchor (0.5, 0.5)
        xysize (660, 88)
        text_size 38
        text_align (0.5, 0.5)
        text_color "#FFF1DA"
        text_insensitive_color "#C3BAD9"
        sensitive (
            player["free_points"] == 0
            and valid_nyra_name(player["name"])
        )
        action [
            SetDict(player, "name", player["name"].strip() or renpy.translate_string("Найра")),
            Return("confirmed")
        ]

    if open_category is not None:
        button:
            xfill True
            yfill True
            background Solid("#0B0714C0")
            action SetScreenVariable("open_category", None)
        frame:
            xalign 0.5
            yalign 0.5
            xsize (1360 if touch_input else 1160)
            padding (40, 34)
            background Solid("#241732")
            vbox:
                spacing 18
                text open_category["name"] size 44 color "#FFD891"
                for talent_id, talent_name in open_category["options"]:
                    $ chosen = player_talent(open_category["key"]) == talent_id
                    button:
                        id ("create_select_" + talent_id)
                        style "inventory_action_button"
                        xfill True
                        yminimum (125 if touch_input else 110)
                        background (Solid("#513969") if chosen else Solid("#352449"))
                        hover_background Solid("#5B4175")
                        selected chosen
                        action SetDict(player["talents"], open_category["key"], talent_id)
                        vbox:
                            spacing 6
                            text talent_name size (40 if touch_input else 36) color ("#FFE2A3" if chosen else "#FFF1DA")
                            text talent_descriptions[talent_id] size (34 if touch_input else 30) color "#E9DCEF"
                textbutton _("Готово") xalign 1.0 action SetScreenVariable("open_category", None)



translate english strings:

    old "Создание персонажа"
    new "Character Creation"

    old "Имя героини"
    new "Character Name"

    old "Введите имя"
    new "Enter Name"

    old "Готово"
    new "Done"

    old "Если оставить поле пустым, будет использовано имя Найра."
    new "Leave the field empty to use the name Nyra."

    old "Возраст"
    new "Age"

    old "Характеристики"
    new "Stats"

    old "Свободные очки: {}"
    new "Points remaining: {}"

    old "Атака"
    new "Attack"

    old "Защита"
    new "Defense"

    old "Магическая атака"
    new "Magic Attack"

    old "Магическая защита"
    new "Magic Defense"

    old "Уклонение"
    new "Evasion"

    old "Скорость"
    new "Speed"

    old "Выносливость"
    new "Stamina"

    old "Магический запас"
    new "Mana"

    old "Выбор талантов"
    new "Talent Selection"

    old "Скрытность"
    new "Stealth"

    old "Тихий шаг"
    new "Silent Step"

    old "Быстрый рывок"
    new "Quick Dash"

    old "Невидимость"
    new "Invisibility"

    old "Физические навыки"
    new "Physical Skills"

    old "Урон"
    new "Damage"

    old "Таланты"
    new "Talents"

    old "Найра ходит первой. Её первая атака гарантированно попадает и становится критической."
    new "Nyra acts first. Her first attack always hits and is a critical hit."

    old "Раз в игровой день Найра автоматически спасается при смертельном ударе и уходит с добычей и 1 HP."
    new "Once per day, Nyra automatically escapes a lethal blow with her loot and 1 HP."

    old "За [training_invisibility_cost] MP позволяет пройти мимо врага и забрать находку без боя."
    new "Spend [training_invisibility_cost] MP to slip past an enemy and claim the find without a fight."

    old "Один раз за бой. На следующие два хода +4 к атаке и +3 к выносливости."
    new "Once per fight. Gain 4 Attack and 3 Endurance for the next two turns."

    old "Один раз за бой. На следующие два хода +5 к уклонению и +3 к скорости."
    new "Once per fight. Gain 5 Evasion and 3 Speed for the next two turns."

    old "Один раз за бой. На следующие два хода +4 к защите и +4 к выносливости."
    new "Once per fight. Gain 4 Defense and 4 Endurance for the next two turns."

    old "При осмотре сразу распознаёт ловушки и мимиков, прежде чем Найра коснётся находки."
    new "Spot traps and mimics while inspecting a find, before Nyra touches it."

    old "Карта заранее показывает количество врагов в других комнатах."
    new "See enemy counts in other rooms on the map."

    old "Карта выделяет путь к боссу, учитывая силу врагов и количество доступной добычи."
    new "The map highlights a route to the boss based on enemy strength and available loot."

    old "Кошачьи способности"
    new "Feline Abilities"

    old "Кошачий взгляд"
    new "Cat Vision"

    old "Острый слух"
    new "Keen Hearing"

    old "Кошачье чутьё"
    new "Feline Instinct"

    old "Подтвердить персонажа"
    new "Confirm Character"

    old "Найра"
    new "Nyra"
