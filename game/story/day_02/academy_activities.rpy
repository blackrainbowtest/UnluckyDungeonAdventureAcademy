define academy_instructor = Character(_("Инструктор"), image="instructor")
define academy_merchant = Character(_("Торговец"), image="merchant")

label academy_first_classes:
    scene day01_bg_academy_main_hall
    show day01_nyra_sprite thinking at nyra_courtyard_position
    window auto
    "На первых занятиях Найра изучает карту учебных пещер и отрабатывает сигналы для отступления."
    nyra "Если заблужусь, буду держаться отметок на стенах. Кажется, я запомнила."
    academy_instructor "В пещерах водятся слизни. Запишите их основные характеристики. Ледяная магия наносит им вдвое больше урона."
    $ encyclopedia_learn("slime", "basic")
    $ encyclopedia_learn("slime", "ice")
    "После занятий учеников отправляют на тренировочную площадку за допуском к практике."
    $ training_open_practice()
    if game_calendar["time_of_day"] == "morning":
        $ calendar_set_period("day")
    jump academy_location

label academy_daily_lesson:
    scene day01_bg_academy_main_hall
    window auto
    academy_instructor "Сегодня тренируем ориентирование. Отметьте на карте повороты и ближайший путь к выходу."
    "Найра заканчивает упражнение, сверив свой маршрут с белыми метками на схеме."
    $ academy_finish_daily_lesson()
    jump academy_location

label academy_practice_briefing:
    window auto
    academy_instructor "В учебной пещере две комнаты. Ищи белые метки на стенах: по ним всегда можно вернуться к выходу."
    academy_instructor "Если понадобится отступить, возвращайся с тем, что успела собрать. Добычу, которая не влезет в сумку, оставишь у меня."
    academy_instructor "Ещё одна подсказка про слизней. Молния наносит им втрое больше урона."
    $ encyclopedia_learn("slime", "lightning")
    $ training_permit = True
    "Найра получила допуск в учебное подземелье."
    jump academy_location

label academy_after_breakfast:
    $ calendar_set_period("day")
    jump academy_location

label academy_room_rest:
    call screen nyra_bed_menu
    if _return == "nap":
        $ calendar_advance_hour()
    elif _return == "sleep":
        jump academy_room_sleep
    jump academy_location

label academy_room_sleep:
    window auto
    menu:
        "Лечь спать до следующего утра?"

        "Спать" if calendar_can_sleep():
            scene day01_bg_nyra_room_night
            with fade
            $ calendar_sleep_next_day()
        "Остаться в комнате":
            pass
    jump academy_location

screen nyra_bed_menu():
    modal True
    zorder 150
    key "game_menu" action Return("back")

    add "gui/overlay/confirm.png"

    frame:
        align (0.5, 0.5)
        padding (28, 28)
        background Solid("#21152B")

        vbox:
            xsize 500
            spacing 14

            textbutton _("Вздремнуть"):
                id "bed_nap"
                style "nyra_bed_button"
                action Return("nap")

            textbutton _("Спать"):
                id "bed_sleep"
                style "nyra_bed_button"
                action Return("sleep")
                sensitive calendar_can_sleep()

            textbutton _("Действие"):
                id "bed_action"
                style "nyra_bed_button"
                action NullAction()
                sensitive False

            textbutton _("Назад"):
                id "bed_back"
                style "nyra_bed_button"
                action Return("back")

style nyra_bed_button is academy_activity_button:
    xfill True
    insensitive_background Solid("#31243A")

style nyra_bed_button_text is academy_activity_button_text:
    insensitive_color "#B6A5BF"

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
