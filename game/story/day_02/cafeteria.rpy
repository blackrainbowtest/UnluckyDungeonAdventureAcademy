define day_02_aurelia = Character(_("Аурелия Фоксблейд"), image="aurelia")

default day_02_aurelia_talked = False
default aurelia_cafeteria_followup_seen = False

init python:
    def academy_aurelia_at_table():
        return ((day_01_completed and calendar_elapsed_days() >= 1 and game_calendar["hour"] == 10)
                or (academy_first_school_day() and academy_lunch_is_open())
                or (day_01_completed and calendar_elapsed_days() >= 1
                    and character_current_room("aurelia") == "dining_hall"))

label day_02_first_cafeteria:
    $ momo_morning_stage = "cafeteria_lunch"
    show day01_nyra_sprite curious at nyra_courtyard_position
    show day01_momo_sprite presenting at day01_partner_position
    window auto
    day01_momo "Смотри, в меню сверху стандартный студенческий обед. Каждая студентка может взять его бесплатно один раз в день, на большой перемене с двенадцати до двух."
    day01_momo "Нажми «Купить обед», а у самой верхней строки выбери бесплатную порцию."
    jump academy_location

label day_02_return_to_lesson:
    $ momo_morning_stage = "monsters_lesson"
    jump academy_location

label academy_first_cafeteria_lunch:
    window hide
    call screen academy_shop(cafeteria=True, guided_lunch=True)
    if _return and quest_status("momo_first_cafeteria") == "ready":
        $ quest_complete_story("momo_first_cafeteria")
        $ quest_begin_story("academy_story_monsters")
        $ momo_morning_stage = "monsters_route"
        show day01_nyra_sprite smile at nyra_courtyard_position
        show day01_momo_sprite happy at day01_partner_position
        window auto
        day01_momo "Получилось! Держи обед в сумке, если сейчас не голодна. Перед монстроведением вернёмся в класс."
    jump academy_location

label academy_cafeteria_buy:
    window hide
    call screen academy_shop(cafeteria=True)
    jump academy_location

label academy_cafeteria_sit:
    show day01_nyra_sprite neutral at nyra_courtyard_position
    if academy_aurelia_at_table() and not day_02_aurelia_met:
        hide aurelia_seated
        show day01_momo_sprite curious at day01_partner_position
        show aurelia_dormitory_sprite greeting at aurelia_cafeteria_position
        window auto
        "Девушка за столом убрала белый плащ со свободного стула и подвинулась." id academy_cafeteria_sit_aeab9b8a
        day_02_aurelia "Вы ищете место? Садитесь к нам. Ой… ко мне. Я забыла, что сегодня обедаю одна." id academy_cafeteria_sit_31a3be7e
        day01_momo "Найра, знакомься. Это Святая Аурелия." id academy_cafeteria_sit_4d922482
        show aurelia_dormitory_sprite warm_smile
        day_02_aurelia "Просто Аурелия, пожалуйста. А то я сейчас разолью чай, и будет неловко за титул." id academy_cafeteria_sit_74cfc06c
        nyra "Если что, мы скажем, что это был обряд." id academy_cafeteria_sit_3da24eb8
        "Аурелия смущённо улыбнулась и поставила чашку подальше от края." id academy_cafeteria_sit_7ba573aa
        $ character_change_friendship("aurelia", "introduction", 15)
        $ day_02_aurelia_met = True
        hide day01_momo_sprite
        hide aurelia_dormitory_sprite

label academy_cafeteria_table:
    if academy_aurelia_at_table() and renpy.loadable(aurelia_cafeteria_seated_art):
        show expression Transform(aurelia_cafeteria_seated_art, xysize=(config.screen_width, config.screen_height)) as aurelia_seated
    else:
        hide aurelia_seated
    window hide
    call screen academy_cafeteria_table
    if _return == "talk" and academy_aurelia_at_table():
        hide aurelia_seated
        show screen character_relationship("aurelia")
        show aurelia_dormitory_sprite neutral at aurelia_cafeteria_position
        if character_visit_is_busy("aurelia"):
            call character_visit_busy("aurelia") from aurelia_after_busy_lunch
            hide aurelia_dormitory_sprite
            hide screen character_relationship
            jump academy_cafeteria_table
        call aurelia_holy_arrival from academy_after_aurelia_holy_arrival
        $ character_change_friendship("aurelia", "talk", 5)
        call academy_cafeteria_talk from academy_cafeteria_after_talk
        hide aurelia_dormitory_sprite
        hide screen character_relationship
        $ calendar_advance_hour()
    elif _return in ("profile", "gift") and academy_aurelia_at_table():
        if _return == "profile":
            call character_visit_profile("aurelia") from aurelia_after_lunch_profile
        if _return == "gift":
            show screen character_relationship("aurelia")
            call character_offer_food("aurelia") from academy_cafeteria_after_food_gift
            hide screen character_relationship
            if _return is not None:
                $ calendar_advance_hour()
    elif _return == "snack" and academy_lunch_is_open():
        call screen academy_cafeteria_food
        if _return and inventory_consume_food(_return):
            $ calendar_advance_hour()
            $ renpy.notify(renpy.translate_string(_("Еда употреблена.")))
    elif _return == "wait":
        jump academy_cafeteria_wait
    else:
        if academy_aurelia_at_table():
            $ character_visit_farewell("aurelia")
        jump academy_location

    if academy_lunch_is_open() or academy_aurelia_at_table():
        jump academy_cafeteria_table
    jump academy_location

label academy_cafeteria_talk:
    window auto
    if not day_02_aurelia_talked:
        day_02_aurelia "Как прошёл твой первый урок? Я в первый день держала карту боком и думала, что вход нарисовали на стене."
        nyra "Я боялась перепутать развилки. Оказалось, если найти метку на стене, дальше проще."
        day_02_aurelia "Хорошая мысль. Я бы ещё отмечала путь обратно, пока он свеж в памяти. Если захочешь потренироваться с картой, садись рядом."
        $ day_02_aurelia_talked = True
    elif not aurelia_cafeteria_followup_seen:
        day_02_aurelia "Ты уже решила, куда пойдёшь после занятий? Я обычно остаюсь здесь допить чай, пока в коридоре не станет тише."
        nyra "Посмотрю, хватит ли у меня сил заглянуть на тренировочную площадку."
        $ aurelia_cafeteria_followup_seen = True
    call aurelia_holy_topics from academy_after_aurelia_holy_topics
    return

label academy_cafeteria_wait:
    if academy_lunch_is_open():
        call academy_time_skip(calendar_set_hour, academy_lesson_hours[2][0]) from academy_after_cafeteria_wait
    jump academy_location
