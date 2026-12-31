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
define nyra_creation_art = "gui/character_creation/"

# Названия характеристик.
define nyra_stat_labels = [
    ("atk", _("Атака")),
    ("def", _("Защита")),
    ("matk", _("Магическая атака")),
    ("mdef", _("Магическая защита")),
    ("eva", _("Уклонение")),
    ("spd", _("Скорость")),
    ("vit", _("Выносливость")),
    ("mana", _("Магический запас")),
    ("control", _("Контроль")),
]

define nyra_creation_tutorial_pages = (
    ((301, 577, 490, 151), (948, 366), _("Портрет"),
     _("Три иконки под аватаром — варианты портрета Найры. Нажми на понравившийся. Выбор меняет портрет героини в интерфейсе.")),
    ((218, 715, 644, 187), (948, 421), _("Имя и возраст"),
     _("Имя может состоять из букв, пробелов и дефисов. Максимум [nyra_name_max_length] символов. Например, Анна-Мария. Если оставить поле пустым, героиню будут звать Найра. Возраст меняется стрелками под именем.")),
    ((918, 188, 1430, 554), (730, 830), _("Характеристики"),
     _("На старте у тебя 6 очков. «+» вкладывает очко, «−» возвращает его. За каждый новый уровень получишь ещё 2 свободных очка и 1 очко навыков.")),
    ((236, 928, 2110, 246), (730, 380), _("Таланты"),
     _("Нажми на карточку «Скрытность», «Физические навыки» или «Пассивные способности». В каждой категории действует один выбранный талант.")),
)

define nyra_creation_stat_help = {
    "atk": _("Усиливает удары. Каждые 5 очков дают +1 HP за ход."),
    "def": _("Снижает урон, повышает шанс контратаки и привлекает врагов. Каждые 5 очков дают +1 HP за ход."),
    "matk": _("Усиливает заклинания и лечение. Можно вложить больше маны без перегрева. Каждые 5 очков дают +1 MP за ход."),
    "mdef": _("Снижает урон от вражеских заклинаний."),
    "eva": _("Повышает шанс уклониться от удара."),
    "spd": _("Чем выше скорость, тем раньше Найра снова ходит. Быстрый удар сокращает ожидание, тяжёлый — увеличивает."),
    "vit": _("Снижает урон и расширяет сумку. Каждое очко даёт +1 HP за ход."),
    "mana": _("Каждое очко даёт Найре +4 к максимуму MP и +1 MP за ход. Большой запас позволяет чаще применять заклинания."),
    "control": _("Если у Найры на 5 контроля больше, шанс оглушить врага растёт с 60% до 70%. Контроль также помогает сопротивляться таким эффектам и тратить MP без перегрева."),
}


init python:

    def change_nyra_stat(stat, amount, retain_on_load=False):

        if stat not in dict(nyra_stat_labels):
            return

        current = player_base_stat(stat)
        points = player["free_points"]

        if amount == 1:
            if points <= 0:
                return

        elif amount == -1:
            if current <= role_stats(player["role"],player["level"])[stat]:
                return

        else:
            return

        player["stats"][stat] = current + amount
        player["free_points"] -= amount
        if amount > 0:
            squad_unspent_levels["nyra"] = 0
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


screen nyra_creation_stat_button(stat_key, stat_label, increase, x, button_action=None, enabled=None):
    $ icon = "plus" if increase else "minus"
    $ action_label = _("Повысить: {}") if increase else _("Понизить: {}")
    $ button_art = nyra_creation_art + "stats/stat_button_bg.webp"
    if enabled is None:
        $ enabled = player["free_points"] > 0 if increase else player_base_stat(stat_key) > role_stats(player["role"])[stat_key]
    button:
        id ("stat_" + icon + "_" + stat_key)
        xpos x
        yalign 0.5
        xysize (72, 74)
        padding (0, 0)
        background Transform(button_art, xysize=(66, 66), align=(0.5, 0.5))
        hover_background Transform(button_art, xysize=(66, 66), align=(0.5, 0.5), matrixcolor=BrightnessMatrix(0.14))
        insensitive_background Transform(button_art, xysize=(66, 66), align=(0.5, 0.5), alpha=0.55)
        alt renpy.translate_string(action_label).format(renpy.translate_string(stat_label))
        sensitive enabled
        action (button_action if button_action is not None else Function(change_nyra_stat, stat_key, 1 if increase else -1))
        add Transform(nyra_creation_art + "stats/icon_" + icon + ".webp", xysize=(43, 43), fit="contain",
                      alpha=1.0 if enabled else 0.6) align (0.5, 0.5)


