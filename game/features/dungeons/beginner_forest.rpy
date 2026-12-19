default beginner_forest_herb_sites = ()
default beginner_forest_stream_passed = False
default beginner_forest_stream_fought = False
default beginner_spider_signs_outcome = None
define beginner_forest_fare = 20

init python:
    def beginner_forest_can_travel():
        return (inventory_has("guild_exit_permit")
                and (beginner_forest_can_leave() or guild_watchpost_can_leave()
                     or guild_forest_contract_can_leave(guild_spider_order)))

    def beginner_forest_buy_ride():
        if (world_state["current_location"] != "bus_stop" or not beginner_forest_can_travel()
                or inventory["gold"] < beginner_forest_fare):
            return False
        inventory_spend_gold(beginner_forest_fare)
        world_state["current_location"] = "beginner_forest"
        return True

    def beginner_forest_can_leave():
        return (quest_current(guild_herb_order) and quest_status(guild_herb_order) in ("accepted", "progress")
                and calendar_elapsed_days() >= 2 and 12 <= game_calendar["hour"] < 18)

    def beginner_forest_gather(site):
        global beginner_forest_herb_sites
        if (site in ("edge", "sunny", "shade") and site not in beginner_forest_herb_sites
                and (site == "edge" or beginner_forest_stream_passed) and inventory_add("silverleaf")):
            beginner_forest_herb_sites += (site,)
            quest_event("gather", "silverleaf")
            return True
        return False
