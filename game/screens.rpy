################################################################################
## Инициализация
################################################################################

init offset = -1


################################################################################
## Стили
################################################################################

style default:
    properties gui.text_properties()
    language gui.language

style input:
    properties gui.text_properties("input", accent=True)
    adjust_spacing False

style hyperlink_text:
    properties gui.text_properties("hyperlink", accent=True)
    hover_underline True

style gui_text:
    properties gui.text_properties("interface")


style button:
    properties gui.button_properties("button")

style button_text is gui_text:
    properties gui.text_properties("button")
    yalign 0.5


style label_text is gui_text:
    properties gui.text_properties("label", accent=True)

style prompt_text is gui_text:
    properties gui.text_properties("prompt")


style bar:
    ysize gui.bar_size
    left_bar Frame("gui/bar/left.webp", gui.bar_borders, tile=gui.bar_tile)
    right_bar Frame("gui/bar/right.webp", gui.bar_borders, tile=gui.bar_tile)

style vbar:
    xsize gui.bar_size
    top_bar Frame("gui/bar/top.webp", gui.vbar_borders, tile=gui.bar_tile)
    bottom_bar Frame("gui/bar/bottom.webp", gui.vbar_borders, tile=gui.bar_tile)

style scrollbar:
    ysize gui.scrollbar_size
    base_bar Frame("gui/scrollbar/horizontal_[prefix_]bar.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/scrollbar/horizontal_[prefix_]thumb.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)

style vscrollbar:
    xsize gui.scrollbar_size
    base_bar Frame("gui/scrollbar/vertical_[prefix_]bar.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/scrollbar/vertical_[prefix_]thumb.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)

style slider:
    ysize gui.slider_size
    base_bar Frame("gui/slider/horizontal_[prefix_]bar.png", gui.slider_borders, tile=gui.slider_tile)
    thumb "gui/slider/horizontal_[prefix_]thumb.png"

style vslider:
    xsize gui.slider_size
    base_bar Frame("gui/slider/vertical_[prefix_]bar.png", gui.vslider_borders, tile=gui.slider_tile)
    thumb "gui/slider/vertical_[prefix_]thumb.png"


style frame:
    padding gui.frame_borders.padding
    background Frame("gui/frame.webp", gui.frame_borders, tile=gui.frame_tile)



################################################################################
## Внутриигровые экраны
################################################################################


## Экран разговора #############################################################
##
## Экран разговора используется для показа диалога игроку. Он использует два
## параметра — who и what — что, соответственно, имя говорящего персонажа и
## показываемый текст. (Параметр who может быть None, если имя не задано.)
##
## Этот экран должен создать текст с id "what", чтобы Ren'Py могла показать
## текст. Здесь также можно создать наложения с id "who" и id "window", чтобы
## применить к ним настройки стиля.
##
## https://www.renpy.org/doc/html/screen_special.html#say

screen say(who, what, is_nyra=False, portrait=None, momo_portrait=False):
    if who is not None and not is_nyra and portrait is None:
        $ portrait = momo_dialogue_portrait() if momo_portrait else current_npc_dialogue_portrait()
    use dialogue_panel(who, what, is_nyra, portrait, show_controls=quick_menu)


## Делает namebox доступным для стилизации через объект Character.
init python:
    config.character_id_prefixes.append('namebox')

style window is default
style say_label is default
style say_dialogue is default
style say_thought is say_dialogue

style namebox is default
style namebox_label is say_label


style window:
    xalign 0.5
    xfill True
    yalign gui.textbox_yalign
    ysize gui.textbox_height

    background Image("gui/textbox.webp", xalign=0.5, yalign=1.0)

style namebox:
    xpos gui.name_xpos
    xanchor gui.name_xalign
    xsize gui.namebox_width
    ypos gui.name_ypos
    ysize gui.namebox_height

    background Frame("gui/namebox.webp", gui.namebox_borders, tile=gui.namebox_tile, xalign=gui.name_xalign)
    padding gui.namebox_borders.padding

style say_label:
    properties gui.text_properties("name", accent=True)
    xalign gui.name_xalign
    yalign 0.5

style say_dialogue:
    properties gui.text_properties("dialogue")

    xpos gui.dialogue_xpos
    xsize gui.dialogue_width
    ypos gui.dialogue_ypos

    adjust_spacing False

## Экран ввода #################################################################
##
## Этот экран используется, чтобы показывать renpy.input. Это параметр запроса,
## используемый для того, чтобы дать игроку ввести в него текст.
##
## Этот экран должен создать наложение ввода с id "input", чтобы принять
## различные вводимые параметры.
##
## https://www.renpy.org/doc/html/screen_special.html#input

screen input(prompt):
    style_prefix "input"

    window:

        vbox:
            xanchor gui.dialogue_text_xalign
            xpos gui.dialogue_xpos
            xsize gui.dialogue_width
            ypos gui.dialogue_ypos

            text prompt style "input_prompt"
            input id "input"

style input_prompt is default

style input_prompt:
    xalign gui.dialogue_text_xalign
    properties gui.text_properties("input_prompt")

style input:
    xalign gui.dialogue_text_xalign
    xmaximum gui.dialogue_width


## Экран выбора ################################################################
##
## Этот экран используется, чтобы показывать внутриигровые выборы,
## представленные оператором menu. Один параметр, вложения, список объектов,
## каждый с заголовком и полями действия.
##
## https://www.renpy.org/doc/html/screen_special.html#choice

define dialogue_choice_art = "gui/choice/"

screen choice(items, question=None, question_speaker=None, question_portrait=None, keep_question=False, reverse_answers=False, lesson=False):
    modal True
    if keep_question:
        $ previous_line = renpy.last_say()
        $ question = previous_line.what
        $ question_speaker = getattr(previous_line.who, "name", None)
        $ question_portrait = current_npc_dialogue_portrait()
    $ touch = renpy.variant("touch")
    $ width = 1620 if touch else 1440
    $ speaker_on_right = not lesson and any(tag in character_registry and tag != "nyra" for tag in renpy.get_showing_tags())
    frame:
        xalign (0.0 if speaker_on_right else 1.0)
        xoffset (60 if speaker_on_right else -60)
        ypos 112
        xsize width
        padding (52, 110, 52, 92)
        background Frame(Transform(dialogue_choice_art + "choice_panel_bg.webp", xysize=(750, 565)), 84, 104)
        frame:
            xfill True
            padding (0, 0)
            background None
            vbox:
                spacing 14
                if lesson and question:
                    text question size (38 if touch else 34) color "#FFF1DC" xalign .5 text_align .5
                text _("Выбери ответ") xalign 0.5 size (39 if touch else 35) color "#F7D79D"
                add Transform(dialogue_choice_art + "choice_header_divider.webp", xysize=(490, 28), fit="contain") xalign 0.5
                viewport:
                    id "choice_scroll"
                    xfill True
                    ysize min(710 if lesson else (410 if touch else 455) if question else 745, sum(max(195 if touch else 150, 54 * (1 + len(item.caption) // 48) + 44) + 8 for item in items))
                    mousewheel True
                    draggable True
                    scrollbars "vertical"
                    vscrollbar_base_bar Frame(dialogue_choice_art + "scrollbar_track.webp", 0, 18)
                    vscrollbar_thumb Frame(dialogue_choice_art + "scrollbar_thumb.webp", 0, 30)
                    vscrollbar_unscrollable "hide"
                    vscrollbar_xsize (26 if touch else 18)
                    vbox:
                        xfill True
                        spacing 8
                        for index, item in enumerate(items[::-1] if reverse_answers else items):
                            textbutton item.caption:
                                id ("choice_option_" + str(index))
                                style "choice_button"
                                action item.action
                                xfill True
                                yminimum (195 if touch else 150)
                                text_size (54 if touch else 48)

    if question and not lesson:
        use dialogue_panel(question_speaker, question, portrait=question_portrait)

style choice_button is button:
    padding (54, 23)
    properties academy_faces["primary"]

style choice_button_text is button_text:
    color "#FFF1DC"
    hover_color "#FFF5C9"
    insensitive_color "#BBACBF"
    xalign 0.0
    textalign 0.0
    layout "greedy"

## Экран быстрого меню #########################################################
##
## Быстрое меню показывается внутри игры, чтобы обеспечить лёгкий доступ к
## внеигровым меню.

screen quick_menu():

    ## Гарантирует, что оно появляется поверх других экранов.
    zorder 100

    if quick_menu and not momo_morning_stage and not kitchen_open and not renpy.get_screen("academy_quests") and (dialogue_ui_active() or squad_battle is None) and not renpy.get_screen("say") and not renpy.get_screen("create_nyra_tutorial"):

        hbox:
            style_prefix "quick"
            style "quick_menu"
            spacing 65

            textbutton _("Назад") action Rollback()
            textbutton _("История") action ShowMenu('history')
            textbutton _("Авто") action Preference("auto-forward", "toggle")
            textbutton _("Сохранить") action ShowMenu('save')
            textbutton _("Б.Сохр") action QuickSave()
            textbutton _("Б.Загр") action QuickLoad()
            textbutton _("Опции") action ShowMenu('preferences')

    if quick_menu and not renpy.get_screen("say"):
        use dialogue_skip_button()


## Данный код гарантирует, что экран быстрого меню будет показан в игре в любое
## время, если только игрок не скроет интерфейс.
init python:
    config.overlay_screens.append("quick_menu")

default quick_menu = True

style quick_menu is hbox
style quick_button is default
style quick_button_text is button_text

style quick_menu:
    xalign 0.5
    yalign 1.0
    yoffset -38

style quick_button:
    properties gui.button_properties("quick_button")

style quick_button_text:
    properties gui.text_properties("quick_button")


################################################################################
## Экраны Главного и Игрового меню
################################################################################

## Экран навигации #############################################################
##
## Этот экран включает в себя главное и игровое меню, и обеспечивает навигацию к
## другим меню и к началу игры.


screen navigation():

    $ phone_layout = renpy.variant("small")
    $ button_size = (384, 128) if phone_layout else (300, 100)
    $ button_x = 62 if phone_layout else 104

    fixed:

        # 1. Начать / Сохранить
        button:
            xpos button_x
            ypos (382 if phone_layout else 448)
            xysize button_size

            style "academy_primary"

            if main_menu:
                action Start()
                text _("Начать"):
                    xalign 0.5
                    yalign 0.5
                    size (40 if phone_layout else 35)
            else:
                action ShowMenu("save")
                text _("Сохранить"):
                    xalign 0.5
                    yalign 0.5
                    size (40 if phone_layout else 35)

        # 2. Загрузить
        button:
            xpos button_x
            ypos (528 if phone_layout else 548)
            xysize button_size

            style "academy_primary"

            action ShowMenu("load")

            text _("Загрузить"):
                xalign 0.5
                yalign 0.5
                size (40 if phone_layout else 35)

        # 3. Настройки
        button:
            xpos button_x
            ypos (674 if phone_layout else 648)
            xysize button_size

            style "academy_primary"

            action ShowMenu("preferences")

            text _("Настройки"):
                xalign 0.5
                yalign 0.5
                size (40 if phone_layout else 35)

        # 4. Об игре / История
        button:
            xpos button_x
            ypos (820 if phone_layout else 748)
            xysize button_size

            style "academy_primary"

            if main_menu:
                action ShowMenu("about")
                text _("Об игре"):
                    xalign 0.5
                    yalign 0.5
                    size (40 if phone_layout else 35)
            else:
                action ShowMenu("history")
                text _("История"):
                    xalign 0.5
                    yalign 0.5
                    size (40 if phone_layout else 35)

        # 5. Помощь
        if renpy.variant("pc") or (renpy.variant("web") and not renpy.variant("mobile")):

            button:
                xpos button_x
                ypos 848
                xysize button_size

                style "academy_primary"

                action ShowMenu("help")

                text _("Помощь"):
                    xalign 0.5
                    yalign 0.5
                    size (40 if phone_layout else 35)

        # 6. Выход / Главное меню
        if main_menu:

            if renpy.variant("pc"):

                button:
                    xpos button_x
                    ypos 948
                    xysize button_size

                    style "academy_primary"

                    action Quit(confirm=True)

                    text _("Выход"):
                        xalign 0.5
                        yalign 0.5
                        size (40 if phone_layout else 35)

        else:

            button:
                xpos button_x
                ypos (966 if phone_layout else 948)
                xysize button_size

                style "academy_primary"

                if _in_replay:
                    action EndReplay(confirm=True)
                    text _("Завершить повтор"):
                        xalign 0.5
                        yalign 0.5
                        size (36 if phone_layout else 30)
                else:
                    action MainMenu()
                    text _("Главное меню"):
                        xalign 0.5
                        yalign 0.5
                        size (36 if phone_layout else 30)



style navigation_button is gui_button
style navigation_button_text is gui_button_text

style navigation_button:
    size_group "navigation"
    properties gui.button_properties("navigation_button")

style navigation_button_text:
    properties gui.text_properties("navigation_button")


## Экран главного меню #########################################################
##
## Используется, чтобы показать главное меню после запуска игры.
##
## https://www.renpy.org/doc/html/screen_special.html#main-menu


init python:
    def menu_music_current():
        current = renpy.music.get_playing(channel="music")
        # Ren'Py возвращает и спецификацию запуска после перемотки.
        if current and current.startswith("<"):
            current = current.partition(">")[2]
        return current

    def menu_music_title():
        current = menu_music_current()
        title = current.rsplit("/", 1)[-1].rsplit(".", 1)[0] if current else ""
        title = {
            "menu_track_01": _("Трек меню 01"),
            "menu_track_02": _("Трек меню 02"),
            "menu_track_03": _("Трек меню 03"),
        }.get(title, title)
        # Не выпускаем длинное имя за нижнюю границу экрана.
        return title if len(title) <= 28 else title[:27] + "…"

    def menu_music_seek(fraction):
        current = menu_music_current()
        duration = renpy.music.get_duration(channel="music")
        if current not in menu_music_tracks or not duration:
            return
        position = min(max(fraction, 0.0) * duration, max(duration - 0.05, 0.0))
        was_paused = renpy.music.get_pause(channel="music")
        index = menu_music_tracks.index(current)
        following = menu_music_tracks[index + 1:] + menu_music_tracks[:index + 1]
        # Только первый проход начинается с выбранной позиции; следующие — целиком.
        renpy.music.play("<from {:.6f}>{}".format(position, current), channel="music", loop=False, fadeout=0)
        renpy.music.queue(following, channel="music", loop=True, clear_queue=False)
        if was_paused:
            renpy.music.set_pause(True, channel="music")

    class MenuMusicSeekValue(BarValue):
        def __init__(self):
            self.updating = False
            self.adjustment = None
            self.dragging = False

        def changed(self, value):
            # Было: перемотка при каждом изменении значения.
            if not self.updating and not self.dragging:
                if menu_music_current() not in menu_music_tracks:
                    return
                self.dragging = True

        def released(self):
            if self.dragging:
                self.dragging = False
                menu_music_seek(self.adjustment.value)

        def cancel(self):
            self.dragging = False

        def get_adjustment(self):
            # Не сбрасываем позицию в ноль при обновлении экрана таймером.
            # Было: создание нового adjustment при каждом вызове.
            if self.adjustment is None:
                self.adjustment = renpy.ui.adjustment(range=1.0, value=0.0, changed=self.changed)
            return self.adjustment

        def periodic(self, st):
            if self.dragging:
                return 0.1
            duration = renpy.music.get_duration(channel="music")
            position = renpy.music.get_pos(channel="music")
            if position is not None and duration:
                self.updating = True
                try:
                    self.adjustment.change(min(max(position / duration, 0.0), 1.0))
                finally:
                    self.updating = False
            return 0.1

    def menu_music_step(direction):
        # Источник состояния — реальный канал, включая автоматическую смену трека.
        # Было: current = renpy.music.get_playing(channel="music")
        current = menu_music_current()
        index = menu_music_tracks.index(current) if current in menu_music_tracks else 0
        index = (index + direction) % len(menu_music_tracks)
        tracks = menu_music_tracks[index:] + menu_music_tracks[:index]
        renpy.music.play(tracks, channel="music", loop=True, fadeout=0)

    def menu_music_toggle():
        # Было: if renpy.music.get_playing(channel="music") in menu_music_tracks:
        if menu_music_current() in menu_music_tracks:
            renpy.music.set_pause(not renpy.music.get_pause(channel="music"), channel="music")
        else:
            renpy.music.play(menu_music_tracks, channel="music", loop=True, fadeout=0)

    def menu_music_start():
        queued = renpy.music.get_loop(channel="music") or ()
        if sorted(queued) != sorted(menu_music_tracks):
            renpy.music.play(menu_music_tracks, channel="music", loop=True, if_changed=True)

    def menu_music_stop():
        queued = renpy.music.get_loop(channel="music") or []
        if any(track in menu_music_tracks for track in queued) or (
            not queued and menu_music_current() in menu_music_tracks
        ):
            renpy.music.stop(channel="music", fadeout=0)

    config.start_callbacks.append(menu_music_stop)
    config.after_load_callbacks.append(menu_music_stop)


screen main_menu():

    tag menu

    # Основной фон академии.
    add "gui/main_menu/background.webp"

    vbox:
        xanchor 1.0
        xpos (2464 if renpy.variant("android") else 2500)
        ypos 1324
        text udaa_version_label size 34 xalign 1.0 color "#FFF1C1" outlines [(3, "#160D20", 0, 0)]
        text udaa_build_label size 29 xalign 1.0 color "#EAC5EA" outlines [(3, "#160D20", 0, 0)]

    default music_seek_value = MenuMusicSeekValue()
    on "show" action Function(menu_music_start)
    on "replace" action Function(menu_music_start)
    on "hide" action Function(music_seek_value.cancel)
    on "replaced" action Function(music_seek_value.cancel)

    # Над неизменёнными кнопками (их верхняя граница Y=1260).
    bar:
        style "menu_music_seek"
        # Было: xpos 60; ПК сохраняет прежние координаты.
        xpos (96 if renpy.variant("android") else 60)
        # Было: ypos 1174 при высоте 70. До кнопок остаётся 16 px.
        # Было: ypos 1216.
        ypos (1020 if renpy.variant("android") else 1216)
        value music_seek_value
        released Function(music_seek_value.released)

    # Обновляем название и состояние после автоматического перехода к следующей песне.
    timer 0.25 repeat True action Function(renpy.restart_interaction)

    text menu_music_title():
        # Было: xpos 60, ypos 1384, xsize 384.
        xpos (96 if renpy.variant("android") else 60)
        ypos (1298 if renpy.variant("android") else 1384)
        xsize (576 if renpy.variant("android") else 384)
        textalign 0.5
        layout "subtitle"
        # Было: size 22.
        size (32 if renpy.variant("android") else 22)
        color "#FFF1C1"

    # Плеер в свободном левом нижнем углу; существующие кнопки начинаются с X=1652.
    ## Music panel (main_menu)
    hbox:
        # Было: xpos 60, yoffset -60, spacing 12.
        xpos (96 if renpy.variant("android") else 60)
        yalign 1.0
        yoffset (-160 if renpy.variant("android") else -60)
        spacing (18 if renpy.variant("android") else 12)
        style_prefix "menu_music"

        button:
            action Function(menu_music_step, -1)
            add "gui/music_player/previous.webp":
                align (0.5, 0.5)
                if renpy.variant("android"):
                    xysize (180, 180)
        button:
            action Function(menu_music_toggle)
            # Та же проверка состояния с учётом спецификации перемотки <from ...>.
            add ("gui/music_player/play.webp" if renpy.music.get_pause(channel="music") or menu_music_current() not in menu_music_tracks else "gui/music_player/pause.webp"):
                align (0.5, 0.5)
                if renpy.variant("android"):
                    xysize (180, 180)
        button:
            action Function(menu_music_step, 1)
            add "gui/music_player/next.webp":
                align (0.5, 0.5)
                if renpy.variant("android"):
                    xysize (180, 180)



    vbox:
        xpos 1652
        ypos 50
        use title_command(_("Новая игра"), Start())
        use title_command(_("Продолжить"), ContinueWithGameMusic())
        use title_command(_("Загрузить"), ShowMenu("load"))
        use title_command(_("Настройки"), ShowMenu("preferences"))

    hbox:
        xpos 1652
        ypos 1084
        spacing 83
        use title_command(_("Помощь"), ShowMenu("help"), "help")
        use title_command(_("Об игре"), ShowMenu("about"), "about")
        use title_command(_("Выход"), Quit(confirm=True), "exit")


screen title_command(caption, command, icon=None):
    $ plate = Transform("gui/game_menu/nav_button_idle.webp", xysize=(236, 82) if icon else (876, 240))
    button:
        action command
        alt caption
        xysize ((236, 236) if icon else (876, 240))
        padding (0, 0)
        background None
        hover_background None
        fixed:
            if icon:
                # Берём только медальон над старой подписью.
                add Transform("gui/main_menu/" + icon + "_idle.webp", crop=(0, 0, 236, 160))
            fixed:
                xysize ((236, 82) if icon else (876, 240))
                align (0.5, 1.0)
                add plate at title_plate_feedback
                text caption:
                    align (0.5, 0.5)
                    text_align 0.5
                    xmaximum (170 if icon else 574)
                    size (31 if icon else 66)
                    bold True
                    color "#FFF1D6"
                    hover_color "#FFDC83"
                    insensitive_color "#B7A8B7"
                    outlines [(2, "#290D32", 0, 2)]

transform title_plate_feedback:
    on idle:
        matrixcolor IdentityMatrix()
    on hover:
        matrixcolor BrightnessMatrix(0.14)
    on insensitive:
        matrixcolor SaturationMatrix(0.25) * BrightnessMatrix(-0.13)


style menu_music_seek is bar:
    # Было: xysize (384, 32)
    # Было: xysize (384, 70)
    xysize (384, 28)
    bar_resizing True
    # Было: полосы ysize=8, бегунок xysize=(32, 32).
    # Было: полосы и бегунок высотой 70 px.
    left_bar Solid("#88187a", ysize=28)
    right_bar Solid("#351331", ysize=28)
    thumb Transform("gui/preferences/slider_thumb.webp", xysize=(28, 28))
    thumb_align 0.5
    thumb_offset 0

style menu_music_button is gui_button:
    # Было: xysize (128, 104)
    xysize (120, 120)
    padding (0, 0)
    idle_background "gui/file_slots/page_button_idle.webp"
    hover_background "gui/file_slots/page_button_hover.webp"
    insensitive_background "gui/file_slots/page_button_insensitive.webp"

style menu_music_button_text is gui_button_text:
    size 36
    xalign 0.5
    yalign 0.5
    # Было: color "#E8CA63"
    # Было: hover_color "#FFDCDC"
    color "#FFF1C1"
    hover_color "#FFF1C1"
    insensitive_color "#FFF1C1"

## Button UI x24 y26  w72 h72



style main_menu_frame is empty
style main_menu_vbox is vbox
style main_menu_text is gui_text
style main_menu_title is main_menu_text
style main_menu_version is main_menu_text

style main_menu_frame:
    xsize 560
    yfill True

    background "gui/overlay/main_menu.webp"

style main_menu_vbox:
    xalign 1.0
    xoffset -40
    xmaximum 1600
    yalign 1.0
    yoffset -40

style main_menu_text:
    properties gui.text_properties("main_menu", accent=True)

style main_menu_title:
    properties gui.text_properties("title")

style main_menu_version:
    properties gui.text_properties("version")


## Экран игрового меню #########################################################
##
## Всё это показывает основную, обобщённую структуру экрана игрового меню. Он
## вызывается с экраном заголовка и показывает фон, заголовок и навигацию.
##
## Параметр scroll может быть None или один из "viewport" или "vpgrid". Этот
## экран предназначен для использования с одним или несколькими дочерними
## элементами, которые трансклюдируются (помещаются) внутрь него.

screen game_menu(title, scroll=None, yinitial=0.0, spacing=0, viewport_size=None):

    style_prefix "game_menu"

    add "gui/game_menu/background.webp"

    if scroll == "info":
        # Внутренняя область рисованной рамки, без лент и угловых цветов.
        fixed:
            pos (620, 304)
            xysize (1710, 730)
            transclude
    else:
        frame:
            style "game_menu_outer_frame"

            hbox:

                ## Резервирует пространство для навигации.
                frame:
                    style "game_menu_navigation_frame"

                frame:
                    style "game_menu_content_frame"

                    if scroll == "viewport":

                        viewport:
                            yinitial yinitial
                            if viewport_size:
                                xysize viewport_size
                            scrollbars "vertical"
                            mousewheel True
                            draggable True
                            pagekeys True

                            side_yfill True

                            vbox:
                                spacing spacing

                                transclude

                    elif scroll == "vpgrid":

                        vpgrid:
                            cols 1
                            yinitial yinitial

                            scrollbars "vertical"
                            mousewheel True
                            draggable True
                            pagekeys True

                            side_yfill True

                            spacing spacing

                            transclude

                    else:

                        transclude

    use navigation

    # Старая кнопка:
    # textbutton _("Вернуться"):
    #     style "return_button"
    #     action Return()

    # Новая круглая кнопка.
    button:
        xpos 104
        ypos 1140
        xsize 300
        ysize 300

        background "gui/game_menu/nav_return_button_idle.webp"
        hover_background "gui/game_menu/nav_return_button_hover.webp"

        action Return()

    # Старый заголовок:
    # label title

    # Рамка заголовка и текст по центру.
    fixed:
        xpos 20
        ypos 30
        xsize 800
        ysize 250

        add "gui/game_menu/menu_title_frame.webp":
            xsize 800
            ysize 250

        text title:
            xalign 0.5
            yalign 0.5
            size 48
            color "#F5E6C8"
            text_align 0.5

    if main_menu:
        key "game_menu" action ShowMenu("main_menu")


style game_menu_outer_frame is empty
style game_menu_navigation_frame is empty
style game_menu_content_frame is empty
style game_menu_viewport is gui_viewport
style game_menu_side is gui_side
style game_menu_scrollbar is gui_vscrollbar

style game_menu_label is gui_label
style game_menu_label_text is gui_label_text

style return_button is navigation_button
style return_button_text is navigation_button_text

style game_menu_outer_frame:
    bottom_padding 60
    top_padding 240

    # Старое наложение:
    # background "gui/overlay/game_menu.webp"

    # Убираем стандартное наложение:
    background None

style game_menu_navigation_frame:
    xsize 560
    yfill True

style game_menu_content_frame:
    left_margin 80
    right_margin 40
    top_margin 20

style game_menu_viewport:
    xsize 1840

style game_menu_vscrollbar:
    unscrollable gui.unscrollable

style game_menu_side:
    spacing 20

style game_menu_label:
    xpos 100
    ysize 240

style game_menu_label_text:
    size 100
    color gui.accent_color
    yalign 0.5

style return_button:
    xpos gui.navigation_xpos
    yalign 1.0
    yoffset -60


## Экран Об игре ###############################################################
##
## Этот экран показывает авторскую информацию об игре и Ren'Py.
##
screen menu_reading_area(offset=0, adjustment=None):
    fixed:
        ypos offset
        xysize (1710, 694 - offset)
        viewport:
            id "menu_reading_view"
            style "viewport"
            xysize (1610, 694 - offset)
            yadjustment adjustment
            mousewheel True
            draggable True
            pagekeys True
            vbox:
                xsize 1600
                spacing 30
                transclude
        vbar:
            style "nyra_inventory_scrollbar"
            xpos 1650
            xysize (32, 694 - offset)
            value YScrollValue("menu_reading_view")
            unscrollable "hide"


screen about():
    tag menu
    use game_menu(_("Об игре"), scroll="info"):
        use menu_reading_area():
            vbox:
                spacing 12
                text "Unlucky Dungeon Adventure Academy" size 62 color "#FFE1A1"
                text _("[udaa_version_label] · [udaa_build_label] · Ren’Py [renpy.version_only]") size 36 color "#EAC5EA"
            text _("Найра поступает в академию искателей приключений. Как провести день после занятий? Можно отправиться с отрядом в подземелье, выковать новый меч или угостить подругу её любимым блюдом.") style "about_text"
            vbox:
                spacing 10
                text _("Разработчик") style "about_heading"
                text "Splitshard" style "about_text"
            vbox:
                spacing 10
                text _("Использование ИИ") style "about_heading"
                text _("При разработке игры я использую ИИ для написания кода, создания иллюстраций и работы над диалогами.") style "about_text"
            if gui.about:
                text "[gui.about!t]" style "about_text"

style about_heading is gui_text:
    size 44
    color "#FFD58B"

style about_text is gui_text:
    size 40
    xmaximum 1580
    color "#FFF1DA"
    line_spacing 5


## Экраны загрузки и сохранения ################################################
##
## Эти экраны ответственны за возможность сохранять и загружать игру. Так
## как они почти одинаковые, оба реализованы по правилам третьего экрана —
## file_slots.
##
## https://www.renpy.org/doc/html/screen_special.html#save 

screen save():

    tag menu

    use file_slots(_("Сохранить"))


screen load():

    tag menu

    use file_slots(_("Загрузить"))


screen file_slots(title):

    default page_name_value = FilePageNameInputValue(pattern=_("{} страница"), auto=_("Автосохранения"), quick=_("Быстрые сохранения"))
    $ phone_layout = renpy.variant("small")
    $ pages_per_group = 5 if phone_layout else 9

    use game_menu(title):

        fixed:

            ## Это гарантирует, что ввод будет принимать enter перед остальными
            ## кнопками.
            order_reverse True

            ## Номер страницы, который может быть изменён посредством клика на
            ## кнопку.
            # button:
            #     style "page_label"

            #     key_events True
            #     xalign 0.5
            #     action page_name_value.Toggle()

            #     input:
            #         style "page_label_text"
            #         value page_name_value

            ## Таблица слотов.
            grid gui.file_slot_cols gui.file_slot_rows:
                style_prefix "slot"

                # Было: центрирование во всех вариантах.
                # xalign 0.5
                # yalign 0.5
                # ПК: начало контейнера (640, 260), сетка на экране (698, 250).
                if phone_layout:
                    xalign 0.5
                    xoffset -64
                    ypos 20
                else:
                    xpos 58
                    ypos -10

                spacing gui.slot_spacing

                for i in range(gui.file_slot_cols * gui.file_slot_rows):

                    $ slot = i + 1

                    $ slot_size = (660, 350) if phone_layout else (500, 350)
                    $ delete_size = (88, 88) if phone_layout else (64, 64)

                    fixed:
                        xysize slot_size

                        button:
                            action FileAction(slot)

                            xysize slot_size
                            background ("gui/file_slots/empty_slot_phone_idle.webp" if phone_layout else "gui/file_slots/empty_slot_idle.webp")
                            hover_background ("gui/file_slots/empty_slot_phone_hover.webp" if phone_layout else "gui/file_slots/empty_slot_hover.webp")

                            # Было: has vbox. Fixed позволяет привязать пустую подпись к низу карточки.
                            # Было: has fixed (без явного размера внутренней области).
                            has fixed:
                                # Размер карточки минус padding по 20 px с каждой стороны.
                                xysize ((620, 310) if phone_layout else (460, 310))

                            if not phone_layout and FileLoadable(slot):
                                # ПК: скриншот (50, 20) относительно карточки, размер 400x225.
                                add FileScreenshot(slot):
                                    xalign 0.5
                                    ypos 0
                                    xysize (400, 225)

                                # Здесь впоследствии можно добавить прозрачную рамку поверх скриншота.
                                # Дата отдельно от миниатюры: нижняя граница на Y=290 карточки.
                                text FileTime(slot, format=_("{#file_time}%A, %d %B %Y, %H:%M"), empty=_("Пустой слот")):
                                    style "slot_time_text"
                                    xalign 0.5
                                    xsize 440
                                    textalign 0.5
                                    yalign 1.0
                                    yoffset -40
                                    size 18
                                    color "#FFF1C1"
                                    hover_color "#FFF1C1"
                            elif phone_layout:
                                if FileLoadable(slot):
                                    vbox:
                                        xalign 0.5
                                        spacing 4

                                        add FileScreenshot(slot):
                                            xalign 0.5
                                            xysize (400, 225)

                                        text FileTime(slot, format=_("{#file_time}%A, %d %B %Y, %H:%M")):
                                            style "slot_time_text"
                                            xalign 0.5
                                            xsize 600
                                            textalign 0.5
                                            yoffset 0

                                        text FileSaveName(slot):
                                            style "slot_name_text"
                                            xalign 0.5
                                            xsize 600
                                            textalign 0.5
                                            yoffset 0
                            else:
                                # Прежняя компоновка пустых слотов и мобильного варианта.
                                vbox:
                                    # Было: add FileScreenshot(slot) xalign 0.5
                                    add FileScreenshot(slot):
                                        xalign 0.5
                                        xysize (400, 225)

                                    if FileLoadable(slot):
                                        text FileTime(slot, format=_("{#file_time}%A, %d %B %Y, %H:%M"), empty=_("Пустой слот")):
                                            style "slot_time_text"

                                    # На ПК заполненный слот показывает только дату и время.
                                    text FileSaveName(slot):
                                        style "slot_name_text"

                            if not FileLoadable(slot):
                                text FileTime(slot, format=_("{#file_time}%A, %d %B %Y, %H:%M"), empty=_("Пустой слот")):
                                    style "slot_time_text"
                                    xalign 0.5
                                    yalign 1.0
                                    # Нижний padding карточки 20 + смещение 30 = 50 px.
                                    yoffset -40
                                    color "#FFF1C1"
                                    hover_color "#FFF1C1"

                            key "save_delete" action FileDelete(slot)

                        textbutton "X":
                            style "academy_danger"
                            text_style "page_button_text"
                            xysize delete_size
                            xalign 1.0
                            yalign 0.0
                            offset (-8, 8)
                            text_size (38 if phone_layout else 30)
                            alt _("Удалить сохранение")
                            action FileDelete(slot, confirm=False)

            ## Кнопки для доступа к другим страницам.
            vbox:
                style_prefix "page"

                xalign 0.5
                if phone_layout:
                    xoffset -64
                    ypos 780
                else:
                    yalign 1.0
                    xoffset -80
                    yoffset -250

                hbox:
                    xalign 0.5

                    # Было: spacing gui.page_spacing
                    # 13 кнопок по 120 px + 12 промежутков по 12 px = 1704 px.
                    spacing 12

                    textbutton _("<") action FilePagePrevious()
                    key "save_page_prev" action FilePagePrevious()

                    if config.has_autosave:
                        textbutton _("{#auto_page}А") action FilePage("auto")

                    if config.has_quicksave:
                        textbutton _("{#quick_page}Б") action FilePage("quick")

                    ## range(1, 10) задаёт диапазон значений от 1 до 9.
                    # for page in range(1, 10):
                    #     textbutton "[page]" action FilePage(page)

                    # Текущая страница сохранений.
                    $ current_page = FileCurrentPage()

                    # Для автоматических и быстрых сохранений показываем первую группу.
                    $ page_number = int(current_page) if str(current_page).isdigit() else 1

                    $ first_page = ((page_number - 1) // pages_per_group) * pages_per_group + 1

                    for page in range(first_page, first_page + pages_per_group):
                        textbutton "[page]" action FilePage(page)

                    textbutton _(">") action FilePageNext()
                    key "save_page_next" action FilePageNext()

                # if config.has_sync:
                #     if CurrentScreenName() == "save":
                #         textbutton _("Загрузить Sync"):
                #             action UploadSync()
                #             xalign 0.5
                #     else:
                #         textbutton _("Скачать Sync"):
                #             action DownloadSync()
                #             xalign 0.5


style page_label is gui_label
style page_label_text is gui_label_text
style page_button is academy_square
style page_button_text is gui_button_text

style slot_button is gui_button
style slot_button_text is gui_button_text

style slot_time_text is slot_button_text
style slot_name_text is slot_button_text

style page_label:
    xpadding 100
    ypadding 6
    xalign 0.5

style page_label_text:
    textalign 0.5
    layout "subtitle"
    hover_color gui.hover_color

style page_button:
    xysize (120, 120)
    padding (0, 0)

style page_button_text:
    properties gui.text_properties("page_button")
    size 44
    xalign 0.5
    yalign 0.5
    textalign 0.5
    color "#FFF1C1"
    hover_color "#FFFFFF"
    insensitive_color "#A99AAB"
    # FilePage.get_selected() отмечает текущую страницу; это не insensitive.
    selected_idle_color "#FFD166"
    selected_hover_color "#FFD166"

style slot_button:
    properties gui.button_properties("slot_button")
    xysize (500, 350)

style slot_button_text:
    properties gui.text_properties("slot_button")
    color "#FFF1C1"
    hover_color "#FFFFFF"
    # ПК: место для двух строк даты и строки названия под миниатюрой.
    size (gui.slot_button_text_size if renpy.variant("small") else 22)

style slot_time_text:
    color "#FFF1C1"
    yoffset -15

style slot_name_text:
    color "#FFF1C1"
    yoffset -15


## Экран настроек ##############################################################
##
## Экран настроек позволяет игроку настраивать игру под себя.
##
## https://www.renpy.org/doc/html/screen_special.html#preferences

screen preferences():

    tag menu

    use game_menu(_("Настройки"), scroll="viewport", viewport_size=(1560, 900) if renpy.variant("small") else None):

        vbox:

            hbox:
                box_wrap True

                if renpy.variant("pc") or renpy.variant("web"):

                    vbox:
                        style_prefix "radio"
                        label _("Режим экрана")
                        textbutton _("Оконный"):
                            if renpy.variant("pc") and renpy.get_renderer_info()["resizable"]:
                                action Function(fit_desktop_window)
                                selected (not preferences.fullscreen)
                            else:
                                action Preference("display", "window")
                        textbutton _("Полный") action Preference("display", "fullscreen")

                vbox:
                    style_prefix "check"
                    label _("Пропуск")
                    textbutton _("Всего текста") action Preference("skip", "toggle")
                    textbutton _("После выборов") action Preference("after choices", "toggle")
                    textbutton _("Переходов") action InvertSelected(Preference("transitions", "toggle"))

                if not main_menu:
                    vbox:
                        style_prefix "check"
                        label _("Чтение")
                        textbutton _("Авточтение"):
                            id "preferences_auto_forward"
                            action Preference("auto-forward", "toggle")

                vbox:
                    style_prefix "radio"
                    label _("Язык")
                    textbutton "Русский" action Language(None)
                    textbutton "English" action Language("english")

            null height (4 * gui.pref_spacing)

            hbox:
                style_prefix "slider"
                box_wrap True

                vbox:

                    label _("Скорость текста")

                    bar value Preference("text speed")

                    label _("Скорость авточтения")

                    bar value Preference("auto-forward time")

                vbox:

                    if config.has_music:
                        label _("Громкость музыки")

                        hbox:
                            bar value Preference("music volume")

                    if config.has_sound:

                        label _("Громкость звуков")

                        hbox:
                            bar value Preference("sound volume")

                            if config.sample_sound:
                                textbutton _("Тест") action Play("sound", config.sample_sound)


                    if config.has_voice:
                        label _("Громкость голоса")

                        hbox:
                            bar value Preference("voice volume")

                            if config.sample_voice:
                                textbutton _("Тест") action Play("voice", config.sample_voice)

                    if config.has_music or config.has_sound or config.has_voice:
                        null height gui.pref_spacing

                        textbutton _("Без звука"):
                            action Preference("all mute", "toggle")
                            style "mute_all_button"


style pref_label is gui_label
style pref_label_text is gui_label_text
style pref_vbox is vbox

style radio_label is pref_label
style radio_label_text is pref_label_text
style radio_button is gui_button
style radio_button_text is gui_button_text
style radio_vbox is pref_vbox

style check_label is pref_label
style check_label_text is pref_label_text
style check_button is gui_button
style check_button_text is gui_button_text
style check_vbox is pref_vbox

style slider_label is pref_label
style slider_label_text is pref_label_text
style slider_slider is gui_slider
style slider_button is gui_button
style slider_button_text is gui_button_text
style slider_pref_vbox is pref_vbox

style mute_all_button is check_button
style mute_all_button_text is check_button_text

style pref_label:
    top_margin gui.pref_spacing
    bottom_margin 4

style pref_label_text:
    yalign 1.0

style pref_vbox:
    xsize 450

style radio_vbox:
    spacing gui.pref_button_spacing

style radio_button:
    properties gui.button_properties("radio_button")

    foreground "gui/preferences/radio_idle.webp"
    selected_foreground "gui/preferences/radio_selected.webp"

style radio_button_text:
    properties gui.text_properties("radio_button")

    xoffset 30

style check_vbox:
    spacing gui.pref_button_spacing

style check_button:
    properties gui.button_properties("check_button")

    foreground "gui/preferences/checkbox_idle.webp"
    selected_foreground "gui/preferences/checkbox_selected.webp"

style check_button_text:
    properties gui.text_properties("check_button")

    xoffset 30

style slider_slider:
    xsize 700
    
    # Новое оформление:
    left_bar "gui/preferences/slider_fill.webp"
    right_bar "gui/preferences/slider_track.webp"
    thumb "gui/preferences/slider_thumb.webp"

style slider_button:
    properties gui.button_properties("slider_button")
    yalign 0.5
    left_margin 20

style slider_button_text:
    properties gui.text_properties("slider_button")

style slider_vbox:
    xsize 900


## Экран истории ###############################################################
##
## Этот экран показывает игроку историю диалогов. Хотя в этом экране нет ничего
## особенного, он имеет доступ к истории диалогов, хранимом в _history_list.
##
## https://www.renpy.org/doc/html/history.html

init python:
    def stamp_dialogue(entry):
        entry.story_day = calendar_elapsed_days()+1 if getattr(renpy.store,"game_calendar",None) else 1

    config.history_callbacks.append(stamp_dialogue)

    def journal_groups(entries):
        result = {}
        for entry in entries:
            day = getattr(entry,"story_day",1)
            result.setdefault((day-1)//7,{}).setdefault(day,[]).append(entry)
        return result

screen history():

    tag menu

    ## Избегайте предсказывания этого экрана, так как он может быть очень
    ## массивным.
    predict False

    default week_open = (getattr(_history_list[-1],"story_day",1)-1)//7 if _history_list else 0
    default day_open = getattr(_history_list[-1],"story_day",1) if _history_list else 1
    $ groups = journal_groups(_history_list)
    default position = ui.adjustment()
    use game_menu(_("История"), scroll="info"):
        use menu_reading_area(0, position):
            for week, days in reversed(list(groups.items())):
                $ week_label = renpy.translate_string(_("Неделя {}")).format(week + 1)
                textbutton (("−   " if week_open == week else "+   ") + week_label):
                    id ("journal_week_%d" % week)
                    style "modal_primary_button"
                    xsize 1600
                    selected week_open == week
                    action SetScreenVariable("week_open", None if week_open == week else week)
                if week_open == week:
                    for day, entries in reversed(list(days.items())):
                        $ day_label = renpy.translate_string(_("День {}")).format(day)
                        textbutton "{}   {}   ·   {}".format("−" if day_open == day else "+", day_label, len(entries)):
                            id ("journal_day_%d" % day)
                            style "modal_action_button"
                            xsize 1510
                            xalign 1.0
                            selected day_open == day
                            action SetScreenVariable("day_open", None if day_open == day else day)
                        if day_open == day:
                            vbox:
                                spacing 10
                                xalign 1.0
                                for h in entries:
                                    frame:
                                        background Solid("#201532")
                                        padding (26, 20)
                                        xsize 1510
                                        hbox:
                                            spacing 22
                                            vbox:
                                                xsize 325
                                                if h.who:
                                                    text renpy.filter_text_tags(h.who, allow=gui.history_allow_tags) size 34 bold True color "#FFD584" xmaximum 325 substitute False
                                                else:
                                                    null height 1
                                            text renpy.filter_text_tags(h.what, allow=gui.history_allow_tags) size 34 color "#FFF7EB" xmaximum 1100 substitute False
                                null height 22
            if not _history_list:
                text _("История диалогов пуста.") size 38 color "#FFF1D3"


## Это определяет, какие теги могут отображаться на экране истории.

define gui.history_allow_tags = { "alt", "noalt", "rt", "rb", "art" }


style history_window is empty

style history_name is gui_label
style history_name_text is gui_label_text
style history_text is gui_text

style history_label is gui_label
style history_label_text is gui_label_text

style history_window:
    xfill True
    ysize gui.history_height

style history_name:
    xpos gui.history_name_xpos
    xanchor gui.history_name_xalign
    ypos gui.history_name_ypos
    xsize gui.history_name_width

style history_name_text:
    min_width gui.history_name_width
    textalign gui.history_name_xalign

style history_text:
    xpos gui.history_text_xpos
    ypos gui.history_text_ypos
    xanchor gui.history_text_xalign
    xsize gui.history_text_width
    min_width gui.history_text_width
    textalign gui.history_text_xalign
    layout ("subtitle" if gui.history_text_xalign else "tex")

style history_label:
    xfill True

style history_label_text:
    xalign 0.5


## Экран помощи ################################################################
##
## Экран, дающий информацию о клавишах управления. Он использует другие экраны
## (keyboard_help, mouse_help, и gamepad_help), чтобы показывать актуальную
## помощь.

screen help():

    tag menu

    default device = "touch" if renpy.variant("touch") else "keyboard"
    default position = ui.adjustment()
    use game_menu(_("Помощь"), scroll="info"):
        style_prefix "help"
        hbox:
            spacing 18
            for key, title in (("touch", _("Касания")), ("keyboard", _("Клавиатура")), ("mouse", _("Мышь")), ("gamepad", _("Геймпад"))):
                if (key != "gamepad" or GamepadExists()) and (key != "touch" or renpy.variant("touch")):
                    textbutton title:
                        id ("help_" + key)
                        style "modal_button"
                        xysize (390, 118)
                        selected device == key
                        action [SetScreenVariable("device", key), Function(position.change, 0)]
        use menu_reading_area(154, position):
            style_prefix "help"
            if device == "keyboard":
                use keyboard_help
            elif device == "mouse":
                use mouse_help
            elif device == "gamepad":
                use gamepad_help
            else:
                hbox:
                    label _("Касание")
                    text _("Коснись экрана, чтобы продолжить диалог. Для выбора ответа нажми на него.")
                hbox:
                    label _("Прокрутка")
                    text _("Проведи пальцем вверх или вниз по списку.")
                hbox:
                    label _("Кузница")
                    text _("Нажми на название редкости, чтобы раскрыть список предметов. Ударь по метке, когда кольцо станет зелёным.")
                hbox:
                    label _("Алхимия")
                    text _("Повтори знак по образцу. Веди пальцем по точкам или касайся их по очереди.")


screen keyboard_help():

    hbox:
        label _("Enter")
        text _("Прохождение диалогов, активация интерфейса.")

    hbox:
        label _("Пробел")
        text _("Прохождение диалогов без возможности делать выбор.")

    hbox:
        label _("Стрелки")
        text _("Навигация по интерфейсу.")

    hbox:
        label _("Esc")
        text _("Вход в игровое меню.")

    hbox:
        label _("Ctrl")
        text _("Пропускает диалоги, пока зажат.")

    hbox:
        label _("Tab")
        text _("Включает режим пропуска.")

    hbox:
        label _("Page Up")
        text _("Откат назад по сюжету игры.")

    hbox:
        label _("Page Down")
        text _("Откатывает предыдущее действие вперёд.")

    hbox:
        label "H"
        text _("Скрывает интерфейс пользователя.")

    hbox:
        label "S"
        text _("Делает снимок экрана.")

    hbox:
        label "V"
        text _("Включает поддерживаемый {a=https://www.renpy.org/l/voicing}синтезатор речи{/a}.")

    hbox:
        label "Shift+A"
        text _("Открывает меню специальных возможностей.")


screen mouse_help():

    hbox:
        label _("Левый клик")
        text _("Прохождение диалогов, активация интерфейса.")

    hbox:
        label _("Клик колёсиком")
        text _("Скрывает интерфейс пользователя.")

    hbox:
        label _("Правый клик")
        text _("Вход в игровое меню.")

    hbox:
        label _("Колёсико вверх")
        text _("Откат назад по сюжету игры.")

    hbox:
        label _("Колёсико вниз")
        text _("Откатывает предыдущее действие вперёд.")


screen gamepad_help():

    hbox:
        label _("Правый триггер\nA/Нижняя кнопка")
        text _("Прохождение диалогов, активация интерфейса.")

    hbox:
        label _("Левый Триггер\nЛевый Бампер")
        text _("Откат назад по сюжету игры.")

    hbox:
        label _("Правый бампер")
        text _("Откатывает предыдущее действие вперёд.")

    hbox:
        label _("Крестовина, Стики")
        text _("Навигация по интерфейсу.")

    hbox:
        label _("Старт, Гид, B/Правая кнопка")
        text _("Вход в игровое меню.")

    hbox:
        label _("Y/Верхняя кнопка")
        text _("Скрывает интерфейс пользователя.")

    textbutton _("Калибровка") action GamepadCalibrate()


style help_button is modal_action_button
style help_button_text is modal_action_button_text
style help_label is gui_label:
    xsize 480
    right_padding 42

style help_label_text is gui_label_text:
    size 40
    color "#FFD58B"
    xmaximum 430

style help_text is gui_text:
    size 40
    color "#FFF1DA"
    xmaximum 1100
    line_spacing 4


################################################################################
## Дополнительные экраны
################################################################################


## Экран подтверждения #########################################################
##
## Экран подтверждения вызывается, когда Ren'Py хочет спросить у игрока вопрос
## Да или Нет.
##
## https://www.renpy.org/doc/html/screen_special.html#confirm


screen confirm(message, yes_action, no_action):

    ## Блокируем остальные экраны.
    modal True

    zorder 400

    style_prefix "confirm"

    ## Стандартное затемнение фона.
    add "gui/overlay/confirm.png"

    ## Панель подтверждения по центру экрана.
    fixed:
        xalign 0.5
        yalign 0.5
        xsize 1200
        ysize 620

        add Frame(Transform(dialogue_choice_art + "choice_panel_bg.webp", xysize=(750, 565)), 84, 104):
            xysize (1200, 620)

        viewport:
            pos (75, 90)
            xysize (1050, 320)
            mousewheel True
            draggable True
            window:
                background None
                padding (0, 0)
                xsize 1050
                yminimum 320
                yfill False
                text _(message):
                    id "confirm_message"
                    style "confirm_prompt_text"
                    xfill True
                    yalign 0.5
                    size 38
                    color "#FFFFFF"
                    slow False

        ## Кнопка "Да".
        button:
            style "choice_button"
            xpos 131
            ypos 436
            xsize 424
            ysize 140
            padding (0, 0)
            action yes_action

            text _("Да"):
                xalign 0.5
                yalign 0.5
                size 48
                color "#FFFFFF"

        ## Кнопка "Нет".
        button:
            style "academy_secondary"
            xpos 644
            ypos 436
            xsize 424
            ysize 140
            padding (0, 0)
            action no_action

            text _("Нет"):
                xalign 0.5
                yalign 0.5
                size 48
                color "#FFFFFF"

    ## Правый клик и Esc = "Нет".
    key "game_menu" action no_action


style confirm_frame is gui_frame
style confirm_prompt is gui_prompt
style confirm_prompt_text is gui_prompt_text
style confirm_button is gui_medium_button
style confirm_button_text is gui_medium_button_text


style confirm_frame:
    background Frame([ "gui/confirm_frame.png", "gui/frame.webp"], gui.confirm_frame_borders, tile=gui.frame_tile)
    padding gui.confirm_frame_borders.padding
    xalign .5
    yalign .5

style confirm_prompt_text:
    textalign 0.5
    layout "subtitle"

style confirm_button:
    properties gui.button_properties("confirm_button")

style confirm_button_text:
    properties gui.text_properties("confirm_button")


## Экран индикатора пропуска ###################################################
##
## Экран индикатора пропуска появляется для того, чтобы показать, что идёт
## пропуск.
##
## https://www.renpy.org/doc/html/screen_special.html#skip-indicator

screen skip_indicator():

    zorder 100
    style_prefix "skip"

    frame:

        hbox:
            spacing 12

            text _("Пропускаю")

            text "▸" at delayed_blink(0.0, 1.0) style "skip_triangle"
            text "▸" at delayed_blink(0.2, 1.0) style "skip_triangle"
            text "▸" at delayed_blink(0.4, 1.0) style "skip_triangle"


## Эта трансформация используется, чтобы мигать стрелками одна за другой.
transform delayed_blink(delay, cycle):
    alpha .5

    pause delay

    block:
        linear .2 alpha 1.0
        pause .2
        linear .2 alpha 0.5
        pause (cycle - .4)
        repeat


style skip_frame is empty
style skip_text is gui_text
style skip_triangle is skip_text

style skip_frame:
    ypos gui.skip_ypos
    background Frame("gui/skip.webp", gui.skip_frame_borders, tile=gui.frame_tile)
    padding gui.skip_frame_borders.padding

style skip_text:
    size gui.notify_text_size

style skip_triangle:
    ## Нам надо использовать шрифт, имеющий в себе символ U+25B8 (стрелку выше).
    font "DejaVuSans.ttf"


## Экран уведомлений ###########################################################
##
## Экран уведомлений используется, чтобы показать игроку оповещение. (Например,
## когда игра автосохранилась, или был сделан скриншот)
##
## https://www.renpy.org/doc/html/screen_special.html#notify-screen

init python:
    def _show_next_notification():
        renpy.hide_screen("notify", immediately=True)
        pending = renpy.session.get("udaa_pending_notifications")
        while pending:
            message = pending.pop(0)
            if isinstance(message, tuple):
                achievement_id, rank = message
                if achievement_rank(achievement_id) < rank:
                    continue
                renpy.show_screen("notify", message)
                renpy.restart_interaction()
            else:
                renpy.display_notify(renpy.translate_string(message))
            return
        renpy.restart_interaction()

    def _queue_notification(message):
        # Pending messages belong to the running UI, not to the save.
        renpy.session.setdefault("udaa_pending_notifications", []).append(message)
        if renpy.get_screen("notify") is None:
            _show_next_notification()

    def _clear_notifications():
        renpy.session.pop("udaa_pending_notifications", None)
        renpy.hide_screen("notify", immediately=True)

    config.notify = _queue_notification
    config.start_callbacks.append(_clear_notifications)
    config.after_load_callbacks.append(_clear_notifications)

screen notify(message):

    zorder 160
    style_prefix "notify"

    $ focus_owner = tutorial_focus_misses[0]
    if focus_owner and tutorial_focus_misses[1] >= 2 and renpy.get_screen(focus_owner[0]) and renpy.get_widget(focus_owner[0], "tutorial_spotlight_message"):
        # Keep the notification queued until the guided target is clear.
        null
    elif isinstance(message, tuple):
        if squad_battle is None and achievement_rank(message[0]) >= message[1]:
            use achievement_toast(*message)
            timer 3.2 action Function(_show_next_notification, _update_screens=False) modal False
        elif squad_battle is None:
            timer 0.01 action Function(_show_next_notification, _update_screens=False) modal False
    else:
        if message == renpy.translate_string(hunger_notification):
            if satiety_value() < satiety_hungry:
                use hunger_toast
        else:
            frame at notify_appear:
                xalign 0.5
                ypos 190
                xmaximum (config.screen_width * 3 // 4)
                text "[message!q]" xalign 0.5 text_align 0.5

        timer 3.75 action Function(_show_next_notification, _update_screens=False) modal False


transform notify_appear:
    alpha 0.0
    linear .25 alpha 1.0
    pause 3.0
    linear .5 alpha 0.0


style notify_frame is empty
style notify_text is gui_text

style notify_frame:
    background Solid("#21152BF5")
    padding (28, 12)

style notify_text:
    properties gui.text_properties("notify")
    color "#FFF1C1"


## Экран NVL ###################################################################
##
## Этот экран используется в диалогах и меню режима NVL.
##
## https://www.renpy.org/doc/html/screen_special.html#nvl


screen nvl(dialogue, items=None):

    window:
        style "nvl_window"

        has vbox:
            spacing gui.nvl_spacing

        ## Показывает диалог или в vpgrid, или в vbox.
        if gui.nvl_height:

            vpgrid:
                cols 1
                yinitial 1.0

                use nvl_dialogue(dialogue)

        else:

            use nvl_dialogue(dialogue)

        ## Показывает меню, если есть. Меню может показываться некорректно, если
        ## config.narrator_menu установлено на True.
        for i in items:

            textbutton i.caption:
                action i.action
                style "nvl_button"

    add SideImage() xalign 0.0 yalign 1.0


screen nvl_dialogue(dialogue):

    for d in dialogue:

        window:
            id d.window_id

            fixed:
                yfit gui.nvl_height is None

                if d.who is not None:

                    text d.who:
                        id d.who_id

                text d.what:
                    id d.what_id


## Это контролирует максимальное число строк NVL, могущих показываться за раз.
define config.nvl_list_length = gui.nvl_list_length

style nvl_window is default
style nvl_entry is default

style nvl_label is say_label
style nvl_dialogue is say_dialogue

style nvl_button is button
style nvl_button_text is button_text

style nvl_window:
    xfill True
    yfill True

    background "gui/nvl.webp"
    padding gui.nvl_borders.padding

style nvl_entry:
    xfill True
    ysize gui.nvl_height

style nvl_label:
    xpos gui.nvl_name_xpos
    xanchor gui.nvl_name_xalign
    ypos gui.nvl_name_ypos
    yanchor 0.0
    xsize gui.nvl_name_width
    min_width gui.nvl_name_width
    textalign gui.nvl_name_xalign

style nvl_dialogue:
    xpos gui.nvl_text_xpos
    xanchor gui.nvl_text_xalign
    ypos gui.nvl_text_ypos
    xsize gui.nvl_text_width
    min_width gui.nvl_text_width
    textalign gui.nvl_text_xalign
    layout ("subtitle" if gui.nvl_text_xalign else "tex")

style nvl_thought:
    xpos gui.nvl_thought_xpos
    xanchor gui.nvl_thought_xalign
    ypos gui.nvl_thought_ypos
    xsize gui.nvl_thought_width
    min_width gui.nvl_thought_width
    textalign gui.nvl_thought_xalign
    layout ("subtitle" if gui.nvl_text_xalign else "tex")

style nvl_button:
    properties gui.button_properties("nvl_button")
    xpos gui.nvl_button_xpos
    xanchor gui.nvl_button_xalign

style nvl_button_text:
    properties gui.text_properties("nvl_button")


## Пузырьковый экран ###########################################################
##
## Экран пузырьков используется для отображения диалога игроку при использовании
## речевых пузырьков. Экран пузырьков принимает те же параметры, что и экран
## say, должен создать отображаемый объект с id "what", и может создавать
## отображаемые объекты с id "namebox", "who" и "window".
##
## https://www.renpy.org/doc/html/bubble.html#bubble-screen

screen bubble(who, what):
    style_prefix "bubble"

    window:
        id "window"

        if who is not None:

            window:
                id "namebox"
                style "bubble_namebox"

                text who:
                    id "who"

        text what:
            id "what"

        default ctc = None
        showif ctc:
            add ctc

style bubble_window is empty
style bubble_namebox is empty
style bubble_who is default
style bubble_what is default

style bubble_window:
    xpadding 30
    top_padding 5
    bottom_padding 5

style bubble_namebox:
    xalign 0.5

style bubble_who:
    xalign 0.5
    textalign 0.5
    color "#000"

style bubble_what:
    align (0.5, 0.5)
    text_align 0.5
    layout "subtitle"
    color "#000"

define bubble.frame = Frame("gui/bubble.webp", 55, 55, 55, 95)
define bubble.thoughtframe = Frame("gui/thoughtbubble.webp", 55, 55, 55, 55)

define bubble.properties = {
    "bottom_left" : {
        "window_background" : Transform(bubble.frame, xzoom=1, yzoom=1),
        "window_bottom_padding" : 27,
    },

    "bottom_right" : {
        "window_background" : Transform(bubble.frame, xzoom=-1, yzoom=1),
        "window_bottom_padding" : 27,
    },

    "top_left" : {
        "window_background" : Transform(bubble.frame, xzoom=1, yzoom=-1),
        "window_top_padding" : 27,
    },

    "top_right" : {
        "window_background" : Transform(bubble.frame, xzoom=-1, yzoom=-1),
        "window_top_padding" : 27,
    },

    "thought" : {
        "window_background" : bubble.thoughtframe,
    }
}

define bubble.expand_area = {
    "bottom_left" : (0, 0, 0, 22),
    "bottom_right" : (0, 0, 0, 22),
    "top_left" : (0, 22, 0, 0),
    "top_right" : (0, 22, 0, 0),
    "thought" : (0, 0, 0, 0),
}



################################################################################
## Мобильные варианты
################################################################################

style pref_vbox:
    variant "medium"
    xsize 900

## Раз мышь может не использоваться, мы заменили быстрое меню версией,
## использующей меньше кнопок, но больших по размеру, чтобы их было легче
## касаться.
init python:
    def touch_quick_available():
        if not quick_menu or momo_morning_stage or guild_gate_tutorial or kitchen_open:
            return False
        if battle_screen_visible() or squad_battle is not None or renpy.get_screen("say"):
            return False
        # A modal can be below the overlay in z-order.
        for tag in renpy.get_showing_tags("screens", sort=True):
            active = renpy.get_screen(tag)
            if active and active.modal:
                return False
        return True

screen quick_menu():
    variant "touch"
    zorder 100
    if touch_quick_available():
        hbox:
            style "quick_menu"
            spacing 22
            for icon, title, command in (("back", _("Назад"), Rollback()), ("auto", _("Авто"), Preference("auto-forward", "toggle")), ("options", _("Меню"), ShowMenu())):
                button:
                    id ("touch_quick_" + icon)
                    style "academy_square"
                    xysize (148, 148)
                    padding (6, 6)
                    action command
                    alt title
                    vbox:
                        align (.5, .5)
                        add Transform("images/ui/dialogue/" + icon + ".webp", xysize=(84,84), fit="contain") xalign .5
                        text title size 28 color "#FFF1D3" xalign .5
        use dialogue_skip_button()


style window:
    variant "small"
    background "gui/phone/textbox.webp"

style nvl_window:
    variant "small"
    background "gui/phone/nvl.webp"

style main_menu_frame:
    variant "small"
    background "gui/phone/overlay/main_menu.webp"

style game_menu_navigation_frame:
    variant "small"
    xsize 680

style game_menu_content_frame:
    variant "small"
    top_margin 0

style game_menu_viewport:
    variant "small"
    xsize 1740

style pref_vbox:
    variant "small"
    xsize 800

style bar:
    variant "small"
    ysize gui.bar_size
    left_bar Frame("gui/bar/left.webp", gui.bar_borders, tile=gui.bar_tile)
    right_bar Frame("gui/bar/right.webp", gui.bar_borders, tile=gui.bar_tile)

style vbar:
    variant "small"
    xsize gui.bar_size
    top_bar Frame("gui/bar/top.webp", gui.vbar_borders, tile=gui.bar_tile)
    bottom_bar Frame("gui/bar/bottom.webp", gui.vbar_borders, tile=gui.bar_tile)

style scrollbar:
    variant "small"
    ysize gui.scrollbar_size
    base_bar Frame("gui/scrollbar/horizontal_[prefix_]bar.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/scrollbar/horizontal_[prefix_]thumb.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)

style vscrollbar:
    variant "small"
    xsize gui.scrollbar_size
    base_bar Frame("gui/scrollbar/vertical_[prefix_]bar.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/scrollbar/vertical_[prefix_]thumb.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)

style slider:
    variant "small"
    ysize gui.slider_size
    base_bar Frame("gui/phone/slider/horizontal_[prefix_]bar.png", gui.slider_borders, tile=gui.slider_tile)
    thumb "gui/phone/slider/horizontal_[prefix_]thumb.png"

style vslider:
    variant "small"
    xsize gui.slider_size
    base_bar Frame("gui/phone/slider/vertical_[prefix_]bar.png", gui.vslider_borders, tile=gui.slider_tile)
    thumb "gui/phone/slider/vertical_[prefix_]thumb.png"

style slider_vbox:
    variant "small"
    xsize None

style slider_slider:
    variant "small"
    xsize 1200

# Только Android: собственные стили плеера больше нигде не используются.
style menu_music_button:
    variant "android"
    xysize (180, 180)
    idle_background Transform("gui/file_slots/page_button_idle.webp", xysize=(180, 180))
    hover_background Transform("gui/file_slots/page_button_hover.webp", xysize=(180, 180))
    insensitive_background Transform("gui/file_slots/page_button_insensitive.webp", xysize=(180, 180))

style menu_music_seek:
    variant "android"
    xysize (576, 56)
    left_bar Solid("#88187a", ysize=56)
    right_bar Solid("#351331", ysize=56)
    thumb Transform("gui/preferences/slider_thumb.webp", xysize=(56, 56))

# Полоса и диапазон движения получают одну ширину; PNG на ПК не меняются.
style slider_slider:
    variant "android"
    xsize (1200 if renpy.variant("small") else 700)
    ysize 70
    left_bar Transform("gui/preferences/slider_fill.webp", xysize=(1200 if renpy.variant("small") else 700, 70))
    right_bar Transform("gui/preferences/slider_track.webp", xysize=(1200 if renpy.variant("small") else 700, 70))
    thumb Transform("gui/preferences/slider_thumb.webp", xysize=(70, 70))
    bar_resizing False
    thumb_offset 0
    thumb_align 0.5
