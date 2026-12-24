define aurelia_toy_quest = "aurelia_lost_toy"
define aurelia_search_quest = "aurelia_missing_child"

default aurelia_toy_refusals = 0
default aurelia_toy_offer_day = None
default aurelia_toy_retry_day = None

init python:
    def aurelia_journal_quest():
        if quest_current(aurelia_search_quest):
            return aurelia_search_quest
        if quest_current(aurelia_toy_quest):
            return aurelia_toy_quest

    def aurelia_sewer_available():
        quest_id = aurelia_journal_quest()
        return quest_id is not None and quest_status(quest_id) in ("accepted", "progress")

    def aurelia_toy_offer():
        global aurelia_toy_offer_day
        if aurelia_journal_quest():
            return False
        today = calendar_elapsed_days()
        if aurelia_toy_refusals:
            return today >= aurelia_toy_retry_day
        if character_friendship("aurelia") < 50:
            return False
        if aurelia_toy_offer_day == today:
            return False
        aurelia_toy_offer_day = today
        return renpy.random.randrange(100) < 15

    def aurelia_decline_toy():
        global aurelia_toy_refusals, aurelia_toy_retry_day
        aurelia_toy_refusals += 1
        aurelia_toy_retry_day = calendar_elapsed_days() + (2 if aurelia_toy_refusals == 1 else 0)

    def aurelia_complete_quest():
        quest_id = aurelia_journal_quest()
        if quest_id is None or quest_status(quest_id) != "ready":
            return False
        if quest_id == aurelia_toy_quest:
            if not inventory_add("gear_quiet_prayer", source="quest"):
                return False
            character_change_friendship("aurelia", "lost_toy_reward", 15)
        if quest_id == aurelia_search_quest:
            alchemy_learn("spark")
        quest_complete_story(quest_id)
        return True
