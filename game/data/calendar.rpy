default game_calendar = {
    "day": 1,
    "month": 1,
    "time_of_day": "morning",
}

define calendar_period_names = {
    "morning": _("Утро"),
    "day": _("{#time_of_day}День"),
    "evening": _("Вечер"),
    "night": _("Ночь"),
}

init python:
    def calendar_start_day(day, month):
        changed = (game_calendar["day"], game_calendar["month"]) != (day, month)
        game_calendar.update(day=day, month=month, time_of_day="morning")
        if changed:
            energy_reset_day()
