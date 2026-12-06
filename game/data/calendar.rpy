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

define calendar_days_per_month = 30

init python:
    def calendar_start_day(day, month):
        changed = (game_calendar["day"], game_calendar["month"]) != (day, month)
        game_calendar.update(day=day, month=month, time_of_day="morning")
        if changed:
            energy_reset_day()

    def calendar_sleep_until(day, month):
        calendar_start_day(day, month)
        energy_restore(energy_capacity)
        change_player_hp(player.get("max_hp", player_start_max_hp))
        change_player_mp(player.get("max_mp", player_start_max_mp))

    def calendar_sleep_next_day():
        day = game_calendar["day"] + 1
        month = game_calendar["month"]
        if day > calendar_days_per_month:
            day = 1
            month += 1
        calendar_sleep_until(day, month)
