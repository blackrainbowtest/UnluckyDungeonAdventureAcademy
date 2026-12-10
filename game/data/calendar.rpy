define calendar_period_start_hours = {
    "morning": 6,
    "day": 12,
    "evening": 18,
    "night": 22,
}

default game_calendar = {
    "day": 1,
    "month": 1,
    "hour": calendar_period_start_hours["morning"],
    "time_of_day": "morning",
}

define calendar_period_names = {
    "morning": _("Утро"),
    "day": _("{#time_of_day}День"),
    "evening": _("Вечер"),
    "night": _("Ночь"),
}

define calendar_days_per_month = 30
define calendar_sleep_cutoff_hour = 8

init python:
    def _calendar_period_for_hour(hour):
        for period in reversed(calendar_period_start_hours):
            if hour >= calendar_period_start_hours[period]:
                return period
        return "night"

    def _calendar_set_datetime(day, month, hour):
        changed = (game_calendar["day"], game_calendar["month"]) != (day, month)
        game_calendar.update(day=day, month=month, hour=hour, time_of_day=_calendar_period_for_hour(hour))
        if changed:
            energy_reset_day()
            dungeon_reset_day()

    def _calendar_next_date():
        day = game_calendar["day"] + 1
        month = game_calendar["month"]
        if day > calendar_days_per_month:
            return 1, month + 1
        return day, month

    def calendar_set_period(period):
        calendar_set_hour(calendar_period_start_hours[period])

    def calendar_set_hour(hour):
        _calendar_set_datetime(game_calendar["day"], game_calendar["month"], hour)

    def calendar_weekday():
        # Day 2 of the first month is Monday (index 0).
        elapsed_days = (game_calendar["month"] - 1) * calendar_days_per_month + game_calendar["day"] - 2
        return elapsed_days % 7

    def calendar_advance_hour():
        hour = game_calendar["hour"] + 1
        if hour == 24:
            day, month = _calendar_next_date()
            _calendar_set_datetime(day, month, 0)
        else:
            calendar_set_hour(hour)

    def calendar_can_sleep():
        hour = game_calendar["hour"]
        return hour >= calendar_period_start_hours["evening"] or hour < calendar_sleep_cutoff_hour

    def calendar_start_day(day, month):
        _calendar_set_datetime(day, month, calendar_period_start_hours["morning"])

    def calendar_sleep_until(day, month):
        calendar_start_day(day, month)
        energy_restore(energy_capacity)
        change_player_hp(player.get("max_hp", player_start_max_hp))
        change_player_mp(player.get("max_mp", player_start_max_mp))

    def calendar_sleep_next_day():
        calendar_sleep_until(*_calendar_next_date())

    def _calendar_migrate_save():
        if "hour" not in game_calendar:
            calendar_set_period(game_calendar["time_of_day"])
            renpy.block_rollback()

    config.after_load_callbacks.append(_calendar_migrate_save)
