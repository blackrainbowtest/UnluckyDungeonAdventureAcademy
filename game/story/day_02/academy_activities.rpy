define academy_instructor = Character(_("Инструктор"), image="instructor")
define academy_merchant = Character(_("Торговец"), image="merchant")

# Keep the former introductory entry point for saves and rollback.
label academy_first_classes:
label academy_daily_lesson:
    $ orientation_slot = academy_classroom_lesson("orientation")
    if not orientation_slot:
        jump academy_location

    $ classroom = location_database["academy_classroom"]
    scene expression location_backdrop(classroom["background"], classroom["name"], fallback=classroom["fallback_background"])
    show expression academy_instructor_art["orientation"] as lesson_instructor at day01_partner_position
    show day01_nyra_sprite thinking at nyra_courtyard_position
    window auto
    if academy_orientation_completed:
        academy_instructor "Снова карта учебной пещеры. Найдите себя по белой метке у развилки и проложите путь к выходу."
        "Найра сверила повороты на карте с отметками и начертила обратный маршрут."
    else:
        academy_instructor "На карте подземелья белые кружки с номерами обозначают метки на стенах. По ним можно понять, где вы находитесь."
        academy_instructor "Представь, что стоишь у развилки. Рядом белая метка, а на карте таких развилок две. Как понять, какая из них твоя?"
        menu (keep_question=True):
            "Сверить номер метки и число проходов с картой.":
                academy_instructor "Верно."
            "Выбрать развилку, которая на карте ближе к выходу.":
                academy_instructor "Близость к выходу сама по себе не подскажет, где ты стоишь."
        academy_instructor "Сверь номер метки и число проходов со схемой. Когда найдёшь свою развилку, отметь от неё повороты до выхода."
        nyra "Сначала найду себя на карте. Потом буду искать дорогу."

    if "training_grounds" not in world_state["unlocked_locations"]:
        academy_instructor "В пещерах водятся слизни. Запишите их основные характеристики. Ледяная магия наносит им вдвое больше урона."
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
    academy_instructor "В учебной пещере держись белых меток. На карте увидишь, где ты сейчас и куда ведут проходы."
    academy_instructor "Если понадобится отступить, возвращайся с тем, что успела собрать. Добычу, которая не влезет в сумку, оставишь у меня."
    academy_instructor "Ещё одна подсказка про слизней. Молния наносит им втрое больше урона."
    $ encyclopedia_learn("slime", "lightning")
    $ training_permit = True
    "Найра получила допуск в учебное подземелье."
    jump academy_location

default academy_trader_intro_seen = False

label academy_trader:
    if not academy_trader_intro_seen:
        window auto
        academy_merchant "Есть зелья, продукты и инструменты. Покажи, что лежит в сумке, и я скажу, что могу выкупить." id academy_trader_94d68ede
        $ academy_trader_intro_seen = True

# Both labels are entry points in older saves.
label academy_trader_menu:
label academy_trader_supplies:
    window hide
    call screen academy_shop
    jump academy_location

label expedition_trader:
    window hide
    call screen academy_shop(expedition=True)
    jump academy_location

label academy_slime_order:
    window auto
    if academy_slime_order_done:
        "Этот заказ уже выполнен."
        jump academy_location
    "Лазарет академии просит принести слизь для занятий по алхимии."
    menu:
        "Сдать слизь: [academy_order_slime] шт. за [academy_order_gold] золота":
            $ order_result = academy_turn_in_slime_order()
            "[order_result!t]"
        "Уйти":
            pass
    jump academy_location


label academy_library_clean:
    window auto
    show day01_nyra_sprite thinking at nyra_courtyard_position
    "Найра протирает полки и раскладывает возвращённые книги по меткам на корешках."
    $ calendar_advance_hour()
    $ quest_event("tidy")
    jump academy_location

label academy_ivar_quests:
    window auto
    show day01_nyra_sprite neutral at nyra_courtyard_position
    show expression academy_instructor_art["orientation"] as lesson_instructor at day01_partner_position
    academy_instructor "Полки в порядке. Теперь можешь заходить в библиотеку сама."
    $ quest_claim("academy_library_dust")
    jump academy_location
