default aurelia_night_seen = False
default aurelia_day_followup_seen = False
default aurelia_night_talk_count = 0
default aurelia_day_talk_count = 0
default day_02_aurelia_met = False

init python:
    def aurelia_dark_aspect():
        hour = game_calendar["hour"]
        return hour >= calendar_period_start_hours["evening"] or hour < calendar_period_start_hours["morning"]
