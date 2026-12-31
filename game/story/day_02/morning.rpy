default day_02_breakfast_given = False
default day_02_breakfast_cooked = False
init python:
    def day_02_give_breakfast_ingredients(amount=2):
        global day_02_breakfast_given
        if day_02_breakfast_given:
            return

        # Give enough for the lesson and one more recipe at the shared kitchen.
        inventory_add("bread", amount, allow_overflow=True)
        inventory_add("jam", allow_overflow=True)
        day_02_breakfast_given = True

label day_02_morning:
    $ world_state["current_location"] = "dormitory_5"
    scene day01_bg_nyra_room_day
    show screen hud(story_mode=True)
    show nyra yawning at nyra_courtyard_position
    with dissolve
    window auto

    $ day01_play_sound("audio/sfx/door_knock.ogg")
    "Момо дважды постучала в дверь."
    show momo curious at partner_position
    momo "Найра, вставай! Я заняла нам плиту. Если не придёшь, придётся готовить самой." id day_02_morning_316fac7e
    nyra "Уже утро? Я только на минутку закрыла глаза."
    momo "Это было вчера вечером."
    show nyra surprised
    nyra "Уже встаю! Где тут умыться?" id day_02_morning_ed23333d
    momo "Выходи в коридор. Я у двери, машу тебе полотенцем!" id day_02_morning_03d2f1da
    $ momo_morning_stage = "wash"
    $ momo_morning_mistakes = 0
    $ energy_spend(3)
    $ satiety_notice_hunger()
    $ quest_begin_story("momo_morning_wash")
    hide screen hud
    jump academy_location


label day_02_breakfast_at_counter:
    menu:
        "Открыть кухонный столик":
            window hide
            call screen day_02_breakfast_cooking
            window auto

    if _return != "cook":
        jump day_02_breakfast_at_counter
    $ kitchen_timing_session = KitchenTiming(tutorial=True)
    call kitchen_manual("bread_with_jam", kitchen_timing_session) from first_toast_ready
    if not day_02_cook_breakfast(tutorial=True, quality=_return):
        $ renpy.notify(_("Для завтрака нужно больше 30%. Попробуй ещё раз."))
        jump day_02_breakfast_at_counter
    $ day_02_breakfast_cooked = True

    show nyra happy
    nyra "Вот. Половина варенья на хлебе. Остальное… дай полотенце." id day_02_breakfast_at_counter_a6327632
    "В инвентаре выбери хлеб с вареньем и нажми «Употребить»." id day_02_breakfast_at_counter_d2bed7bd

label day_02_breakfast_eating:
    menu:
        "Открыть инвентарь":
            window hide
            call screen nyra_inventory(tutorial_food="bread_with_jam")
            window auto

    if not _return:
        jump day_02_breakfast_eating

    nyra "Оставь мне кусочек на завтра." id day_02_breakfast_eating_2b2183cf
    momo "Уже спрятала. Если спрошу где, не говори. Бежим!" id day_02_breakfast_eating_9e14a32e

    $ world_state["current_location"] = "academy_courtyard"
    scene day01_bg_academy_main_square
    show nyra neutral at nyra_courtyard_position
    show momo curious at partner_position
    with dissolve
    "На площади уже собирались студенты. Момо махнула Найре, и они вместе пересекли двор."
    momo "Вон главный корпус. Держись рядом, пока я не свернула за второй порцией варенья."

    $ world_state["current_location"] = "academy_hall"
    scene day01_bg_academy_main_hall
    show nyra relieved at nyra_courtyard_position
    show momo curious at partner_position
    with dissolve
    nyra "Дошли. И даже раньше звонка."
    momo "Класс в левом корпусе. Я займу нам места, увидимся на занятиях!"

    $ calendar_set_hour(academy_lesson_hours[0][0])
    hide screen hud
    jump academy_location
