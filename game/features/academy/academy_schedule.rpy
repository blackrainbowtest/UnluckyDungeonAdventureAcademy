define academy_weekdays = (
    _("Понедельник"), _("Вторник"), _("Среда"), _("Четверг"),
    _("Пятница"), _("Суббота"), _("Воскресенье"),
)

define academy_lesson_hours = ((9, 10), (11, 12), (14, 15))

define academy_subject_names = {
    "orientation": _("Ориентирование"),
    "magic": _("Основы магии"),
    "monsters": _("Монстроведение"),
    "alchemy": _("Алхимия"),
    "combat": _("Боевая подготовка"),
    "history": _("История академии"),
}

define academy_weekly_schedule = (
    ("orientation", "magic", "monsters"),
    ("alchemy", "combat", "history"),
    ("monsters", "magic", "orientation"),
    ("combat", "alchemy", "monsters"),
    ("orientation", "magic", "combat"),
    (),
    (),
)

define academy_lesson_scenes = {
    "orientation": "academy_daily_lesson",
    "magic": "academy_magic_lesson",
    "monsters": "academy_monsters_lesson",
    "alchemy": "academy_guild_alchemy_lesson",
    "combat": "academy_guild_combat_lesson",
    "history": "academy_guild_history_lesson",
}

default academy_lesson_credit = ()

default academy_orientation_completed = False
default academy_completed_subjects = ()

init python:
    def academy_first_school_day():
        return (game_calendar["day"], game_calendar["month"]) == (2, 1)

    def academy_classmate_available(subject):
        return (subject in academy_completed_subjects and not momo_morning_stage
                and 9 <= game_calendar["hour"] < 15 and academy_current_lesson() is None)

    def academy_current_lesson():
        hour = game_calendar["hour"]
        for (start, end), subject in zip(academy_lesson_hours, academy_weekly_schedule[calendar_weekday()]):
            if start <= hour < end:
                return (start, end, subject)
        return None

    def academy_attendable_slot():
        hour = game_calendar["hour"]
        today = calendar_elapsed_days()
        for (start, end), subject in zip(academy_lesson_hours, academy_weekly_schedule[calendar_weekday()]):
            if hour < end and (today, subject) not in academy_lesson_credit:
                return (start, end, subject)
        return None

    def academy_classroom_lesson(subject):
        if world_state["current_location"] == "academy_classroom":
            lesson = academy_current_lesson()
            if lesson and lesson[2] == subject:
                return lesson
        return None

    def academy_finish_lesson(lesson):
        renpy.store.last_class_day = calendar_elapsed_days()
        global academy_orientation_completed, academy_completed_subjects, academy_lesson_credit
        _start, end, subject = lesson
        xp, points = 0, 0
        today = calendar_elapsed_days()
        credit = (today, subject)
        if credit not in academy_lesson_credit:
            academy_lesson_credit = tuple(entry for entry in academy_lesson_credit if entry[0] == today) + (credit,)
            xp, points = gain_player_exp(academy_daily_lesson_xp)
        if subject == "orientation":
            academy_orientation_completed = True
        if subject not in academy_completed_subjects:
            academy_completed_subjects += (subject,)
        if subject=="alchemy":
            market_refresh_all()
        quest_event("lesson", subject, unique=(calendar_elapsed_days(), subject))
        calendar_set_hour(end)

        name = renpy.translate_string(academy_subject_names[subject])
        message = renpy.translate_string(_("Урок завершён: {subject}")).format(subject=name)
        if xp:
            message += " · " + renpy.translate_string(_("+{amount} XP")).format(amount=xp)
        else:
            message += " · " + renpy.translate_string(_("Опыт за этот урок сегодня уже получен."))
        next_slot = academy_attendable_slot()
        if next_slot:
            message += " · " + renpy.translate_string(_("Звонок! До следующего урока: {hours} ч.")).format(hours=next_slot[0] - end)
        else:
            message += " · " + renpy.translate_string(_("Звонок! Уроки на сегодня закончились."))
        renpy.notify(message)
        academy_update_lesson_quest(subject)
        notify_player_level(points)

    def academy_lunch_is_open():
        return bool(academy_weekly_schedule[calendar_weekday()]) and (
            academy_lesson_hours[1][1] <= game_calendar["hour"] < academy_lesson_hours[2][0]
        )

    def academy_next_lesson():
        today = calendar_weekday()
        hour = game_calendar["hour"]
        for days_ahead in range(len(academy_weekdays) + 1):
            weekday = (today + days_ahead) % len(academy_weekdays)
            for (start, end), subject in zip(academy_lesson_hours, academy_weekly_schedule[weekday]):
                if days_ahead or start > hour:
                    return (weekday, start, end, subject)

    def academy_classroom_status(lesson):
        if not academy_weekly_schedule[calendar_weekday()]:
            return _("Сегодня выходной")
        if lesson:
            return renpy.translate_string(_("Сейчас идёт урок: {subject}")).format(
                subject=renpy.translate_string(academy_subject_names[lesson[2]])
            )

        hour = game_calendar["hour"]
        if hour < academy_lesson_hours[0][0]:
            return _("Занятия ещё не начались")
        if hour < academy_lesson_hours[1][0]:
            return _("Короткая перемена")
        if hour < academy_lesson_hours[2][0]:
            return _("Обеденная перемена")
        return _("Свободное время")


label academy_attend_lesson:
    $ upcoming_lesson = academy_attendable_slot()
    if world_state["current_location"] != "academy_classroom" or upcoming_lesson is None:
        jump academy_location
    $ calendar_set_hour(upcoming_lesson[0])
    jump expression academy_lesson_scenes[upcoming_lesson[2]]

init python:
    def academy_update_lesson_quest(subject):
        key = "academy_story_" + subject
        if not quest_current(key) or quest_status(key) != "ready":
            return
        tracked = quest_tracked == key
        quest_complete_story(key)
        next_slot = academy_attendable_slot()
        # В другой день недели следующий урок в расписании может быть из другой цепочки.
        if subject in ("alchemy", "combat"):
            following = "combat" if subject == "alchemy" else "history"
            quest_begin_story("academy_story_" + following, track=tracked)
        elif next_slot and not (subject == "magic" and momo_morning_stage == "magic_lesson"):
            quest_begin_story("academy_story_" + next_slot[2], track=tracked)
        elif subject == "history" and tracked:
            quest_track(guild_herb_order)
