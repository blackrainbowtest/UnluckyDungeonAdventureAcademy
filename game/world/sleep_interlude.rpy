# Presentation only. The caller owns the clock, recovery and the dawn cue.
label nyra_sleep_scene(nap):
    window hide None
    $ place_sound("bed")
    if not renpy.is_skipping():
        call screen nyra_sleep_panel(nap)
    return

transform nyra_sleep_camera(duration):
    align (0.5, 0.5)
    zoom 1.14
    blur 7
    xoffset 85
    ease duration xoffset -85

transform nyra_sleep_light(duration):
    alpha 0.0
    pause (duration * .45)
    ease (duration * .34) alpha 1.0

transform nyra_sleep_pose(duration):
    "images/cg/sleep/awake.webp"
    pause .53
    "images/cg/sleep/asleep.webp"
    pause (duration - 1.85)
    "images/cg/sleep/awake.webp"
    pause .36
    "images/cg/sleep/asleep.webp"
    pause .15
    "images/cg/sleep/awake.webp"

transform nyra_sleep_closeup(duration, warm):
    align (.29, .57)
    xysize (2560, 1440)
    parallel:
        zoom 1.06
        ease (duration * .7) zoom 1.15
        ease (duration * .3) zoom 1.08
    parallel:
        yoffset -16
        easein .48 yoffset 10
        block:
            ease 1.23 yoffset -3
            ease 1.55 yoffset 10
            repeat
    parallel:
        matrixcolor TintMatrix("#ffffff")
        ease (duration * .4) matrixcolor TintMatrix("#989ada")
        ease (duration * .38) matrixcolor TintMatrix("#ffffff") * BrightnessMatrix(.12 if warm else .0)

transform nyra_sleep_dust(delay, drift):
    alpha 0.0
    pause delay
    block:
        offset (0, 0)
        parallel:
            linear 2.6 xoffset drift yoffset -110
        parallel:
            ease .9 alpha .62
            ease 1.7 alpha 0.0
        repeat

transform nyra_sleep_fade(duration):
    alpha 1.0
    linear .34 alpha 0.0
    pause (duration - .72)
    linear .38 alpha 1.0

screen nyra_sleep_panel(nap):
    modal True
    zorder 1100
    $ duration = 3.6 if nap else 6.4
    $ start = game_calendar["time_of_day"] if nap else "night"
    $ end = _calendar_period_for_hour((game_calendar["hour"] + 1) % 24) if nap else "morning"
    add Solid("#07071a")
    fixed:
        at nyra_sleep_camera(duration)
        add ("images/locations/nyra_room_%s.webp" % start) xysize (2560, 1440)
        if start != end:
            add ("images/locations/nyra_room_%s.webp" % end) xysize (2560, 1440) at nyra_sleep_light(duration)
    add nyra_sleep_pose(duration) at nyra_sleep_closeup(duration, end in ("morning", "day"))
    if end in ("morning", "day"):
        add Solid("#ffb95820") at nyra_sleep_light(duration)
    for i in range(24):
        add Text("•", size=14 + i % 4 * 4, color="#ffe7ad") pos (90 + i * 709 % 2380, 165 + i * 317 % 1230) at nyra_sleep_dust(i * .1, 35 + i * 13 % 80)
    add Solid("#000") at nyra_sleep_fade(duration)
    key "dismiss" action Return()
    key "game_menu" action Return()
    timer duration action Return()
