# Прибытие в академию
label day_01_arrival:
    scene black
    "За воротами бьют часы. На третьем ударе Найра по привычке протягивает руку назад."
    nyra "Риот, на ступеньке лёд…"
    "Пальцы смыкаются на пустом месте."
    scene day01_bg_academy_main_square
    with dissolve
    call chapter1_cg("d01_arrival") from c7_d01_arrival_return
    "Над крышами плывёт утренний туман. Из него одна за другой вырастают башни академии."
    nyra "Вот бы ты это видела."
    show nyra neutral at nyra_enter_courtyard
    $ renpy.pause(1.25, hard=True)
    nyra "Так. До встречи с директором ещё десять минут. Успела!" id day_01_arrival_6ff187d2
    show nyra looking_up
    nyra "Это всё Академия приключений? Я думала, за той башней уже город." id day_01_arrival_5fafba94
    show nyra proud
    nyra "Я нашла потайной вход в оружейную по сквозняку. Уж парадный-то найду." id day_01_arrival_07f09ebf
    "Найра проводит пальцем по стрелке на указателе." id day_01_arrival_86441116
    show nyra looking_right
    nyra "Направо. Ну да. Я так и шла." id day_01_arrival_457eea50
    show nyra awkward
    "На обратной стороне столба — царапина, которую она оставила две минуты назад." id day_01_arrival_73872662

    jump day_01_unknown_student

# Незнакомая студентка
label day_01_unknown_student:
    show unknown_student neutral at partner_position
    with dissolve
    $ nyra_meet_character("unknown_student")
    unknown_student "Привет! Тебе помочь?"
    show nyra awkward
    nyra "Нет, просто изучаю территорию."
    unknown_student "Ты уже третий раз смотришь на один и тот же указатель."
    show nyra deadpan
    nyra "Стоит крепко. Но объясняет плохо."
    show unknown_student laughing
    unknown_student "Тебе в главный корпус?" id day_01_unknown_student_1503df25
    nyra "Да. Мне нужно встретиться с директором."
    unknown_student "Отступи на два шага." id day_01_unknown_student_e8921ed7
    show nyra looking_up
    "Над дверями висит вывеска «Главный корпус»."
    show nyra facepalm
    nyra "Прошу тебя, никому не рассказывай об этом разговоре."
    unknown_student "За молчание беру булочками." id day_01_unknown_student_601d6043

    menu:
        "Большое спасибо! Ты меня очень выручила.":
            $ register_story_choice("day01_student_response", "A", kindness=2, sociability=1)
            nyra "С меня булочка. С корицей или с маком?" id day_01_unknown_student_bd8fb9a8
            unknown_student "С маком. В столовой увидишь меня — подсаживайся." id day_01_unknown_student_5f8382c9
        "Я просто проверяла свою внимательность.":
            $ register_story_choice("day01_student_response", "B", confidence=1, cunning=1)
            nyra "А царапину с той стороны ты заметила?" id day_01_unknown_student_d52f7df1
            unknown_student "Теперь знаю, кто портит имущество академии." id day_01_unknown_student_2f31af24
        "Это всё часть моего секретного плана.":
            $ register_story_choice("day01_student_response", "C", humor=2, cunning=1)
            nyra "Тише. Я за ним слежу." id day_01_unknown_student_cc4407f2
            unknown_student "Если сдвинется, зови. Прикрою." id day_01_unknown_student_e92d91d8
    unknown_student "Ладно, мне пора на занятия. Удачи у директора!"
    show nyra curious
    nyra "А зачем мне удача?"
    unknown_student "У неё из кабинета весь двор как на ладони." id day_01_unknown_student_ae98024f
    hide unknown_student
    with dissolve
    show nyra nervous
    "Найра смотрит на окна. На всякий случай машет рукой." id day_01_unknown_student_e7e70a1a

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
