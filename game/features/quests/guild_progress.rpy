define guild_herb_order = "guild_silverleaf_order"
define guild_beetle_order = "guild_watchpost_order"
define guild_spider_order = "guild_missing_signs"

define guild_rank_steps = ("F", "E", "D", "C")
define guild_promotions = {"F": (4, 20), "E": (10, 50), "D": (16, 100)}

default guild_registered = False
default nyra_guild_rank = "F"
default guild_rank_baseline = 0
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
        return nyra_guild_rank if guild_registered else None

    def guild_completed_contracts(minimum="F"):
        rank_index = guild_rank_steps.index(minimum)
        return sum(
            run["state"] == "claimed"
            for key, definition in quest_definitions.items()
            if definition.get("guild_rank") and guild_rank_steps.index(definition["guild_rank"]) >= rank_index
            for run in quest_runs.get(key, ())
        )

    def guild_promotion_ready():
        rank = guild_rank()
        promotion = guild_promotions.get(rank)
        if promotion is None:
            return False
        needed, fee = promotion
        return guild_completed_contracts(rank) - guild_rank_baseline >= needed and inventory["gold"] >= fee

    def guild_promote():
        global nyra_guild_rank, guild_rank_baseline
        if world_state["current_location"] != "academy_guild" or not guild_promotion_ready():
            return
        rank = guild_rank()
        inventory_spend_gold(guild_promotions[rank][1])
        nyra_guild_rank = guild_rank_steps[guild_rank_steps.index(rank) + 1]
        guild_rank_baseline = guild_completed_contracts(nyra_guild_rank)
        quest_refresh_clock()
        renpy.notify(renpy.translate_string(_("Ранг гильдии повышен до {rank}.")).format(rank=nyra_guild_rank))

    def guild_contract_available(rank):
        return bool(guild_rank() and guild_rank_steps.index(guild_rank()) >= guild_rank_steps.index(rank))

    def guild_cave_difficulty_allowed(difficulty):
        return (difficulty == 1 or (difficulty == 2 and guild_rank() in ("D", "C"))
                or (difficulty == 3 and guild_rank() == "C"))