screen create_nyra():

    modal True

    default open_category = None
    default editing_name = False
    $ touch_input = renpy.variant("touch")
    $ name_width = 400 if touch_input else 540
    $ name_text = player["name"].replace("{", "{{")
    $ name_text_width = Text(name_text, font=gui.name_text_font, size=48, layout="nobreak", substitute=False).size()[0]
    $ name_font_size = min(48, int(48 * (name_width - 20) / max(1, name_text_width)))

    add nyra_creation_art + "backgrounds/character_creation_bg.webp"
    add Transform(nyra_creation_art + "panels/panel_main.webp", xysize=(2280, 1190)) xalign 0.5 ypos 39
    add Transform(nyra_creation_art + "panels/panel_header.webp", xysize=(642, 114)) xcenter 540 ypos 77
    add Transform(nyra_creation_art + "panels/panel_header.webp", xysize=(934, 128)) xcenter 1630 ypos 70

    text _("Создание персонажа"):
        pos (540, 154)
        anchor (0.5, 0.5)
        size 42
        color "#FFF1CB"

    textbutton _("Обучение"):
        id "create_nyra_tutorial_open"
        pos (270, 1216)
        xysize (300, 72)
        style "inventory_action_button"
        background Transform(nyra_creation_art + "panels/panel_subheader.webp", xysize=(300, 72))
        hover_background Transform(nyra_creation_art + "panels/panel_subheader.webp", xysize=(300, 72), matrixcolor=BrightnessMatrix(0.14))
        text_size 32
        text_align (0.5, 0.5)
        action Show("create_nyra_tutorial")

    $ selected_avatar = character_portrait("nyra")
    add Transform(nyra_creation_art + "portraits/portrait_frame.webp", xysize=(526, 390), fit="contain") xcenter 542 ycenter 389
    fixed:
        pos (542, 384)
        anchor (0.5, 0.5)
        xysize (400, 310)

        add Transform(game_art(selected_avatar), xysize=(400, 310), fit="contain") align (0.5, 0.5)

    hbox:
        pos (314, 591)
        spacing 44

        for avatar_id, avatar_path in character_avatars("nyra").items():
            $ avatar_picked = player["avatar"] == avatar_id
            $ slot_art = nyra_creation_art + ("portraits/slot_selected.webp" if avatar_picked else "portraits/slot_empty.webp")
            button:
                id ("create_avatar_" + avatar_id)
                xysize (124, 124)
                padding (0, 0)
                background Transform(slot_art, xysize=(124, 124), fit="contain")
                hover_background Transform(slot_art, xysize=(124, 124), fit="contain", matrixcolor=BrightnessMatrix(0.14))
                selected avatar_picked
                action SetDict(player, "avatar", avatar_id)

                add Transform(game_art(avatar_path), xysize=(88, 88), fit="contain") align (0.5, 0.65)

    text _("Имя героини"):
        pos (540, 731)
        anchor (0.5, 0.5)
        size 26

    add Transform(nyra_creation_art + "controls/input_name_bg.webp", xysize=(620, 83)) xcenter 540 ypos 741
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
            background None
            hover_background None
            action SetScreenVariable("editing_name", True)

    if touch_input and editing_name:
        textbutton _("Готово"):
            pos (670, 744)
            xysize (170, 74)
            text_size 30
            text_align (0.5, 0.5)
            background Solid("#2B185A")
            hover_background Solid("#503198")
            action SetScreenVariable("editing_name", False)

        key ["game_menu", "K_AC_BACK"] action SetScreenVariable("editing_name", False)

    add Transform(nyra_creation_art + "controls/selector_bg.webp", xysize=(440, 74)) xcenter 540 ycenter 865
    for delta, x in ((-1, 332), (1, 666)):
        $ arrow = nyra_creation_art + "controls/button_arrow_left.webp"
        $ direction = 1.0 if delta < 0 else -1.0
        $ age_enabled = 18 <= player["age"] + delta <= 42
        button:
            id ("create_age_down" if delta < 0 else "create_age_up")
            pos (x, 830)
            xysize (80, 68)
            padding (0, 0)
            background Transform(arrow, xysize=(80, 68), fit="contain", xzoom=direction, alpha=1.0 if age_enabled else 0.45)
            hover_background Transform(arrow, xysize=(80, 68), fit="contain", xzoom=direction, matrixcolor=BrightnessMatrix(0.14))
            alt (_("Уменьшить возраст") if delta < 0 else _("Увеличить возраст"))
            sensitive age_enabled
            action SetDict(player, "age", player["age"] + delta)

    text renpy.translate_string("Возраст") + " " + str(player["age"]):
        pos (540, 865)
        anchor (0.5, 0.5)
        size 30

    text _("Характеристики"):
        pos (1630, 154)
        anchor (0.5, 0.5)
        size 44
        color "#FFF1CB"

    add Transform(nyra_creation_art + "panels/panel_subheader.webp", xysize=(602, 70)) xcenter 1630 ycenter 228
    text renpy.translate_string("Свободные очки: {}").format(player["free_points"]) + " / 6":
        pos (1630, 228)
        anchor (0.5, 0.5)
        size 34

    grid 2 5:
        pos (960, 295)
        transpose True
        xspacing 132
        yspacing 24

        for stat_key, stat_label in nyra_stat_labels:
            fixed:
                xysize (608, 82)
                add Transform(nyra_creation_art + "stats/stat_row_bg.webp", xysize=(608, 82))
                add Transform(nyra_creation_art + "stats/stat_value.webp", xysize=(116, 56)) xcenter 455 yalign 0.5

                add Transform(Text(renpy.translate_string(stat_label), size=34, layout="nobreak",
                                   color="#FFF1DA"), xysize=(284, 76), fit="scale-down", xalign=0.0):
                    xpos 24
                    yalign 0.5

                use nyra_creation_stat_button(stat_key, stat_label, False, 318)

                text str(player_base_stat(stat_key)):
                    xpos 455
                    xanchor 0.5
                    size 36
                    yalign 0.5

                use nyra_creation_stat_button(stat_key, stat_label, True, 522)
        button:
            id "create_class"
            xysize (608, 82)
            padding (0, 0)
            background Transform(nyra_creation_art + "stats/stat_row_bg.webp", xysize=(608, 82))
            hover_background Transform(nyra_creation_art + "stats/stat_row_bg.webp", xysize=(608, 82), matrixcolor=BrightnessMatrix(.12))
            action Show("nyra_role_picker")
            fixed:
                text class_caption("nyra") xpos 24 yalign 0.5 size 34 color "#FFF1DA"
                add Transform(nyra_creation_art + "stats/stat_value.webp", xysize=(388, 56)) xpos 196 yalign 0.5
                text renpy.translate_string(growth_roles[player["role"]][0]) xcenter 390 yalign 0.5 size 31 color "#FFE2A0"

    add Transform(nyra_creation_art + "panels/panel_subheader.webp", xysize=(450, 66)) xalign 0.5 ypos 881
    text _("Таланты") xalign 0.5 ycenter 914 size 35 color "#FFF1CB"

    hbox:
        pos (270, 960)
        spacing 120

        for category in talent_categories:
            $ category_key = category["key"]
            button:
                id ("create_talent_" + category_key)
                xysize (600, 172)
                padding (0, 0)
                background Transform(nyra_creation_art + "panels/talent_panel_bg.webp", xysize=(600, 172))
                hover_background Transform(nyra_creation_art + "panels/talent_panel_bg.webp", xysize=(600, 172), matrixcolor=BrightnessMatrix(0.14))
                action SetScreenVariable("open_category", category)
                vbox:
                    align (0.5, 0.5)
                    spacing 12
                    text category["name"] size 31 color "#D9B3F2" xalign 0.5
                    text get_talent_name(category, player_talent(category_key)) size 40 color "#FFF1DA" xalign 0.5

    textbutton _("Подтвердить персонажа"):
        id "create_nyra_confirm"
        pos (1280, 1251)
        anchor (0.5, 0.5)
        xysize (660, 88)
        padding (70, 0)
        background Transform(nyra_creation_art + "controls/button_primary_idle.webp", xysize=(660, 88))
        hover_background Transform(nyra_creation_art + "controls/button_primary_idle.webp", xysize=(660, 88), matrixcolor=BrightnessMatrix(0.14))
        insensitive_background Transform(nyra_creation_art + "controls/button_primary_idle.webp", xysize=(660, 88), alpha=0.62)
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
            modal True
            xalign 0.5
            yalign 0.5
            xsize (1360 if touch_input else 1160)
            padding (82, 202, 82, 101)
            background Frame(nyra_creation_art + "panels/panel_description.webp", 0, 0)
            vbox:
                spacing 18
                text open_category["name"] xalign 0.5 size 44 color "#FFD891"
                viewport:
                    ysize 844
                    mousewheel True
                    draggable True
                    scrollbars "vertical"
                    vscrollbar_unscrollable "hide"
                    vbox:
                        spacing 18
                        for talent_id, talent_name in open_category["options"]:
                            $ chosen = player_talent(open_category["key"]) == talent_id
                            button:
                                id ("create_select_" + talent_id)
                                style "inventory_action_button"
                                xfill True
                                yminimum (125 if touch_input else 110)
                                background modal_surface("#513969" if chosen else "#352449","#ffda96" if chosen else "#805c9e","#5b3e70")
                                hover_background Solid("#5B4175")
                                selected chosen
                                action SetDict(player["talents"], open_category["key"], talent_id)
                                hbox:
                                    spacing 22
                                    $ art_key = {"silent_step":"weakest_enemy","quick_dash":"spd","invisibility":"eva","observation":"observation","medicine":"heal_ally","damage":"atk","dodge":"spd","endurance":"def"}.get(talent_id)
                                    add (combat_symbol("stats",art_key) if art_key else squad_passive_art(combat_passives["nyra"][talent_id][3])) xysize (92,92) yalign .5
                                    vbox:
                                        xsize (1020 if touch_input else 820)
                                        spacing 6
                                        text talent_name size (40 if touch_input else 36) color ("#FFE2A3" if chosen else "#FFF1DA")
                                        text talent_descriptions[talent_id] size (34 if touch_input else 30) color "#E9DCEF"
                                        if open_category["key"] == "passive":
                                            $ chance_label = renpy.translate_string(_("Шанс срабатывания: {chance}%")).format(chance=combat_passive_chance("nyra", talent_id))
                                            text chance_label size (32 if touch_input else 27) color "#FFDB93" substitute False
                textbutton _("Готово"):
                    id "create_talent_done"
                    xalign 0.5
                    xysize (264, 72)
                    style "inventory_action_button"
                    text_align (0.5, 0.5)
                    text_size 36
                    background Transform(nyra_creation_art + "panels/panel_subheader.webp", xysize=(264, 72))
                    hover_background Transform(nyra_creation_art + "panels/panel_subheader.webp", xysize=(264, 72), matrixcolor=BrightnessMatrix(0.14))
                    action SetScreenVariable("open_category", None)


