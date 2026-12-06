define academy_instructor = Character(_("Инструктор"))
define academy_merchant = Character(_("Торговец"))

label academy_first_classes:
    scene day01_bg_academy_main_hall
    show day01_nyra_sprite thinking at nyra_courtyard_position
    window auto
    "На первых занятиях Найра изучает карту учебных пещер и отрабатывает сигналы для отступления."
    nyra "Если заблужусь, буду держаться отметок на стенах. Кажется, я запомнила."
    "После занятий учеников отправляют на тренировочную площадку за допуском к практике."
    $ training_open_practice()
    if game_calendar["time_of_day"] == "morning":
        $ game_calendar["time_of_day"] = "day"
    jump academy_location

label academy_practice_briefing:
    window auto
    academy_instructor "В учебной пещере две комнаты. Ищи белые метки на стенах: по ним всегда можно вернуться к выходу."
    academy_instructor "Если понадобится отступить, возвращайся с тем, что успела собрать. Добычу, которая не влезет в сумку, оставишь у меня."
    $ training_permit = True
    "Найра получила допуск в учебное подземелье."
    jump academy_location

label academy_after_breakfast:
    $ game_calendar["time_of_day"] = "day"
    jump academy_location

label academy_room_rest:
    window auto
    $ room_rest_result = room_rest()
    "[room_rest_result!t]"
    jump academy_location

label academy_room_sleep:
    window auto
    menu:
        "Лечь спать до следующего утра?"

        "Спать":
            scene day01_bg_nyra_room_night
            with fade
            $ calendar_sleep_next_day()
        "Остаться в комнате":
            pass
    jump academy_location

label academy_trader:
    window auto
    academy_merchant "Зелья беру из лазарета, а слизь скупаю для занятий по алхимии."
    jump academy_trader_menu

label academy_trader_menu:
    $ slime_in_bag = inventory_count("slime")
    menu:
        "Золото: [inventory['gold']]. Слизь в сумке: [slime_in_bag]."

        "Купить зелье здоровья ([academy_potion_price] золота)":
            $ trade_result = academy_buy_potion()
        "Продать единицу слизи (+[academy_slime_price] золота)":
            $ trade_result = academy_sell_slime()
        "Уйти":
            jump academy_location
    "[trade_result!t]"
    jump academy_trader_menu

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
