label academy_daily_lesson:
    $ orientation_slot = academy_classroom_lesson("orientation")
    if not orientation_slot:
        jump academy_location

    $ classroom = location_database["academy_classroom"]
    scene expression location_backdrop(classroom["background"], classroom["name"], fallback=classroom["fallback_background"])
    show expression academy_instructor_art["orientation"] as lesson_instructor at partner_position
    show nyra thinking at nyra_courtyard_position
    window auto
    if academy_orientation_completed:
        if after_cycle("orientation_exercise",(False,True,True,True)):
            call practice_exchange("orientation") from practice_orientation
        else:
            instructor "Снова карта учебной пещеры. Найдите себя по белой метке у развилки и проложите путь к выходу." id academy_daily_lesson_c46bd8bb
            "Найра сверила повороты на карте с отметками и начертила обратный маршрут."
    else:
        instructor "На карте подземелья белые кружки с номерами обозначают метки на стенах. По ним можно понять, где вы находитесь." id academy_daily_lesson_9fc92983
        instructor "Представь, что стоишь у развилки. Рядом белая метка, а на карте таких развилок две. Как понять, какая из них твоя?" id academy_daily_lesson_6a7cdc80
        $ lesson_flip = renpy.random.choice((False, True))
        menu (keep_question=True, lesson=True, reverse_answers=lesson_flip):
            "Сверить номер метки и число проходов с картой.":
                instructor "Верно." id academy_daily_lesson_94fd5129
            "Выбрать развилку, которая на карте ближе к выходу.":
                instructor "Близость к выходу сама по себе не подскажет, где ты стоишь." id academy_daily_lesson_f8683a9c
        instructor "Сверь номер метки и число проходов со схемой. Когда найдёшь свою развилку, отметь от неё повороты до выхода." id academy_daily_lesson_25d0de3a
        nyra "Сначала найду себя на карте. Потом буду искать дорогу."

    if "training_grounds" not in world_state["unlocked_locations"]:
        instructor "В пещерах водятся слизни. Запишите их основные характеристики. Ледяная магия наносит им вдвое больше урона." id academy_daily_lesson_cad6c334
        $ encyclopedia_learn("slime", "basic")
        $ encyclopedia_learn("slime", "ice")
        "После занятия можно получить допуск к практике на тренировочной площадке."
        $ training_open_practice()

    $ academy_finish_lesson(orientation_slot)
    if momo_morning_stage == "first_lesson":
        $ momo_morning_stage = "magic_lesson"
    jump academy_location

label academy_practice_briefing:
    window auto
    instructor "В учебной пещере держись белых меток. На карте увидишь, где ты сейчас и куда ведут проходы." id academy_practice_briefing_63ff6484
    instructor "Если понадобится отступить, возвращайся с тем, что успела собрать. Добычу, которая не влезет в сумку, оставишь у меня." id academy_practice_briefing_dec869c2
    instructor "Ещё одна подсказка про слизней. Молния наносит им втрое больше урона." id academy_practice_briefing_4803ea22
    $ encyclopedia_learn("slime", "lightning")
    $ training_permit = True
    "Найра получила допуск в учебное подземелье."
    jump academy_location

default academy_trader_intro_seen = False

label academy_trader:
    if not academy_trader_intro_seen:
        window auto
        merchant "Есть зелья, продукты и инструменты. Покажи, что лежит в сумке, и я скажу, что могу выкупить." id academy_trader_94d68ede
        $ academy_trader_intro_seen = True

    window hide
    $ market_refresh_all()
    call screen academy_shop
    jump academy_location

label expedition_trader:
    $ nyra_meet_character("merchant")
    window hide
    $ market_refresh_all()
    call screen academy_shop(expedition=True)
    jump academy_location

label academy_library_clean:
    window auto
    show nyra thinking at nyra_courtyard_position
    "Найра протирает полки и раскладывает возвращённые книги по меткам на корешках."
    $ calendar_advance_hour()
    $ quest_event("tidy")
    jump academy_location

label academy_library_report:
    window auto
    show nyra neutral at nyra_courtyard_position
    show expression academy_instructor_art["orientation"] as lesson_instructor at partner_position
    instructor "Полки в порядке. Теперь можешь заходить в библиотеку сама."
    $ quest_claim("academy_library_dust")
    jump academy_location
