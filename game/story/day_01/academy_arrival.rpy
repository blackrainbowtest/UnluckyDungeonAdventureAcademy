# Прибытие в академию
label day_01_arrival:
    scene day01_bg_academy_main_square
    with None
    show day01_nyra_sprite neutral at nyra_enter_courtyard
    $ renpy.pause(1.25, hard=True)
    nyra "Ну вот... наконец-то добралась."
    show day01_nyra_sprite curious
    nyra "Значит, это и есть знаменитая Академия приключений?"
    show day01_nyra_sprite looking_up
    nyra "Ого... А она гораздо больше, чем я представляла!"
    show day01_nyra_sprite proud
    nyra "Возможно, именно здесь начнётся история величайшей ассасинки в мире!"
    "Найра осматривается."
    show day01_nyra_sprite looking_right
    nyra "Учебный корпус должен быть где-то здесь."
    show day01_nyra_sprite awkward
    nyra "Две минуты в академии, а я уже заблудилась. Великолепное начало."

    jump day_01_unknown_student

# Незнакомая студентка
label day_01_unknown_student:
    show day01_unknown_student_sprite neutral at day01_partner_position
    with dissolve
    $ nyra_meet_character("unknown_student")
    day01_unknown_student "Привет! Тебе помочь?"
    show day01_nyra_sprite awkward
    nyra "Нет, просто изучаю территорию."
    day01_unknown_student "Ты уже третий раз смотришь на один и тот же указатель."
    show day01_nyra_sprite deadpan
    nyra "Стоит крепко. Но объясняет плохо."
    show day01_unknown_student_sprite laughing
    "Студентка смеётся."
    day01_unknown_student "Полагаю, ты ищешь главное здание?"
    nyra "Да. Мне нужно встретиться с директором."
    day01_unknown_student "Тогда тебе повезло. Главное здание прямо перед тобой."
    show day01_nyra_sprite looking_up
    "Над дверями висит вывеска «Главный корпус»."
    show day01_nyra_sprite facepalm
    nyra "Прошу тебя, никому не рассказывай об этом разговоре."
    day01_unknown_student "Ха-ха! Договорились."

    menu:
        "Большое спасибо! Ты меня очень выручила.":
            $ register_story_choice("day01_student_response", "A", kindness=2, sociability=1)
            nyra "Большое спасибо! Ты меня очень выручила."
            day01_unknown_student "Не за что! Мы все когда-то были новенькими."
        "Я просто проверяла свою внимательность.":
            $ register_story_choice("day01_student_response", "B", confidence=1, cunning=1)
            nyra "Я просто проверяла свою внимательность."
            day01_unknown_student "Тогда советую тебе ещё немного потренироваться."
        "Это всё часть моего секретного плана.":
            $ register_story_choice("day01_student_response", "C", humor=2, cunning=1)
            nyra "Это всё часть моего секретного плана."
            day01_unknown_student "Очень секретного, судя по всему. Даже ты не знаешь, в чём он заключается."
    day01_unknown_student "Ладно, мне пора на занятия. Удачи у директора!"
    show day01_nyra_sprite curious
    nyra "А зачем мне удача?"
    day01_unknown_student "Потом поймёшь!"
    hide day01_unknown_student_sprite
    with dissolve
    show day01_nyra_sprite nervous
    nyra "Почему это прозвучало как предупреждение?"

    jump day_01_academy_hall

# Главный холл академии
label day_01_academy_hall:
    $ world_state["current_location"] = "academy_hall"
    $ exit_scene_sprites()
    scene day01_bg_academy_main_hall
    with dissolve
    show day01_nyra_sprite neutral at nyra_enter_courtyard
    $ renpy.pause(1.25, hard=True)
    show day01_nyra_sprite looking_up
    nyra "Надеюсь, эту лепнину оплатили из чьих-нибудь чужих взносов."
    "Найра переводит взгляд с высокого потолка на указатели."
    show day01_nyra_sprite looking_right
    nyra "Библиотека, аудитории... кабинет директора. Нашла."

    jump day_01_director_door
