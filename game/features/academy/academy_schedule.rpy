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

default academy_orientation_completed = False
default academy_completed_subjects = ()

init python:
    def academy_first_school_day():
        return (game_calendar["day"], game_calendar["month"]) == (2, 1)

    def academy_current_lesson():
        hour = game_calendar["hour"]
        for (start, end), subject in zip(academy_lesson_hours, academy_weekly_schedule[calendar_weekday()]):
            if start <= hour < end:
                return (start, end, subject)
        return None

    def academy_classroom_lesson(subject):
        if world_state["current_location"] == "academy_classroom":
            lesson = academy_current_lesson()
            if lesson and lesson[2] == subject:
                return lesson
        return None

    def academy_finish_lesson(lesson):
        global academy_orientation_completed, academy_completed_subjects
        _start, end, subject = lesson
        xp, points = 0, 0
        if subject == "orientation":
            academy_orientation_completed = True
            xp, points = academy_finish_daily_lesson()
        elif subject not in academy_completed_subjects:
            academy_completed_subjects += (subject,)
        quest_event("lesson", subject, unique=(calendar_elapsed_days(), subject))
        calendar_set_hour(end)

        name = renpy.translate_string(academy_subject_names[subject])
        message = renpy.translate_string(_("Урок завершён: {subject}")).format(subject=name)
        if xp:
            message += " · " + renpy.translate_string(_("+{amount} XP")).format(amount=xp)
        elif subject == "orientation":
            message += " · " + renpy.translate_string(_("Опыт за этот урок сегодня уже получен."))
        renpy.notify(message)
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
