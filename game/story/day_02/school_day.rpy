default day_02_short_break_done = False
default day_02_lunch_bell_heard = False
default day_02_after_classes_done = False
init python:
    def day_02_short_break_pending():
        return (academy_first_school_day() and academy_orientation_completed
                and game_calendar["hour"] == academy_lesson_hours[0][1]
                and not day_02_short_break_done)

    def day_02_lunch_bell_pending():
        return (academy_first_school_day() and game_calendar["hour"] == academy_lesson_hours[2][0]
                and not day_02_lunch_bell_heard)

image academy_classroom_bg = location_backdrop(
    location_database["academy_classroom"]["background"],
    location_database["academy_classroom"]["name"],
    fallback=location_database["academy_classroom"]["fallback_background"],
)

label day_02_short_break:
    scene academy_classroom_bg
    show nyra neutral at nyra_courtyard_position
    show momo curious at partner_position
    show screen hud(story_mode=True)
    window auto

    momo "Ну как тебе первый урок? Карта понятная? Ты всегда отвечаешь так уверенно?" id day_02_short_break_1c2a66be
    nyra "Понравилось. Карту поняла. Уверенно — через раз."
    momo "А я уверенно держала карту вверх ногами. Давай до звонка три раунда в камень, ножницы, бумагу?" id day_02_short_break_1da2408f

    $ quest_begin_story("momo_school_break")
    jump momo_rps_match

label academy_magic_lesson:
    $ magic_slot = academy_classroom_lesson("magic")
    if not magic_slot:
        jump academy_location

    scene academy_classroom_bg
    $ nyra_meet_character("lirissa")
    show lirissa neutral at partner_position
    show nyra thinking at nyra_courtyard_position
    window auto
    if "magic" in academy_completed_subjects:
        if after_cycle("magic_exercise",(False,True,True,True)):
            call practice_exchange("magic") from practice_magic
        else:
            if magic_type("nyra") == "ice":
                show lirissa ice
                lirissa "Лёд! Наконец-то. Заморозь каплю с краёв. Видишь, как сходятся грани? Красота." id lirissa_ice
            elif magic_type("nyra") == "fire":
                lirissa "Огонь. Опять. Убавь пламя, пока фитиль не перестанет коптить. И отодвинь мою тетрадь." id lirissa_fire
            elif magic_type("nyra") == "water":
                show lirissa embarrassed
                lirissa "Удержи каплю над чашкой. Именно над чашкой, Найра. Хвост у меня до сих пор мокрый." id lirissa_water
            elif magic_type("nyra") == "earth":
                show lirissa laughing
                lirissa "Подними один камешек. Остальные оставь в покое. Пол тоже." id lirissa_earth
            elif magic_type("nyra") == "wind":
                show lirissa thinking
                lirissa "Сдвинь перо на ширину пальца. Если придётся ловить конспекты, пойдёшь за ними сама." id lirissa_wind
            elif magic_type("nyra") == "lightning":
                show lirissa angry
                lirissa "Пусти искру между медными штырями. Уши у меня в цепь не входят." id lirissa_lightning
            elif magic_type("nyra") == "dark":
                lirissa "Спрячь в тени монету. Хорошо. Теперь верни мне возможность видеть стол." id lirissa_dark
            elif magic_type("nyra") == "light":
                lirissa "Направь луч на страницу. Читатель должен видеть буквы, а не собственный череп." id lirissa_light
            show lirissa light
            lirissa "Зажгите огонёк и удерживайте его на месте, пока я считаю до трёх." id academy_magic_lesson_9c0367c9
            "Огонёк Найры дрогнул, но не погас."
    else:
        show lirissa ice
        lirissa "Я Лирисса. В этом семестре я преподаю вам магию льда." id lirissa_intro
        show lirissa thinking
        nyra "А в расписании ещё семь школ…" id lirissa_schedule
        show lirissa neutral
        lirissa "Я знаю. Каждый год прошу их вычеркнуть. Каждый год мне выдают новый кусок мела." id lirissa_seven
        show lirissa worried
        lirissa "Терпеть их не могу. Но если ты выйдешь отсюда, не умея зажечь свет в тёмной пещере, это будет моя вина. Ладонь вверх." id lirissa_duty
        show lirissa light
        "Над ладонью инструктора зажёгся маленький белый огонёк."
        lirissa "Выберите одну точку над ладонью. Дышите ровно и удерживайте внимание на этой точке, даже если огонёк дрогнет." id academy_magic_lesson_c571468a
        lirissa "Что сделать, если свет начал мерцать?" id academy_magic_lesson_ff6f1e28
        $ lesson_flip = renpy.random.choice((False, True))
        menu (keep_question=True, lesson=True, reverse_answers=lesson_flip):
            "Вернуть внимание к выбранной точке и дышать ровно.":
                show lirissa smile
                lirissa "Верно." id academy_magic_lesson_94fd5129
            "Задержать дыхание и следить за каждым движением огонька.":
                show lirissa worried
                lirissa "Так ты будешь отвлекаться на каждое колебание." id academy_magic_lesson_1f57f714
        show lirissa light
        lirissa "Продолжай дышать и возвращай внимание к одной точке. Когда фокус устойчив, свет выравнивается." id academy_magic_lesson_f00b82f1
        "Найра удержала свой первый огонёк до конца упражнения."

    $ academy_finish_lesson(magic_slot)
    if academy_first_school_day() and not quest_completed("momo_first_cafeteria"):
        hide lirissa
        show momo happy at partner_enter, sprite_happy
        momo "Пойдём обедать? Столовая тут же, в левом корпусе. Покажу, где лучше сесть." id academy_magic_lesson_aabf9dcd
        "Момо отметила дорогу к столовой." id academy_magic_lesson_e71afbef
        $ quest_begin_story("momo_first_cafeteria")
        $ momo_morning_stage = "cafeteria"
    jump academy_location

