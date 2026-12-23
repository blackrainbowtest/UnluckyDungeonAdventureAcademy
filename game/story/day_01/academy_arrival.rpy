# Прибытие в академию
label day_01_arrival:
    scene day01_bg_academy_main_square
    with None
    show nyra neutral at nyra_enter_courtyard
    $ renpy.pause(1.25, hard=True)
    nyra "Ну вот... наконец-то добралась."
    show nyra curious
    nyra "Значит, это и есть знаменитая Академия приключений?"
    show nyra looking_up
    nyra "Ого... А она гораздо больше, чем я представляла!"
    show nyra proud
    nyra "Возможно, именно здесь начнётся история величайшей ассасинки в мире!"
    "Найра осматривается."
    show nyra looking_right
    nyra "Учебный корпус должен быть где-то здесь."
    show nyra awkward
    nyra "Две минуты в академии, а я уже заблудилась. Великолепное начало."

    jump day_01_unknown_student

# Незнакомая студентка
label day_01_unknown_student:
    show unknown_student neutral at day01_partner_position
    with dissolve
    $ nyra_meet_character("unknown_student")
    unknown_student "Привет! Тебе помочь?"
    show nyra awkward
    nyra "Нет, просто изучаю территорию."
    unknown_student "Ты уже третий раз смотришь на один и тот же указатель."
    show nyra deadpan
    nyra "Стоит крепко. Но объясняет плохо."
    show unknown_student laughing
    "Студентка смеётся."
    unknown_student "Полагаю, ты ищешь главное здание?"
    nyra "Да. Мне нужно встретиться с директором."
    unknown_student "Тогда тебе повезло. Главное здание прямо перед тобой."
    show nyra looking_up
    "Над дверями висит вывеска «Главный корпус»."
    show nyra facepalm
    nyra "Прошу тебя, никому не рассказывай об этом разговоре."
    unknown_student "Ха-ха! Договорились."

    menu:
        "Большое спасибо! Ты меня очень выручила.":
            $ register_story_choice("day01_student_response", "A", kindness=2, sociability=1)
            nyra "Большое спасибо! Ты меня очень выручила."
            unknown_student "Не за что! Мы все когда-то были новенькими."
        "Я просто проверяла свою внимательность.":
            $ register_story_choice("day01_student_response", "B", confidence=1, cunning=1)
            nyra "Я просто проверяла свою внимательность."
            unknown_student "Тогда советую тебе ещё немного потренироваться."
        "Это всё часть моего секретного плана.":
            $ register_story_choice("day01_student_response", "C", humor=2, cunning=1)
            nyra "Это всё часть моего секретного плана."
            unknown_student "Очень секретного, судя по всему. Даже ты не знаешь, в чём он заключается."
    unknown_student "Ладно, мне пора на занятия. Удачи у директора!"
    show nyra curious
    nyra "А зачем мне удача?"
    unknown_student "Потом поймёшь!"
    hide unknown_student
    with dissolve
    show nyra nervous
    nyra "Почему это прозвучало как предупреждение?"

    jump day_01_academy_hall

# Главный холл академии
label day_01_academy_hall:
    $ world_state["current_location"] = "academy_hall"
    $ exit_scene_sprites()
    scene day01_bg_academy_main_hall
    with dissolve
    show nyra neutral at nyra_enter_courtyard
    $ renpy.pause(1.25, hard=True)
    show nyra looking_up
    nyra "Надеюсь, эту лепнину оплатили из чьих-нибудь чужих взносов."
    "Найра переводит взгляд с высокого потолка на указатели."
    show nyra looking_right
    nyra "Библиотека, аудитории... кабинет директора. Нашла."

    jump day_01_director_door
