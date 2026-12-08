default player_contacts = {}
default day_01_completed = False

define day01_unknown_student = Character("Незнакомка")
define day01_director = Character("Директор")
define day01_momo = Character("Момо")
define day01_tv_presenter = Character("Телеведущий")
define day01_commercial = Character("Реклама")
define day01_momo_message = Character("Момо (сообщение)")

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

# Kept as a return point for saves already in the old free-roaming morning.
label day_01_morning:
    scene day01_bg_nyra_room_day
    with dissolve

    call screen hud(location_title=_("Комната Найры"))
    jump day_01_morning
