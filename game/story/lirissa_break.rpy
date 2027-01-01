label lirissa_visit:
    if not lirissa_available() or world_state["current_location"] != "academy_classroom":
        jump academy_location
    show nyra thinking at nyra_courtyard_position
    show lirissa thinking at partner_position
    window auto
label lirissa_topics:
    menu:
        "Выбрать тему разговора" if room_can_chat("lirissa"):
            call room_conversation("lirissa") from room_topics_lirissa
            if not _return:
                jump lirissa_topics
        "Синий конверт" if lirissa_letter_stage == 0:
            call lirissa_letter from lirissa_mail_visit_0
        "Семь печатей" if lirissa_letter_stage == 1:
            call lirissa_letter from lirissa_mail_visit_1
        "Второй обход" if lirissa_letter_stage == 2:
            call lirissa_letter from lirissa_mail_visit_2
        "Как дела с обходом?" if lirissa_letter_stage == 3:
            call lirissa_letter from lirissa_mail_visit_3
        "Почему именно лёд?" if "lirissa0" not in personal_stories_heard:
            $ personal_stories_heard.add("lirissa0")
            show lirissa thinking
            lirissa "В детстве я жила у переправы. Мама по утрам проверяла лёд, а я шла следом и ставила ноги точно в её следы." id lirissa_break_1
            nyra "Она тоже была магом?" id lirissa_break_2
            show lirissa laughing
            lirissa "Она была почтальоном. И ужасно ругалась, если я наступала ей на пятки." id lirissa_break_3
            show lirissa ice
            lirissa "Моё первое заклинание было вот таким крохотным. Я заделала трещину под её сапогом." id lirissa_break_4
            show lirissa smile
            lirissa "Мама даже шага не сбавила. До сих пор этим горжусь." id lirissa_break_5
        "Зачем хранительнице Лунного равновесия столько мела?" if "lirissa1" not in personal_stories_heard:
            $ personal_stories_heard.add("lirissa1")
            show lirissa neutral
            lirissa "Кто тебе сказал про мел?" id lirissa_break_6
            nyra "У вас хвост весь белый." id lirissa_break_7
            show lirissa angry
            lirissa "Найра. Я белая лисица." id lirissa_break_8
            nyra "А кончик обычно синий." id lirissa_break_9
            show lirissa embarrassed
            lirissa "…Дай щётку. В полнолуние я черчу на полу круги и проверяю, не сместились ли защитные чары академии." id lirissa_break_10
            show lirissa laughing
            lirissa "А потом поворачиваюсь посмотреть, как вышло. И начинаю заново." id lirissa_break_11
        "А если в бою у меня дрогнет рука?" if "lirissa2" not in personal_stories_heard:
            $ personal_stories_heard.add("lirissa2")
            show lirissa worried
            lirissa "Она дрогнет. У меня тоже дрожала. Протяни руку." id lirissa_break_12
            show lirissa light
            lirissa "Видишь, огонёк качается? Теперь обопрись локтем о парту." id lirissa_break_13
            nyra "А где я в подземелье возьму парту?" id lirissa_break_14
            show lirissa thinking
            lirissa "Прижми локоть к боку. Вот так. Ещё раз." id lirissa_break_15
            show lirissa smile
            lirissa "Видишь? Рука всё ещё дрожит, а свет уже ровный." id lirissa_break_16
        "Вы хоть раз были рады магии огня?" if "lirissa3" not in personal_stories_heard:
            $ personal_stories_heard.add("lirissa3")
            show lirissa neutral
            lirissa "Нет." id lirissa_break_17
            nyra "Даже зимой?" id lirissa_break_18
            show lirissa thinking
            lirissa "Однажды я три часа размораживала дверь учительской. Изнутри." id lirissa_break_19
            nyra "И кто же её заморозил?" id lirissa_break_20
            show lirissa embarrassed
            lirissa "Мы обсуждаем достоинства огня, Найра. Не уходи от темы." id lirissa_break_21
            show lirissa laughing
            lirissa "Ладно. Один раз. И если ты расскажешь Момо, я всё буду отрицать." id lirissa_break_22
        "До следующего урока!":
            pass
    hide lirissa
    hide nyra
    jump academy_location
