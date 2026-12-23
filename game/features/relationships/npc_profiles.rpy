define character_friend_threshold = 60
define character_relationship_levels = (
    (85, _("Лучшие друзья")), (character_friend_threshold, _("Друзья")), (30, _("Приятели")),
    (10, _("Знакомые")), (0, _("Незнакомые")),
)
define character_gift_points = {"liked": 6, "neutral": 2, "disliked": -4}
define character_heart = "images/ui/relationships/heart.webp"

default npc_action_dates = {}
default character_tasted_food = {}

define character_extra_food_tastes = {
    "momo": {"baked_apple": "liked", "lemon": "disliked"},
    "aurelia": {"mushroom_stew": "liked", "berry_preserves": "disliked"},
    "ironclad": {"hunter_pita": "liked", "mint_lemonade": "disliked"},
}

define character_new_food_replies = {
    "momo": {
        "liked": _("Ой, какое вкусное! Запомни, в следующий раз я попрошу добавки."),
        "disliked": _("Спасибо, что поделилась. В другой раз мне лучше что-нибудь другое."),
    },
    "aurelia": {
        "liked": _("Как вкусно, Найра. Если ещё будешь готовить, позови меня."),
        "disliked": _("Спасибо, что предложила. Мне этот вкус не по душе."),
    },
    "ironclad": {
        "liked": _("Вот это удачная проба. Ещё порцию я бы взяла и завтра."),
        "disliked": _("Не моё. В другой раз оставь себе, а я возьму что-нибудь другое."),
    },
}

init python:
    def character_friendship(npc_id):
        initial = 40 if npc_id == "momo" else (15 if npc_id == "aurelia" and day_02_aurelia_met else 0)
        return player_contacts.get(npc_id, {}).get("friendship", initial)

    def character_can_act(npc_id, activity):
        dates = momo_action_dates if npc_id == "momo" else npc_action_dates.get(npc_id, {})
        return dates.get(activity) != (game_calendar["day"], game_calendar["month"])

    def character_change_friendship(npc_id, activity, amount):
        if not character_can_act(npc_id, activity):
            return
        previous = character_friendship(npc_id)
        current = previous + character_friendship_delta(npc_id, amount)
        if npc_id == "momo":
            day01_add_momo_contact()
        player_contacts.setdefault(npc_id, {})["friendship"] = current
        dates = momo_action_dates if npc_id == "momo" else npc_action_dates.setdefault(npc_id, {})
        dates[activity] = (game_calendar["day"], game_calendar["month"])
        if activity == "talk":
            quest_event("talk", npc_id)
        if current != previous:
            achievement_event("friendship", npc_id)
            renpy.show_screen("character_relationship_change", current - previous)

    def character_friendship_delta(npc_id, amount):
        if amount > 0:
            amount += daily_food_bonuses.get("friendship", 0)
        current = character_friendship(npc_id)
        return max(0, min(100, current + amount)) - current

    def character_known_food_affinity(npc_id, item_id):
        return character_tasted_food.get(npc_id, {}).get(item_id)

    def character_note_food(npc_id, item_id, affinity):
        character_tasted_food.setdefault(npc_id, {})[item_id] = affinity

    def character_food_affinity(npc_id, item_id):
        profile = character_profiles[npc_id]
        if item_id in profile["likes"]:
            return "liked"
        if item_id in profile["dislikes"]:
            return "disliked"
        return character_extra_food_tastes.get(npc_id, {}).get(item_id, "neutral")

    def character_profile_portrait(npc_id):
        portrait = npc_dialogue_portraits.get(npc_id)
        if portrait and renpy.loadable(portrait):
            return portrait
        sprite = "images/characters/{0}/sprites/{0}_neutral.webp".format(npc_id)
        return sprite if renpy.loadable(sprite) else None

init python:
    def forge_initial_friendship():
        strength = nyra_starting_strength
        if strength is None:
            strength = player["stats"]["atk"] + player["stats"]["vit"]
        return min(25, 5 + 4 * max(0, strength - 10))


default character_visit_counts = {}

init python:
    def character_visit_count(npc_id, kind, advance=False):
        context = (calendar_elapsed_days(), world_state["current_location"])
        record = character_visit_counts.get(npc_id, {})
        counts = record.get("counts", {}) if record.get("context") == context else {}
        count = counts.get(kind, 0)
        if advance:
            count += 1
            character_visit_counts[npc_id] = {"context": context, "counts": dict(counts, **{kind: count})}
        return count

    def character_visit_is_busy(npc_id):
        return character_visit_count(npc_id, "farewell") >= 2

    def character_visit_farewell(npc_id):
        character_visit_count(npc_id, "farewell", advance=True)
