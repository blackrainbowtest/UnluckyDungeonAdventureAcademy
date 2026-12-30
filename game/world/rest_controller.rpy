label academy_after_breakfast:
label academy_wait_until_noon:
    call academy_time_skip(calendar_set_period, "day") from academy_after_wait_until_noon
    jump academy_location

label academy_room_rest:
    call screen nyra_bed_menu
    if _return == "nap":
        call nyra_sleep_scene(True) from nyra_before_nap
        call academy_time_skip(calendar_advance_hour) from academy_after_room_nap
    elif _return == "sleep":
        jump academy_room_sleep
    jump academy_location

label academy_room_sleep:
    window auto
    menu:
        "Лечь спать до следующего утра?"

        "Спать" if calendar_can_sleep():
            call nyra_sleep_scene(False) from nyra_before_sleep
            call academy_time_skip(calendar_sleep_next_day) from academy_after_room_sleep
        "Остаться в комнате":
            pass
    jump academy_location

label academy_time_skip(advance_time, *args):
    window hide None
    show screen academy_time_cover
    with Dissolve(0.35)
    $ renpy.pause(0.25, modal=False)
    $ advance_time(*args)
    return

screen academy_time_cover():
    modal True
    zorder 1000
    add Solid("#000")

screen nyra_bed_menu(first_night=False):
    modal True
    zorder 150
    $ can_sleep = first_night or calendar_can_sleep()
    $ options = (("sleep", _("Спать"), _("До утра") if can_sleep else _("Доступно с 18:00"), can_sleep),)
    if not first_night:
        $ options = (("nap", _("Вздремнуть"), _("Один час"), True),) + options
    use nyra_player_panel(_("Отдых"), _("Назад"), Return("back"), (1190, 610 if first_night else 810), "bed_close"):
        vbox:
            xalign .5
            ypos 176
            spacing 20
            for cmd, title, hint, enabled in options:
                button:
                    id ("bed_"+cmd)
                    style "modal_action_button"
                    xysize (990, 176)
                    padding (34,18)
                    sensitive enabled
                    action Return(cmd)
                    hbox:
                        spacing 32
                        add ("images/ui/computer/"+cmd+".svg") xysize (118,118) yalign .5 alpha (1. if enabled else .45)
                        vbox:
                            yalign .5
                            spacing 8
                            text title size 46 bold True color ("#FFE3AA" if enabled else "#ADA2B8")
                            text hint size 31 color "#D3C5E7"
            textbutton _("Назад") id "bed_back" style "modal_button" xysize (990,104) action Return("back")

label academy_shower:
    if bus_day>5 and bus_shower_day==calendar_elapsed_days():
        nyra "Сегодня уже освежилась. Пора дать горячей воде шанс дожить до Момо."
        jump academy_location
    call shower_interlude from regular_shower_return
    $ shower_gain = _energy_fill("regular", 2)
    $ outings_since_shower = 0
    if shower_gain:
        $ bus_shower_day = calendar_elapsed_days()
        $ renpy.notify(renpy.translate_string(_("После душа · энергия +{}")).format(shower_gain))
    else:
        $ renpy.notify(_("Найра смыла с себя пыль. Энергия не изменилась."))
    jump academy_location

# Координаты лица и пузыря заданы в общей системе 600 × 610.
# Нос во всех кадрах на (310, 434). Хлопок на 4,2 секунды.
image shower_nyra_expression:
    "images/events/shower/calm.webp"
    pause 1.65
    "images/events/shower/up.webp"
    pause 1.05
    "images/events/shower/curious.webp"
    pause 1.50
    "images/events/shower/calm.webp"
    pause .18
    "images/events/shower/annoyed.webp"

transform shower_room_pan:
    subpixel True
    align (.5, .5) zoom 1.12 xoffset -64
    ease 6.2 xoffset 42 zoom 1.16

transform shower_closeup:
    subpixel True
    # Relative to the scaled 600 × 610 layer, with the nose at (310, 434).
    anchor (0.516667, 0.711475) pos (1300, 922) zoom 2.04
    ease 3.2 xpos 1280 ypos 933 zoom 2.12
    pause 1.0
    easeout .12 ypos 911 zoom 2.06
    ease .55 ypos 935 zoom 2.10
    ease 1.33 ypos 925 zoom 2.12

transform shower_foam_pan:
    subpixel True
    xanchor .5 pos (1380, 831) zoom 1.72
    ease 6.2 xpos 1190 ypos 846

transform shower_soap_bubble:
    subpixel True
    anchor (.5, .5) pos (710, 175) zoom .23
    ease 1.65 pos (400, 175) zoom .32
    ease 1.05 pos (300, 353)
    easein .34 pos (310, 403)
    easeout .14 ypos 393
    easein .14 ypos 403
    ease .88 zoom .36 ypos 400
    linear .08 zoom .52 alpha 0.0

transform shower_splash(dx, dy):
    subpixel True
    anchor (.5, .5) pos (310, 400) alpha 0.0 zoom .06
    pause 4.2
    alpha 1.0
    easeout .28 xoffset dx yoffset dy zoom .015 alpha 0.0

screen shower_cutaway():
    modal True
    zorder 300
    add Solid("#000")
    if not _preferences.transitions:
        add "images/events/nyra_shower.webp" xysize (config.screen_width, config.screen_height)
        timer 3.4 action Return()
    else:
        add "images/locations/dormitory_05_bathroom_day.webp" xysize (2560, 1440) at shower_room_pan
        fixed:
            xysize (600, 610)
            at shower_closeup
            add "shower_nyra_expression"
            add "images/events/shower/bubble.webp" at shower_soap_bubble
            for dx, dy in ((-65, -60), (10, -85), (78, -35), (-82, 24), (52, 45)):
                add "images/events/shower/bubble.webp" at shower_splash(dx, dy)
        add "images/events/shower/foam.webp" at shower_foam_pan
        timer 6.2 action Return()

    textbutton _("Пропустить"):
        style "modal_action_button"
        align (.98, .96)
        action Return()
    key "dismiss" action Return()
    key "game_menu" action Return()

label shower_interlude:
    $ normal_scene_speed()
    play game_fx "audio/sfx/ud_shower.ogg"
    call screen shower_cutaway with Dissolve(.28)
    stop game_fx fadeout .3
    with Dissolve(.32)
    return
