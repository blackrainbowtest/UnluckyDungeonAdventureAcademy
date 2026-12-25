default guild_school_morning_seen = False

default guild_break_invite_seen = False
default guild_gate_hint_seen = False

init python:
    def guild_breakfast_pending():
        return (guild_registered and not guild_school_morning_seen and calendar_elapsed_days() >= 2
                and calendar_period_start_hours["morning"] <= game_calendar["hour"] < academy_lesson_hours[0][1]
                and not beginner_forest_first_ride and not web_stage
                and quest_status(guild_herb_order) in ("accepted", "progress"))

label guild_school_morning:
    $ guild_school_morning_seen = True
    $ quest_begin_story("momo_guild_breakfast")
    show nyra yawning at nyra_courtyard_position
    show momo curious at partner_position
    window auto
    momo "В журнале открой «Активные». Выбери задание и нажми «Отслеживать». А всё, что уже сделала, найдёшь в «Завершённых»."
    momo "Давай проверим. Что у тебя первым делом?"
    window hide
    call screen breakfast_journal
    window auto
    nyra "Завтрак? Момо, ты и его записала в задания?"
    momo "Иначе ты бы уже бежала на урок! Пойдём на кухню."
    $ world_state["current_location"] = "dormitory_5_kitchen"
    $ quest_visit("dormitory_5_kitchen")
    scene day01_bg_dormitory_05_kitchen
    show nyra neutral at nyra_courtyard_position
    show momo happy at partner_position
    if inventory_has("student_lunch"):
        momo "Помнишь бесплатный обед из столовой академии? Ты его так и не распаковала. Доставай!"
    else:
        nyra "Я уже съела весь обед из столовой. Даже крошек не осталось."
        $ inventory_add("student_lunch", allow_overflow=True)
        momo "Тогда держи мою запасную порцию. Хорошо, что я взяла с собой две!"
    window hide
    call screen nyra_inventory(tutorial_food="student_lunch")
    while not _return:
        call screen nyra_inventory(tutorial_food="student_lunch")
    $ quest_complete_story("momo_guild_breakfast")
    $ quest_begin_story("academy_story_alchemy")
    window auto
    if academy_attendable_slot() and academy_attendable_slot()[2] == "alchemy":
        momo "Вот теперь идём в академию. Первой у нас алхимия!"
    else:
        momo "Заглянем в академию и сверимся с расписанием. Алхимию можно пройти во вторник или в четверг."
    $ world_state["current_location"] = "academy_courtyard"
    jump academy_location

screen breakfast_journal():
    modal True
    zorder 156
    $ panel = (2180, 1250) if renpy.variant("touch") else (2020, 1170)
    use nyra_player_panel(_("Журнал заданий"), _("Закрыть"), Return(True), panel, close_id="quest_board_close"):
        use academy_quest_contents(panel, journal=True)
