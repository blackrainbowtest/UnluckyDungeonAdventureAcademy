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
    show day01_nyra_sprite yawning at nyra_courtyard_position
    with dissolve
    window auto

    $ day01_play_sound("audio/sfx/door_knock.ogg")
    "Момо дважды постучала в дверь."
    show day01_momo_sprite curious at day01_partner_position
    day01_momo "Найра, подъём! Если поторопимся, ещё успеем позавтракать до занятий."
    nyra "Уже утро? Я только на минутку закрыла глаза."
    day01_momo "Это было вчера вечером."
    show day01_nyra_sprite surprised
    nyra "Я знала, что кровать слишком удобная. Так, где тут умыться?"
    day01_momo "Сначала выйди в коридор. Я отмечу дверь, а дальше покажу, куда свернуть."
    $ momo_morning_stage = "wash"
    $ momo_morning_mistakes = 0
    $ energy_spend(3)
    $ satiety_notice_hunger()
    $ quest_begin_story("momo_morning_wash")
    hide screen hud
    jump academy_location


# Keep the original scene labels as return points for older saves.
label day_02_breakfast_at_counter:
    menu:
        "Открыть кухонный столик":
            window hide
            call screen day_02_breakfast_cooking
            window auto

    if _return != "cook":
        jump day_02_breakfast_at_counter
    $ kitchen_timing_session = KitchenTiming(tutorial=True)
    call screen kitchen_timing(kitchen_timing_session)
    if not day_02_cook_breakfast(tutorial=True, quality=_return):
        $ renpy.notify(_("Для завтрака нужно больше 30%. Попробуй ещё раз."))
        jump day_02_breakfast_at_counter
    $ day_02_breakfast_cooked = True

    show day01_nyra_sprite happy
    nyra "Готово! Варенье даже осталось на хлебе."
    day01_momo "Теперь открой инвентарь, нажми на хлеб с вареньем и выбери «Употребить»."

label day_02_breakfast_eating:
    menu:
        "Открыть инвентарь":
            window hide
            call screen nyra_inventory(tutorial_food="bread_with_jam")
            window auto

    if not _return:
        jump day_02_breakfast_eating

    nyra "М-м, вкусно. Теперь можно и на занятия."
    day01_momo "Пойдём. Если поторопимся, ещё успеем занять места."

    $ world_state["current_location"] = "academy_courtyard"
    scene day01_bg_academy_main_square
    show day01_nyra_sprite neutral at nyra_courtyard_position
    show day01_momo_sprite curious at day01_partner_position
    with dissolve
    "На площади уже собирались студенты. Момо махнула Найре, и они вместе пересекли двор."
    day01_momo "Вон главный корпус. Держись рядом, пока я не свернула за второй порцией варенья."

    $ world_state["current_location"] = "academy_hall"
    scene day01_bg_academy_main_hall
    show day01_nyra_sprite relieved at nyra_courtyard_position
    show day01_momo_sprite curious at day01_partner_position
    with dissolve
    nyra "Дошли. И даже раньше звонка."
    day01_momo "Класс в левом корпусе. Я займу нам места, увидимся на занятиях!"

    $ calendar_set_hour(academy_lesson_hours[0][0])
    hide screen hud
    jump academy_location
