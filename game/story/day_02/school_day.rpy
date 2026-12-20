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
    show day01_nyra_sprite neutral at nyra_courtyard_position
    show day01_momo_sprite curious at day01_partner_position
    show screen hud(story_mode=True)
    window auto

    day01_momo "Ну как тебе первый урок? Карта понятная? Ты всегда отвечаешь так уверенно?"
    nyra "Понравилось. Карту поняла. Уверенно — через раз."
    day01_momo "А я уверенно держала карту вверх ногами. Давай до звонка три раунда в камень, ножницы, бумагу?"

    $ quest_begin_story("momo_school_break")
    jump momo_rps_match

label academy_magic_lesson:
    $ magic_slot = academy_classroom_lesson("magic")
    if not magic_slot:
        jump academy_location

    scene academy_classroom_bg
    show expression academy_instructor_art["magic"] as lesson_instructor at day01_partner_position
    show day01_nyra_sprite thinking at nyra_courtyard_position
    window auto
    if "magic" in academy_completed_subjects:
        academy_instructor "Зажгите огонёк и удерживайте его на месте, пока я считаю до трёх."
        "Огонёк Найры дрогнул, но не погас."
    else:
        "Над ладонью инструктора зажёгся маленький белый огонёк."
        academy_instructor "Выберите одну точку над ладонью. Дышите ровно и удерживайте внимание на этой точке, даже если огонёк дрогнет."
        academy_instructor "Что сделать, если свет начал мерцать?"
        menu (keep_question=True):
            "Вернуть внимание к выбранной точке и дышать ровно.":
                academy_instructor "Верно."
            "Задержать дыхание и следить за каждым движением огонька.":
                academy_instructor "Так ты будешь отвлекаться на каждое колебание."
        academy_instructor "Продолжай дышать и возвращай внимание к одной точке. Когда фокус устойчив, свет выравнивается."
        "Найра удержала свой первый огонёк до конца упражнения."

    $ academy_finish_lesson(magic_slot)
    if academy_first_school_day() and not quest_completed("momo_first_cafeteria"):
        hide lesson_instructor
        show day01_momo_sprite happy at day01_partner_enter, sprite_happy
        day01_momo "Пойдём обедать? Столовая тут же, в левом корпусе. Покажу, где лучше сесть."
        "Момо отметила дорогу к столовой." id academy_magic_lesson_e71afbef
        $ quest_begin_story("momo_first_cafeteria")
        $ momo_morning_stage = "cafeteria"
    jump academy_location

label academy_monsters_lesson:
    $ monsters_slot = academy_classroom_lesson("monsters")
    if not monsters_slot:
        jump academy_location

    scene academy_classroom_bg
    show day01_nyra_sprite curious at nyra_courtyard_position
    show expression academy_instructor_art["monsters"] as lesson_instructor at day01_partner_position
    show training_slime_sprite at guild_companion_position
    window auto
    if "monsters" in academy_completed_subjects:
        academy_instructor "Посмотрите на след под слизнем. Зарисуйте, где полоса обрывается насухо, а где тянется дальше."
        "Найра отметила непрерывный след на схеме."
    else:
        "Инструктор поставил на стол лоток. Слизень переполз через покрытое пылью дно."
        academy_instructor "Когда монстра не видно, посмотрите, что осталось на земле. Какой след мог оставить этот слизень?"
        menu (keep_question=True):
            "Непрерывную блестящую полосу.":
                academy_instructor "Верно."
            "Два ряда мелких отпечатков лап.":
                academy_instructor "По таким отпечаткам я бы искал кого-нибудь с лапами."
        academy_instructor "Слизень скользит всем телом. За ним остаётся непрерывная блестящая полоса без отпечатков лап."

    $ academy_finish_lesson(monsters_slot)
    if momo_morning_stage == "monsters_lesson":
        $ momo_morning_stage = None
    if encyclopedia_learn("slime", "trail"):
        "Найра записала новый факт о слизнях в энциклопедию."
    hide training_slime_sprite
    hide lesson_instructor
    if academy_first_school_day() and not day_02_after_classes_done:
        call day_02_after_classes from academy_after_day_02_classes
    jump academy_location

label day_02_lunch_bell:
    window auto
    if world_state["current_location"] in ("dining_hall", "academy_left_wing", "academy_classroom"):
        show day01_momo_sprite curious at day01_partner_position
        day01_momo "Звонок! Уже два часа, пора в класс на монстроведение."
        hide day01_momo_sprite
    else:
        day01_momo_message "Уже два часа, звенит звонок! Возвращайся в класс на монстроведение."
    $ day_02_lunch_bell_heard = True
    return

label day_02_after_classes:
    show day01_momo_sprite happy at day01_partner_position
    $ tomorrow_subjects = ", ".join(renpy.translate_string(academy_subject_names[subject])
        for subject in academy_weekly_schedule[(calendar_weekday() + 1) % len(academy_weekdays)])
    day01_momo "На сегодня всё! Завтра по расписанию — [tomorrow_subjects]."
    if not guild_can_register():
        day01_momo "Если хочешь заработать монет в учебном подземелье, загляни на доску заданий в главном коридоре. Там ищут, кто принесёт слизь."
        nyra "Спасибо. Сначала решу, куда мне хочется пойти."
    $ day_02_after_classes_done = True
    if guild_can_register():
        call guild_first_registration from academy_after_guild_registration
    return
