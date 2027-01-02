define character_friend_threshold = 60
define character_relationship_levels = (
    (85, _("Лучшие друзья")), (character_friend_threshold, _("Друзья")), (30, _("Приятели")),
    (10, _("Знакомые")), (0, _("Незнакомые")),
)
define character_gift_points = {"liked": 6, "neutral": 2, "disliked": -4}
define character_heart = "images/ui/relationships/heart.webp"

default npc_action_dates = {}
default character_tasted_food = {}
default character_reply_queues = {}

init python:
    def character_reply(npc_id, group, affinity):
        profile = character_registry[npc_id]["profile"]
        if not profile[group][affinity]:
            group = "replies"
        variants = profile[group][affinity]
        if npc_id == "embertail":
            variants += ember_food_extra[affinity]
        key = (npc_id, group, affinity)
        previous, pending = character_reply_queues.get(key, (None, ()))
        if not pending:
            order = list(variants)
            renpy.random.shuffle(order)
            if len(order) > 1 and order[0] == previous:
                order[0], order[1] = order[1], order[0]
            pending = tuple(order)
        line = pending[0]
        character_reply_queues[key] = (line, pending[1:])
        return line

    def character_food_reply(npc_id, item_id, affinity):
        profile = character_registry[npc_id]["profile"]
        if npc_id == "aurelia" and aurelia_dark_aspect():
            group = "night_replies"
        elif item_id in profile["extra_food_tastes"]:
            group = "new_food_replies"
        else:
            group = "replies"
        return character_reply(npc_id, group, affinity)


init python:
    def character_accepts_delivery(npc_id):
        return (npc_id in character_profiles and npc_id not in ("momo", "aurelia", "ironclad")
                and nyra_character_has_met(npc_id) and squad_battle is None)

    def character_give_food(npc_id, item_id):
        if (npc_id not in character_profiles or not character_can_act(npc_id, "gift")
                or not item_database.get(item_id, {}).get("edible")
                or not inventory_has(item_id)):
            return None
        if npc_id in squad_members and npc_id in squad_roles:
            if not inventory_consume_food(item_id, eater=npc_id):
                return None
            affinity = character_known_food_affinity(npc_id, item_id)
        elif not inventory_take_portion(item_id):
            return None
        else:
            meal_fx(item_id)
            affinity = character_food_affinity(npc_id, item_id)
            character_note_food(npc_id, item_id, affinity)
        if affinity == "liked":
            quest_event("favorite_gift", npc_id)
        line = character_food_reply(npc_id, item_id, affinity)
        points = character_gift_points[affinity]
        if npc_id == "momo":
            bond = momo_change_friendship("gift", points)
        else:
            character_change_friendship(npc_id, "gift", points)
            bond = False
        return affinity, line, bond

    def character_send_food(npc_id, item_id):
        if not character_accepts_delivery(npc_id):
            return
        result = character_give_food(npc_id, item_id)
        renpy.hide_screen("character_food_picker")
        if result:
            renpy.show_screen("character_gift_reply", npc_id=npc_id, line=result[1])
            renpy.retain_after_load()

    def character_friendship(npc_id):
        initial = 40 if npc_id == "momo" else (15 if npc_id == "aurelia" and day_02_aurelia_met else 0)
        return player_contacts.get(npc_id, {}).get("friendship", initial)

    def character_can_act(npc_id, activity):
        dates = npc_action_dates.get(npc_id, {})
        return dates.get(activity) != (game_calendar["day"], game_calendar["month"])

    def character_change_friendship(npc_id, activity, amount):
        if not character_can_act(npc_id, activity):
            return
        previous = character_friendship(npc_id)
        current = previous + character_friendship_delta(npc_id, amount)
        player_contacts.setdefault(npc_id, {})["friendship"] = current
        dates = npc_action_dates.setdefault(npc_id, {})
        dates[activity] = (game_calendar["day"], game_calendar["month"])
        if activity == "gift":
            action_cue("gift", "gift_fx", .42)
        if activity == "talk":
            quest_event("talk", npc_id)
        if current != previous:
            achievement_event("friendship", npc_id)
            action_cue("friend" if current > previous else "dislike")
            show_friendship_change(npc_id, current - previous)

    def show_friendship_change(npc_id, amount):
        if amount:
            # Start a fresh timer even when two changes arrive in one interaction.
            renpy.hide_screen("character_relationship_change", immediately=True)
            renpy.show_screen("character_relationship_change", amount, npc_id, character_friendship(npc_id))

    def character_friendship_delta(npc_id, amount):
        if amount > 0:
            amount += max(daily_food_bonuses.get("friendship", 0), meal_effects(npc_id).get("friendship", 0))
        current = character_friendship(npc_id)
        return max(0, min(100, current + amount)) - current

    def character_known_food_affinity(npc_id, item_id):
        return character_tasted_food.get(npc_id, {}).get(item_id)

    def character_note_food(npc_id, item_id, affinity):
        character_tasted_food.setdefault(npc_id, {})[item_id] = affinity

    def character_food_affinity(npc_id, item_id):
        profile = character_registry[npc_id]["profile"]
        if item_id in profile["likes"]:
            return "liked"
        if item_id in profile["dislikes"]:
            return "disliked"
        return profile["extra_food_tastes"].get(item_id, "neutral")

init python:
    def forge_initial_friendship():
        strength = nyra_starting_strength
        if strength is None:
            strength = player["stats"]["atk"] + player["stats"]["vit"]
        base = role_stats(player["role"])
        return min(25, 5 + 4 * max(0, strength - base["atk"] - base["vit"]))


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
