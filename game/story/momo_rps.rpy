define day_02_rps_moves = {
    "rock": _("Камень"),
    "scissors": _("Ножницы"),
    "paper": _("Бумага"),
}
define day_02_rps_beats = {"rock": "scissors", "scissors": "paper", "paper": "rock"}

default momo_rps_in_lounge = False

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

    $ quest_event("minigame", "momo_rps")
    $ quest_complete_story("momo_school_break")
    $ quest_begin_story("academy_story_magic")
    $ day_02_short_break_done = True
    $ calendar_set_hour(academy_lesson_hours[1][0])
    hide screen hud
    jump academy_location
