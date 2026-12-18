define academy_daily_lesson_xp = 20

default academy_last_lesson_date = None

init python:
    def training_open_practice():
        if "training_grounds" not in world_state["unlocked_locations"]:
            world_state["unlocked_locations"].append("training_grounds")

    def academy_finish_daily_lesson():
        global academy_last_lesson_date
        date = (game_calendar["day"], game_calendar["month"])
        if academy_last_lesson_date == date:
            return 0, 0

        academy_last_lesson_date = date
        return gain_player_exp(academy_daily_lesson_xp)