label academy_monsters_lesson:
    $ monsters_slot = academy_classroom_lesson("monsters")
    if not monsters_slot:
        jump academy_location

    scene academy_classroom_bg
    show nyra curious at nyra_courtyard_position
    $ nyra_meet_character("vyrazitha")
    show vyrazitha neutral at partner_position
    window auto
    if "monsters" in academy_completed_subjects:
        show training_slime_sprite at guild_companion_position
        if after_cycle("monster_exercise",(False,True,True)):
            call practice_exchange("monsters") from practice_monsters
        else:
            if vyrazitha_lesson_count % 2 == 0:
                show vyrazitha surprised
                nyra "Пудинг опять ползёт к двери. Он вас боится?" id vyrazitha_class_9
                show vyrazitha wink
                vyrazitha "Он знает, когда в столовой дают компот. В прошлый раз я отстала от него на два пролёта." id vyrazitha_class_10
            else:
                show vyrazitha teaching
                vyrazitha "По каким признакам вы отличите голодного хищника?" id vyrazitha_class_11
                nyra "Он смотрит на часы и грызёт мел." id vyrazitha_class_12
                show vyrazitha embarrassed
                vyrazitha "Это безе. И за наблюдательность я бы тебя похвалила, если бы ты смотрела на лоток." id vyrazitha_class_13
            $ vyrazitha_lesson_count += 1
            show vyrazitha teaching
            vyrazitha "Посмотрите на след под слизнем. Зарисуйте, где полоса обрывается насухо, а где тянется дальше." id academy_monsters_lesson_09171df2
            "Найра отметила непрерывный след на схеме."
    else:
        vyrazitha "Я Виразита. И я просто обожаю монстров!" id vyrazitha_class_1
        show vyrazitha hungry
        vyrazitha "Особенно на гриле. А ещё запечённых, с чесночком… Варёных тоже! А ещё, а ещё…" id vyrazitha_class_2
        show momo awkward at guild_companion_position
        momo "Найра, у тебя в расписании тоже монстроведение?" id vyrazitha_class_3
        nyra "Да. А я уже успела записать «на слабом огне»." id vyrazitha_class_4
        show vyrazitha surprised
        vyrazitha "Ой!" id vyrazitha_class_5
        show vyrazitha embarrassed
        vyrazitha "Простите, я забылась. Момо, солонку можешь убрать." id vyrazitha_class_6
        momo "Это вы мне её передали." id vyrazitha_class_7
        hide momo
        show vyrazitha teaching
        vyrazitha "Знакомьтесь, Пудинг. Мой ассистент. Кто спросит, съедобный ли он, тот до конца семестра моет лоток." id vyrazitha_class_8
        show training_slime_sprite at guild_companion_position
        "Виразита поставила на стол лоток. Пудинг переполз через покрытое пылью дно." id academy_monsters_lesson_8c6487ee
        vyrazitha "Когда монстра не видно, посмотрите, что осталось на земле. Какой след мог оставить этот слизень?" id academy_monsters_lesson_0ccbabf6
        $ lesson_flip = renpy.random.choice((False, True))
        menu (keep_question=True, lesson=True, reverse_answers=lesson_flip):
            "Непрерывную блестящую полосу.":
                show vyrazitha wink
                vyrazitha "Верно." id academy_monsters_lesson_94fd5129
            "Два ряда мелких отпечатков лап.":
                vyrazitha "По таким отпечаткам я бы искала кого-нибудь с лапами." id academy_monsters_lesson_ae7211da
        show vyrazitha teaching
        vyrazitha "Слизень скользит всем телом. За ним остаётся непрерывная блестящая полоса без отпечатков лап." id academy_monsters_lesson_d3d1c463

    $ academy_finish_lesson(monsters_slot)
    if momo_morning_stage == "monsters_lesson":
        $ momo_morning_stage = None
    if encyclopedia_learn("slime", "trail"):
        "Найра записала новый факт о слизнях в энциклопедию."
    hide training_slime_sprite
    if not quest_current("practice_blade"):
        hide momo
        call practice_blade_offer from monsters_loan
    hide vyrazitha
    if academy_first_school_day() and not day_02_after_classes_done:
        call day_02_after_classes from academy_after_day_02_classes
    jump academy_location

