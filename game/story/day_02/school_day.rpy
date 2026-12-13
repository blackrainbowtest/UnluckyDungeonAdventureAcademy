define day_02_rps_moves = {
    "rock": _("Камень"),
    "scissors": _("Ножницы"),
    "paper": _("Бумага"),
}
define day_02_rps_beats = {"rock": "scissors", "scissors": "paper", "paper": "rock"}

default day_02_short_break_done = False
default day_02_lunch_bell_heard = False
default day_02_after_classes_done = False
default momo_rps_in_lounge = False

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

label momo_rps_match(momo_rps_in_lounge=False):
    $ rps_round = 1
    $ rps_nyra_score = 0
    $ rps_momo_score = 0
    while rps_round <= 3:
        menu:
            "Раунд [rps_round] из 3"

            "Камень":
                $ rps_nyra_move = "rock"
            "Ножницы":
                $ rps_nyra_move = "scissors"
            "Бумага":
                $ rps_nyra_move = "paper"

        $ rps_momo_move = renpy.random.choice(tuple(day_02_rps_moves))
        if rps_nyra_move == rps_momo_move:
            $ rps_result = _("Ничья.")
        elif day_02_rps_beats[rps_nyra_move] == rps_momo_move:
            $ rps_nyra_score += 1
            $ rps_result = _("Раунд за Найрой.")
        else:
            $ rps_momo_score += 1
            $ rps_result = _("Раунд за Момо.")
        $ rps_nyra_choice = day_02_rps_moves[rps_nyra_move]
        $ rps_momo_choice = day_02_rps_moves[rps_momo_move]
        "Найра — [rps_nyra_choice!t], Момо — [rps_momo_choice!t]. [rps_result!t] Счёт [rps_nyra_score]:[rps_momo_score]." id day_02_short_break_88fbb09d
        $ rps_round += 1

    "Итог матча · Найра [rps_nyra_score]:[rps_momo_score] Момо." id day_02_short_break_d2dce26a
    if momo_rps_in_lounge:
        return rps_nyra_score - rps_momo_score

    if rps_nyra_score > rps_momo_score:
        day01_momo "Победа твоя. В следующий раз нарисую карту твоих ходов." id day_02_short_break_80e47962
    elif rps_nyra_score < rps_momo_score:
        day01_momo "Я выиграла! Наконец-то победа, для которой не надо читать карту." id day_02_short_break_9f5e4fc8
    else:
        day01_momo "Ничья. Тогда решающий раунд оставим на другую перемену." id day_02_short_break_716f26e0

    $ day_02_short_break_done = True
    $ calendar_set_hour(academy_lesson_hours[1][0])
    hide screen hud
    jump academy_location

label academy_magic_lesson:
    $ magic_slot = academy_classroom_lesson("magic")
    if not magic_slot:
        jump academy_location

    scene academy_classroom_bg
    show day01_nyra_sprite thinking at nyra_courtyard_position
    window auto
    if "magic" in academy_completed_subjects:
        academy_instructor "Зажгите огонёк и удерживайте его на месте, пока я считаю до трёх."
        "Огонёк Найры дрогнул, но не погас."
    else:
        "Над ладонью инструктора зажёгся маленький белый огонёк."
        academy_instructor "Выберите одну точку над ладонью. Дышите ровно и удерживайте внимание на этой точке, даже если огонёк дрогнет."
        academy_instructor "Что сделать, если свет начал мерцать?"
        menu:
            "Вернуть внимание к выбранной точке и дышать ровно.":
                academy_instructor "Верно."
            "Задержать дыхание и следить за каждым движением огонька.":
                academy_instructor "Так ты будешь отвлекаться на каждое колебание."
        academy_instructor "Продолжай дышать и возвращай внимание к одной точке. Когда фокус устойчив, свет выравнивается."
        "Найра удержала свой первый огонёк до конца упражнения."

    $ academy_finish_lesson(magic_slot)
    if academy_first_school_day():
        show day01_momo_sprite happy at day01_partner_position
        day01_momo "Пойдём обедать? Столовая тут же, в левом корпусе. Покажу, где лучше сесть."
        "Момо проводила Найру в столовую."
        $ world_state["current_location"] = "dining_hall"
    jump academy_location

label academy_monsters_lesson:
    $ monsters_slot = academy_classroom_lesson("monsters")
    if not monsters_slot:
        jump academy_location

    scene academy_classroom_bg
    show day01_nyra_sprite curious at nyra_courtyard_position
    show training_slime_sprite at day01_partner_position
    window auto
    if "monsters" in academy_completed_subjects:
        academy_instructor "Посмотрите на след под слизнем. Зарисуйте, где полоса обрывается насухо, а где тянется дальше."
        "Найра отметила непрерывный след на схеме."
    else:
        "Инструктор поставил на стол лоток. Слизень переполз через покрытое пылью дно."
        academy_instructor "Когда монстра не видно, посмотрите, что осталось на земле. Какой след мог оставить этот слизень?"
        menu:
            "Непрерывную блестящую полосу.":
                academy_instructor "Верно."
            "Два ряда мелких отпечатков лап.":
                academy_instructor "По таким отпечаткам я бы искал кого-нибудь с лапами."
        academy_instructor "Слизень скользит всем телом. За ним остаётся непрерывная блестящая полоса без отпечатков лап."

    $ academy_finish_lesson(monsters_slot)
    if encyclopedia_learn("slime", "trail"):
        "Найра записала новый факт о слизнях в энциклопедию."
    hide training_slime_sprite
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
    day01_momo "Если хочешь заработать монет в учебном подземелье, загляни на доску заданий в главном коридоре. Там ищут, кто принесёт слизь."
    nyra "Спасибо. Сначала решу, куда мне хочется пойти."
    $ day_02_after_classes_done = True
    return
