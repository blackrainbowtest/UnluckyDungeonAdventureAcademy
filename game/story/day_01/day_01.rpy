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
    window hide
    hide screen hud
    scene black
    with Fade(1.0, 0.25, 0.0)

    $ day_01_completed = True
    $ game_calendar.update(day=2, month=1, time_of_day="morning")
    jump day_01_morning

label day_01_morning:
    scene day01_bg_nyra_room_day
    with dissolve

    call screen hud
    jump day_01_morning
