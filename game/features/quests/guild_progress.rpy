define guild_herb_order = "guild_silverleaf_order"
define guild_beetle_order = "guild_watchpost_order"
define guild_spider_order = "guild_missing_signs"

default guild_registered = False
default guild_herb_report = None

init python:
    def guild_issue_exit_permit():
        return guild_registered and (inventory_has("guild_exit_permit") or inventory_add("guild_exit_permit"))

    def guild_watchpost_can_leave():
        return guild_forest_contract_can_leave(guild_beetle_order)

    def guild_forest_contract_can_leave(quest_id):
        return (quest_current(quest_id) and quest_status(quest_id) == "accepted"
                and 12 <= game_calendar["hour"] < 18)

    def guild_can_register():
        return day_01_completed and calendar_elapsed_days() >= 1 and not guild_registered and game_calendar["hour"] < 22 and (
            calendar_elapsed_days() > 1 or game_calendar["hour"] >= 15)

    def guild_rank():
        if not guild_registered:
            return None
        if not quest_completed(guild_herb_order):
            return "F"
        ranks = tuple(entry["rank"] for enemy, entry in encyclopedia_monsters.items() if monster_victories(enemy))
        if sum(rank in ("E", "D") for rank in ranks) < 2:
            return "E"
        if starter_cave_medium_cleared and sum(rank in ("D", "C") for rank in ranks) >= 3:
            return "C"
        return "D"

    def guild_cave_difficulty_allowed(difficulty):
        return (difficulty == 1 or (difficulty == 2 and guild_rank() in ("D", "C"))
                or (difficulty == 3 and guild_rank() == "C"))