label day_02_lunch_bell:
    window auto
    if world_state["current_location"] in ("dining_hall", "academy_left_wing", "academy_classroom"):
        show momo curious at partner_position
        momo "Звонок! Уже два часа, пора в класс на монстроведение." id day_02_lunch_bell_49e196a7
        hide momo
    else:
        momo_message "Уже два часа, звенит звонок! Возвращайся в класс на монстроведение." id day_02_lunch_bell_04de8d38
    $ day_02_lunch_bell_heard = True
    return

label day_02_after_classes:
    show momo happy at partner_position
    if academy_can_take_free_lunch():
        momo "Ты с урока на урок, а обед так и остался на раздаче. Я забрала его для тебя. Держи!"
        $ renpy.notify(academy_take_free_lunch(tutorial=True))
    $ tomorrow_subjects = ", ".join(renpy.translate_string(academy_subject_names[subject])
        for subject in academy_weekly_schedule[(calendar_weekday() + 1) % len(academy_weekdays)])
    momo "На сегодня всё! Завтра по расписанию — [tomorrow_subjects]." id day_02_after_classes_ddbc00a0
    if not guild_can_register():
        momo "Если хочешь заработать монет в учебном подземелье, загляни на доску заданий в главном коридоре. Там ищут, кто принесёт слизь." id day_02_after_classes_fcf7dbe1
        nyra "Спасибо. Сначала решу, куда мне хочется пойти."
    $ day_02_after_classes_done = True
    if guild_can_register():
        call guild_first_registration from academy_after_guild_registration
    return
