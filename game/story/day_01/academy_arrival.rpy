# Прибытие в академию
label day_01_arrival:
    scene day01_bg_academy_main_square
    with None
    show day01_nyra_sprite neutral at nyra_enter_courtyard
    $ renpy.pause(1.25, hard=True)
    nyra "Ну вот... наконец-то добралась."
    show day01_nyra_sprite curious
    nyra "Значит, это и есть знаменитая Академия приключений?"
    show day01_nyra_sprite surprised
    nyra "Ого... А она гораздо больше, чем я представляла!"
    show day01_nyra_sprite looking_up
    nyra "Какие огромные здания... И сколько здесь всего!"
    show day01_nyra_sprite happy
    nyra "Даже не верится, что теперь я буду здесь учиться."
    show day01_nyra_sprite confident
    nyra "Новая академия, новые возможности, новые приключения!"
    show day01_nyra_sprite proud
    nyra "Возможно, именно здесь начнётся история величайшей ассасинки в мире!"
    "Найра осматривается."
    show day01_nyra_sprite looking_left
    nyra "Так..."
    show day01_nyra_sprite looking_right
    nyra "Учебный корпус должен быть где-то здесь."
    show day01_nyra_sprite thinking
    nyra "Или там?"
    show day01_nyra_sprite confused
    nyra "Хм..."
    show day01_nyra_sprite awkward
    nyra "Кажется, я заблудилась."
    show day01_nyra_sprite embarrassed
    nyra "И это спустя две минуты после прибытия?!"
    show day01_nyra_sprite facepalm
    nyra "Великолепное начало карьеры легендарной ассасинки."

    jump day_01_unknown_student

# Незнакомая студентка
label day_01_unknown_student:
    show day01_unknown_student_sprite neutral at day01_partner_position
    with dissolve
    $ nyra_meet_character("unknown_student")
    day01_unknown_student "Привет! Тебе помочь?"
    show day01_nyra_sprite surprised
    nyra "А? Мне?"
    day01_unknown_student "Ну, если только ты не пытаешься силой мысли передвинуть это здание."
    show day01_nyra_sprite awkward
    nyra "Нет, просто изучаю территорию."
    day01_unknown_student "А-а-а... Новенькая?"
    nyra "Это настолько заметно?"
    day01_unknown_student "Ты уже третий раз смотришь на один и тот же указатель."
    show day01_nyra_sprite embarrassed
    nyra "Я проверяла его надёжность."
    day01_unknown_student "Указателя?"
    nyra "Именно."
    day01_unknown_student "И как результаты?"
    show day01_nyra_sprite deadpan
    nyra "Стоит крепко. Но объясняет плохо."
    show day01_unknown_student_sprite laughing
    "Студентка смеётся."
    day01_unknown_student "Полагаю, ты ищешь главное здание?"
    nyra "Да. Мне нужно встретиться с директором."
    day01_unknown_student "Тогда тебе повезло. Главное здание прямо перед тобой."
    show day01_nyra_sprite looking_up
    nyra "Это огромное здание?"
    day01_unknown_student "Да."
    nyra "С огромными дверями?"
    day01_unknown_student "Да."
    nyra "И огромной вывеской?"
    day01_unknown_student "Именно."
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
    show day01_nyra_sprite worried
    nyra "Что значит «потом поймёшь»?"
    show day01_nyra_sprite nervous
    nyra "Почему это прозвучало как предупреждение?"
    show day01_nyra_sprite looking_up
    nyra "Ладно... Главное здание. Вперёд!"

    jump day_01_academy_hall

# Главный холл академии
label day_01_academy_hall:
    $ world_state["current_location"] = "academy_hall"
    $ exit_scene_sprites()
    scene day01_bg_academy_main_hall
    with dissolve
    show day01_nyra_sprite neutral at nyra_enter_courtyard
    $ renpy.pause(1.25, hard=True)
    show day01_nyra_sprite surprised
    nyra "Ничего себе..."
    show day01_nyra_sprite looking_up
    nyra "Какие высокие потолки!"
    show day01_nyra_sprite curious
    nyra "Интересно, сколько денег потратили на всё это?"
    show day01_nyra_sprite thinking
    nyra "Надеюсь, не из студенческих взносов."
    show day01_nyra_sprite confused
    nyra "Так... кабинет директора."
    show day01_nyra_sprite looking_left
    nyra "Лестница."
    show day01_nyra_sprite looking_right
    nyra "Коридор."
    show day01_nyra_sprite thinking
    nyra "Ещё один коридор."
    show day01_nyra_sprite annoyed
    nyra "Кто проектировал это здание? Архитектор или создатель лабиринтов?"
    show day01_nyra_sprite happy
    nyra "О! Наконец-то полезный указатель!"
    nyra "Библиотека... учебные аудитории... преподавательская..."
    show day01_nyra_sprite excited
    nyra "Кабинет директора! Нашла!"
    show day01_nyra_sprite proud
    nyra "Видите? Настоящий профессионал."
    show day01_nyra_sprite deadpan
    nyra "Всего десять минут на поиск одной комнаты."

    jump day_01_director_door
