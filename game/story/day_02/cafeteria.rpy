define day_02_aurelia = Character(_("Аурелия Фоксблейд"), image="aurelia")

default day_02_aurelia_met = False
default day_02_aurelia_talked = False

init python:
    def academy_aurelia_at_table():
        return academy_first_school_day() and academy_lunch_is_open()

label academy_cafeteria_buy:
    $ lunch_purchase_feedback = None
    while True:
        call screen academy_cafeteria_shop(lunch_purchase_feedback)
        if not _return:
            jump academy_location
        $ lunch_purchase_feedback = academy_buy_lunch(_return)

label academy_cafeteria_sit:
    if academy_aurelia_at_table() and not day_02_aurelia_met:
        show day01_momo_sprite curious at day01_partner_position
        window auto
        "Девушка за столом убрала белый плащ со свободного стула и подвинулась."
        day_02_aurelia "Вы ищете место? Садитесь к нам. Ой… ко мне. Я забыла, что сегодня обедаю одна."
        day01_momo "Найра, знакомься. Это Святая Аурелия."
        day_02_aurelia "Просто Аурелия, пожалуйста. А то я сейчас разолью чай, и будет неловко за титул."
        nyra "Если что, мы скажем, что это был обряд."
        "Аурелия смущённо улыбнулась и поставила чашку подальше от края."
        $ character_change_friendship("aurelia", "introduction", 15)
        $ day_02_aurelia_met = True
        hide day01_momo_sprite

label academy_cafeteria_table:
    window hide
    call screen academy_cafeteria_table
    if _return == "talk" and academy_aurelia_at_table():
        show screen character_relationship("aurelia")
        $ character_change_friendship("aurelia", "talk", 5)
        call academy_cafeteria_talk from academy_cafeteria_after_talk
        hide screen character_relationship
        $ calendar_advance_hour()
    elif _return in ("profile", "gift") and academy_aurelia_at_table():
        if _return == "profile":
            call screen character_profile("aurelia", in_visit=True)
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
        jump academy_location

    if academy_lunch_is_open():
        jump academy_cafeteria_table
    jump academy_location

label academy_cafeteria_talk:
    window auto
    if not day_02_aurelia_talked:
        day_02_aurelia "Как прошёл твой первый урок? Я в первый день держала карту боком и думала, что вход нарисовали на стене."
        nyra "Я боялась перепутать развилки. Оказалось, если найти метку на стене, дальше проще."
        day_02_aurelia "Хорошая мысль. Я бы ещё отмечала путь обратно, пока он свеж в памяти. Если захочешь потренироваться с картой, садись рядом."
        $ day_02_aurelia_talked = True
    else:
        day_02_aurelia "Ты уже решила, куда пойдёшь после занятий? Я обычно остаюсь здесь допить чай, пока в коридоре не станет тише."
        nyra "Посмотрю, хватит ли у меня сил заглянуть на тренировочную площадку."
    return

label academy_cafeteria_wait:
    if academy_lunch_is_open():
        call academy_time_skip(calendar_set_hour, academy_lesson_hours[2][0]) from academy_after_cafeteria_wait
    jump academy_location
