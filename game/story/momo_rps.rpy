define day_02_rps_moves = {
    "rock": _("Камень"),
    "scissors": _("Ножницы"),
    "paper": _("Бумага"),
}
define day_02_rps_beats = {"rock": "scissors", "scissors": "paper", "paper": "rock"}

default momo_prize_day = -1
default momo_rps_in_lounge = False

init python:
    def momo_match_prize(nyra_score, momo_score):
        global momo_prize_day
        if nyra_score <= momo_score or momo_prize_day == calendar_elapsed_days():
            return False
        inventory_add("bread", 2, allow_overflow=True)
        inventory_add("jam", allow_overflow=True)
        momo_prize_day = calendar_elapsed_days()
        return True

label momo_rps_match(momo_rps_in_lounge=False):
    $ rps_round = 1
    $ rps_nyra_score = 0
    $ rps_momo_score = 0
    while rps_round <= 3:
        call screen momo_rps_round(rps_round, rps_nyra_score, rps_momo_score)
        $ rps_nyra_move = _return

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
        show screen momo_rps_table(rps_nyra_move, rps_momo_move)
        "Найра — [rps_nyra_choice!t], Момо — [rps_momo_choice!t]. [rps_result!t] Счёт [rps_nyra_score]:[rps_momo_score]." id day_02_short_break_88fbb09d
        hide screen momo_rps_table
        $ rps_round += 1

    "Итог матча · Найра [rps_nyra_score]:[rps_momo_score] Момо." id day_02_short_break_d2dce26a
    $ momo_prize_received = momo_match_prize(rps_nyra_score, rps_momo_score)
    if momo_prize_received:
        momo "Держи два хлеба и банку джема. А за следующим призом приходи завтра!"
    if momo_rps_in_lounge:
        return rps_nyra_score - rps_momo_score

    if rps_nyra_score > rps_momo_score:
        momo "Победа твоя. В следующий раз нарисую карту твоих ходов." id day_02_short_break_80e47962
    elif rps_nyra_score < rps_momo_score:
        momo "Я выиграла! Наконец-то победа, для которой не надо читать карту." id day_02_short_break_9f5e4fc8
    else:
        momo "Ничья. Тогда решающий раунд оставим на другую перемену." id day_02_short_break_716f26e0

    $ quest_event("minigame", "momo_rps")
    $ quest_complete_story("momo_school_break")
    $ quest_begin_story("academy_story_magic")
    $ day_02_short_break_done = True
    $ calendar_set_hour(academy_lesson_hours[1][0])
    hide screen hud
    jump academy_location

define momo_rps_art = "images/ui/rock_paper_scissors/"

screen momo_rps_table(nyra_move="neutral", momo_move="neutral"):
    add momo_rps_art + "table.webp"
    add Transform(momo_rps_art + "nayra_" + nyra_move + ".webp", xysize=(640, 640)) pos (850, 620) anchor (0.5, 0.5)
    add Transform(momo_rps_art + "momo_" + momo_move + ".webp", xysize=(640, 640)) pos (1710, 620) anchor (0.5, 0.5)

screen momo_rps_round(rps_round, nyra_score, momo_score):
    on "show" action SetField(config, "skipping", None)
    key "skip" action NullAction()
    key "toggle_skip" action NullAction()
    key "fast_skip" action NullAction()
    modal True
    zorder 150
    use momo_rps_table
    vbox:
        align (0.5, 0.08)
        spacing 12
        text _("Раунд [rps_round] из 3") xalign 0.5 size 54 outlines [(3, "#20141E")]
        text " [nyra_score] : [momo_score] " xalign 0.5 size 42 outlines [(3, "#20141E")]
    hbox:
        align (0.5, 0.88)
        spacing 32
        for move, title in day_02_rps_moves.items():
            button:
                id ("momo_rps_" + move)
                style "inventory_action_button"
                xysize (340, 260)
                alt title
                action Return(move)
                vbox:
                    align (0.5, 0.5)
                    add Transform(momo_rps_art + "nayra_" + move + ".webp", xysize=(174, 174)) xalign 0.5
                    text title xalign 0.5 size 38
