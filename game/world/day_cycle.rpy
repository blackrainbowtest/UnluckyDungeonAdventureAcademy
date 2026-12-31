init python:
    def _calendar_set_datetime(day, month, hour):
        previous_day = calendar_elapsed_days()
        changed = (game_calendar["day"], game_calendar["month"]) != (day, month)
        game_calendar.update(day=day, month=month, hour=hour, time_of_day=_calendar_period_for_hour(hour))
        if changed:
            days_passed = calendar_elapsed_days() - previous_day
            energy_reset_day()
            player_reset_food()
            if days_passed > 0:
                companion_daily_training(days_passed)
                for day_index in range(days_passed):
                    league_tick(previous_day+day_index+1)
                    if day_index:
                        player_reset_food()
                    satiety_advance_days(1, training_run is not None or starter_cave_run is not None)
                    squad_daily_care()
            dungeon_reset_day()
        quest_refresh_clock()
        if changed:
            market_refresh_all()
            achievement_event("calendar")

    def calendar_sleep_until(day, month):
        calendar_start_day(day, month)
        game_fx('dawn')
        energy_restore(energy_capacity + equipment_bonus("max_energy"))
        change_player_hp(player.get("max_hp", player_start_max_hp))
        change_player_mp(player.get("max_mp", player_start_max_mp))

    def calendar_sleep_next_day():
        calendar_sleep_until(*_calendar_next_date())
