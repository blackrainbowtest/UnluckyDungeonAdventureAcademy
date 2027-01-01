default day_01_completed = False

label day_01_start:
    show screen hud(story_mode=True)
    jump day_01_arrival

label day_01_end:
    $ exit_scene_sprites()
    window hide
    hide screen hud
    scene black
    with Fade(1.0, 0.25, 0.0)

    $ day_01_completed = True
    $ calendar_sleep_until(2, 1)
    jump day_02_morning
