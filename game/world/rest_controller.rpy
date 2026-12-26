label academy_after_breakfast:
label academy_wait_until_noon:
    call academy_time_skip(calendar_set_period, "day") from academy_after_wait_until_noon
    jump academy_location

label academy_room_rest:
    call screen nyra_bed_menu
    if _return == "nap":
        call academy_time_skip(calendar_advance_hour) from academy_after_room_nap
    elif _return == "sleep":
        jump academy_room_sleep
    jump academy_location

label academy_room_sleep:
    window auto
    menu:
        "Лечь спать до следующего утра?"

        "Спать" if calendar_can_sleep():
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
    $ height = 550 if first_night else 930
    use nyra_player_panel(_("Отдых"), _("Назад"), Return("back"), (920, height), "bed_close"):
        vbox:
            xalign 0.5
            ypos 155
            xsize 700
            spacing 20

            if not first_night:
                textbutton _("Вздремнуть"):
                    id "bed_nap"
                    style "nyra_bed_button"
                    action Return("nap")

            textbutton _("Спать"):
                id "bed_sleep"
                style "nyra_bed_button"
                action Return("sleep")
                sensitive (first_night or calendar_can_sleep())

            if not first_night:
                textbutton _("Действие"):
                    id "bed_action"
                    style "nyra_bed_button"
                    action NullAction()
                    sensitive False

            textbutton _("Назад"):
                id "bed_back"
                style "nyra_bed_button"
                action Return("back")

style nyra_bed_button is modal_action_button:
    xfill True
    ysize (156 if renpy.variant("touch") else 120)

style nyra_bed_button_text is modal_action_button_text:
    insensitive_color "#B6A5BF"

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

screen shower_cutaway():
    modal True
    zorder 300
    add Solid("#000")
    if renpy.loadable("images/events/nyra_shower.webp"):
        add "images/events/nyra_shower.webp" xysize (config.screen_width, config.screen_height) fit "contain"
    timer 3.4 action Return()
    key "dismiss" action Return()

label shower_interlude:
    play game_fx "audio/sfx/ud_shower.ogg"
    call screen shower_cutaway with Dissolve(.28)
    stop game_fx fadeout .3
    with Dissolve(.32)
    return