screen create_nyra_tutorial():
    modal True
    zorder 160
    default step = None
    $ modal_art = nyra_creation_art + "modal/"
    $ close_tutorial = Hide("create_nyra_tutorial")
    key ["game_menu", "K_AC_BACK"] action close_tutorial

    if step is None:
        add Solid("#130C22CC")
        fixed:
            align (0.5, 0.5)
            xysize (1682, 698)
            add modal_art + "modal_bg.webp"
            add (modal_art + "modal_header.webp") xalign 0.5 ypos 84
            text _("Настройка героини"):
                xalign 0.5
                ycenter 140
                size 54
                color "#FFE2A0"
                outlines [(2, "#220F34")]

            text _("Показать, как выбрать портрет, имя и подкласс Найры, распределить очки и настроить таланты?"):
                xalign 0.5
                ycenter 330
                xsize 1100
                text_align 0.5
                size 46
                color "#FFF1DA"

            hbox:
                xalign 0.5
                ypos 490
                spacing 32
                for button_id, caption, art, button_action in (
                    ("creation_tutorial_skip", _("Пропустить обучение"), "secondary", close_tutorial),
                    ("creation_tutorial_begin", _("Начать обучение"), "primary", SetScreenVariable("step", 0)),
                ):
                    $ path = modal_art + "modal_button_" + art + ".webp"
                    textbutton caption:
                        id button_id
                        style "inventory_action_button"
                        xysize (680, 134)
                        padding (42, 0)
                        background Transform(path, xysize=(680, 134), fit="contain")
                        hover_background Transform(path, xysize=(680, 134), fit="contain", matrixcolor=BrightnessMatrix(0.12))
                        text_size 43
                        text_align (0.5, 0.5)
                        text_color "#FFF1CB"
                        text_hover_color "#FFFFFF"
                        text_outlines [(2, "#190C29")]
                        action button_action
    else:
        $ stat_index = step - 3
        $ last_step = stat_index == len(nyra_stat_labels) + 2
        if stat_index in (len(nyra_stat_labels), len(nyra_stat_labels)+1):
            $ stat_key = "class"
            $ title = _("Класс")
            $ explanation = _("Найра всегда остаётся ассасином и получает +3 к атаке за уровень. Нажми на строку «Ассасин», чтобы выбрать один из шести подклассов.")
            if stat_index > len(nyra_stat_labels):
                $ stat_key = "subclass"
                $ title = _("Подкласс")
                $ current_role = hero_subclass("nyra")
                $ explanation = renpy.translate_string(_("{} · {}. Подкласс меняет и стартовые характеристики. Позже его можно сменить в «Развитии». Вложенные вручную очки сохранятся.")).format(renpy.translate_string(growth_roles[current_role][0]), role_summary(current_role))
            $ area = (1700, 719, 608, 82)
            $ panel_position = (730, 830)
        elif 0 <= stat_index < len(nyra_stat_labels):
            $ stat_key, title = nyra_stat_labels[stat_index]
            $ explanation = nyra_creation_stat_help[stat_key]
            $ area = (960 + (stat_index // 5) * 740, 295 + (stat_index % 5) * 106, 608, 82)
            $ panel_position = (730, 830)
        else:
            $ stat_key = None
            $ page = 3 if last_step else step
            $ area, panel_position, title, explanation = nyra_creation_tutorial_pages[page]

        use creation_tutorial_highlight(area)
        fixed:
            id "creation_tutorial_card"
            pos panel_position
            xysize (1100, 456)
            add Transform(modal_art + "modal_bg.webp", xysize=(1100, 456))
            add Transform(modal_art + "modal_header.webp", xysize=(940, 82)) xalign 0.5 ypos 37
            text title id "creation_tutorial_title" xalign 0.5 ycenter 78 size 40 color "#FFE2A0"

            viewport:
                xalign 0.5
                ypos 136
                xysize (870, 176)
                mousewheel True
                draggable True
                scrollbars "vertical"
                vscrollbar_unscrollable "hide"
                text explanation:
                    id ("creation_tutorial_stat_" + stat_key if stat_key else "creation_tutorial_explanation")
                    xsize 810
                    xalign 0.5
                    text_align 0.5
                    size 34
                    color "#FFF1DA"

            hbox:
                xalign 0.5
                ypos 337
                spacing 14
                for button_id, label, skin, width, button_action in (
                    ("creation_tutorial_back", _("Назад"), "secondary", 210, SetScreenVariable("step", step - 1)),
                    ("creation_tutorial_skip", _("Пропустить обучение"), "secondary", 380, close_tutorial),
                    ("creation_tutorial_next", _("Готово") if last_step else _("Далее"), "primary", 240,
                     close_tutorial if last_step else SetScreenVariable("step", step + 1)),
                ):
                    if step > 0 or button_id != "creation_tutorial_back":
                        $ art = modal_art + "modal_button_" + skin + ".webp"
                        textbutton label:
                            id button_id
                            style "inventory_action_button"
                            xysize (width, 77)
                            padding (24, 0)
                            background Transform(art, xysize=(width, 77))
                            hover_background Transform(art, xysize=(width, 77), matrixcolor=BrightnessMatrix(0.12))
                            text_align (0.5, 0.5)
                            text_size 28
                            text_color "#FFF1CB"
                            action button_action


screen creation_tutorial_highlight(area):
    $ x, y, width, height = area
    $ dim = "#130C22C9"
    $ gold = "#FFDE71"
    add Solid(dim, xysize=(config.screen_width, y))
    add Solid(dim, xysize=(x, height)) pos (0, y)
    add Solid(dim, xysize=(config.screen_width - x - width, height)) pos (x + width, y)
    add Solid(dim, xysize=(config.screen_width, config.screen_height - y - height)) pos (0, y + height)
    add Solid("#FFDE7130", xysize=(width, height)) pos (x, y)
    add Solid(gold, xysize=(width, 5)) pos (x, y)
    add Solid(gold, xysize=(width, 5)) pos (x, y + height - 5)
    add Solid(gold, xysize=(5, height)) pos (x, y)
    add Solid(gold, xysize=(5, height)) pos (x + width - 5, y)



translate english strings:

    old "Портрет"
    new "Portrait"

    old "Три иконки под аватаром — варианты портрета Найры. Нажми на понравившийся. Выбор меняет портрет героини в интерфейсе."
    new "The three icons under Nyra’s avatar are alternative portraits. Select the one you like. It changes how she appears in the interface."

    old "Имя и возраст"
    new "Name and age"

    old "Имя может состоять из букв, пробелов и дефисов. Максимум [nyra_name_max_length] символов. Например, Анна-Мария. Если оставить поле пустым, героиню будут звать Найра. Возраст меняется стрелками под именем."
    new "Names can use up to [nyra_name_max_length] characters, including letters, spaces, and hyphens. For example, Anna-Marie. Leave it blank to use Nyra. Use the arrows below the name to change her age."

    old "На старте у тебя 6 очков. «+» вкладывает очко, «−» возвращает его. За каждый новый уровень получишь ещё 2 свободных очка и 1 очко навыков."
    new "Start with 6 points. Use + to invest a point and − to take it back. Each level grants 2 more free stat points and 1 skill point."

    old "Нажми на карточку «Скрытность», «Физические навыки» или «Пассивные способности». В каждой категории действует один выбранный талант."
    new "Select Stealth, Physical Skills, or Passive Abilities. You can equip one talent in each category."

    old "Усиливает удары. Каждые 5 очков дают +1 HP за ход."
    new "Boosts physical damage. Every 5 points restore 1 HP per turn."

    old "Снижает урон, повышает шанс контратаки и привлекает врагов. Каждые 5 очков дают +1 HP за ход."
    new "Reduces damage, attracts enemies and increases counter chance. Every 5 points restore 1 HP per turn."

    old "Усиливает заклинания и лечение. Можно вложить больше маны без перегрева. Каждые 5 очков дают +1 MP за ход."
    new "Strengthens spells and healing and lets you spend more mana safely. Every 5 points restore 1 extra MP per turn."

    old "Снижает урон от вражеских заклинаний."
    new "Reduces damage from enemy spells."

    old "Повышает шанс уклониться от удара."
    new "Raises the chance to dodge a strike."

    old "Чем выше скорость, тем раньше Найра снова ходит. Быстрый удар сокращает ожидание, тяжёлый — увеличивает."
    new "Higher speed brings Nyra’s next turn closer. A quick attack shortens the wait, a heavy one extends it."

    old "Снижает урон и расширяет сумку. Каждое очко даёт +1 HP за ход."
    new "Reduces damage and adds bag space. Each point restores 1 HP per turn."

    old "Каждое очко даёт Найре +4 к максимуму MP и +1 MP за ход. Большой запас позволяет чаще применять заклинания."
    new "Each point gives Nyra +4 maximum MP and restores 1 extra MP per turn. A larger pool lets you cast more often."

    old "Обучение"
    new "Tutorial"

    old "Настройка героини"
    new "Set up your character"

    old "Показать, как выбрать портрет, имя и подкласс Найры, распределить очки и настроить таланты?"
    new "Learn how to choose Nyra’s portrait, name and subclass, spend points and select talents?"

    old "Начать обучение"
    new "Start tutorial"

    old "Далее"
    new "Next"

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

    old "Подтвердить персонажа"
    new "Confirm Character"

    old "Найра"
    new "Nyra"

translate english strings:
    old "{} · {}. Подкласс меняет и стартовые характеристики. Позже его можно сменить в «Развитии». Вложенные вручную очки сохранятся."
    new "{} · {}. Your subclass also changes starting stats. Switch it later in Development without losing manually invested points."
