define distinct_quest_events = {"menu": "cook", "species": "kill"}
default quest_runs = {}
default quest_tracked = None
default quest_clock_high = -1
default quest_last_location = None
default quest_seen_events = {}

define quest_terminal_states = ("claimed", "failed", "cancelled")
define quest_live_objectives = ("possess", "deliver", "mastery", "level", "friendship")

init python:
    def quest_now():
        return max(quest_clock_high, calendar_elapsed_days() * 24 + game_calendar["hour"])

    def quest_period(definition, now):
        day = now // 24
        repeat = definition.get("repeat")
        if repeat == "weekly":
            return (day - 1) // 7  # The first in-game Monday is day two.
        if repeat in ("daily", "repeatable"):
            return day
        return 0

    def quest_hours_left(quest_id, run):
        now = quest_now()
        deadline = run["deadline"]
        definition = quest_definitions[quest_id]
        if quest_status(quest_id, run) != "ready" and definition.get("period_policy", "expire") == "expire":
            repeat = definition.get("repeat")
            period = run["period"]
            boundary = ((period + 1) * 7 + 1) * 24 if repeat == "weekly" else (period + 1) * 24
            if repeat:
                deadline = boundary if deadline is None else min(deadline, boundary)
        return max(0, deadline - now) if deadline is not None else None

    def quest_current(quest_id):
        runs = quest_runs.get(quest_id, ())
        return runs[-1] if runs else None

    def quest_completed(quest_id):
        return any(run["state"] == "claimed" for run in quest_runs.get(quest_id, ()))

    def quest_archived(quest_id):
        return next((run for run in reversed(quest_runs.get(quest_id, ()))
                     if run["state"] in quest_terminal_states), None)

    def quest_allowed(quest_id, accepting=False, story=False):
        definition = quest_definitions[quest_id]
        if not all(quest_completed(key) for key in definition.get("requires", ())):
            return False
        if definition.get("hidden") and not story and not any(quest_id in quest_definitions[key].get("rewards", {}).get("unlock", ())
                                                and quest_completed(key) for key in quest_definitions):
            return False
        condition = definition.get("available")
        accept_condition = definition.get("accept_if") if accepting else None
        return (condition is None or condition()) and (accept_condition is None or accept_condition())

    def quest_progress(quest_id, index, run=None):
        if run is None:
            run = quest_current(quest_id)
        if run is None:
            return 0
        kind, subject, amount = quest_definitions[quest_id]["objectives"][index]
        if subject == "queen_eye" and spider_pact:
            subject = "queen_pact"
        count = run["progress"].get(index, 0)
        if run["state"] not in quest_terminal_states and kind in quest_live_objectives:
            if kind == "deliver":
                count = inventory_transferable_count(subject)
            elif kind == "possess":
                count = inventory_count(subject)
            elif kind == "mastery":
                count = kitchen_mastery(subject)
            elif kind == "level":
                count = player.get("level", 1)
            elif kind == "friendship":
                count = character_friendship(subject)
        return min(amount, count)

    def quest_delivery(definition):
        delivered = {}
        for kind, item, count in definition["objectives"]:
            if kind == "deliver":
                if item=="queen_eye" and spider_pact:
                    item = "queen_pact"
                delivered[item] = delivered.get(item, 0) + count
        return delivered

    def quest_status(quest_id, run=None):
        if run is None:
            run = quest_current(quest_id)
        definition = quest_definitions[quest_id]
        if run is not None:
            if run["state"] in quest_terminal_states:
                return run["state"]
            progress = [quest_progress(quest_id, index, run) for index in range(len(definition["objectives"]))]
            if (all(count >= objective[2] for count, objective in zip(progress, definition["objectives"]))
                    and all(inventory_transferable_count(item) >= count for item, count in quest_delivery(definition).items())):
                return "ready"
            return "progress" if any(progress) else "accepted"
        return "available" if quest_allowed(quest_id) else "locked"

    def quest_can_accept(quest_id, story=False):
        definition = quest_definitions[quest_id]
        run = quest_current(quest_id)
        if not quest_allowed(quest_id, accepting=True, story=story):
            return False
        return (run is None or run["state"] == "cancelled"
                or (definition.get("repeat") and run["state"] in quest_terminal_states
                    and run["period"] != quest_period(definition, quest_now())))

    def quest_accept(quest_id, story=False):
        if not quest_can_accept(quest_id, story=story):
            return
        quest_refresh_clock()
        definition = quest_definitions[quest_id]
        now = quest_now()
        duration = definition.get("time_limit_hours")
        runs = quest_runs.setdefault(quest_id, [])
        if runs and runs[-1]["state"] == "cancelled" and runs[-1]["period"] == quest_period(definition, now):
            runs.pop()
        runs.append({
            "rewards":quest_reward(quest_id),
            "state": "accepted", "period": quest_period(definition, now), "progress": {},
            "deadline": now + duration if duration else None,
        })
        action_cue("accepted")
        renpy.retain_after_load()

    def quest_begin_story(quest_id, track=True):
        if quest_can_accept(quest_id, story=True):
            quest_accept(quest_id, story=True)
            renpy.notify(renpy.translate_string(_("Новое задание: {name}")).format(name=quest_name(quest_id)))
        if track:
            quest_track(quest_id)

    def quest_complete_story(quest_id):
        if quest_status(quest_id) != "ready":
            return
        quest_close_run(quest_id, "claimed")
        if quest_tracked == quest_id:
            quest_track(None)
        quest_event("quest", quest_id)
        quest_refresh_clock()
        renpy.retain_after_load()
        renpy.notify(renpy.translate_string(_("Задание выполнено: {name}")).format(name=quest_name(quest_id)))

    def quest_close_run(quest_id, state):
        run = quest_current(quest_id)
        for index in range(len(quest_definitions[quest_id]["objectives"])):
            run["progress"][index] = quest_progress(quest_id, index, run)
        run["state"] = state
        if state in ("claimed", "failed"):
            action_cue(state, "quest_fx")

    def quest_can_cancel(quest_id):
        definition = quest_definitions[quest_id]
        run = quest_current(quest_id)
        return (definition["category"] != "main" and definition["source"] != "story"
                and run is not None and run["state"] == "accepted")

    def quest_cancel(quest_id):
        if quest_can_cancel(quest_id):
            quest_close_run(quest_id, "cancelled")
            if quest_tracked == quest_id:
                quest_track(None)
            renpy.retain_after_load()

    def quest_track(quest_id):
        global quest_tracked
        if quest_id is None or quest_status(quest_id) in ("accepted", "progress", "ready"):
            quest_tracked = quest_id
            renpy.retain_after_load()

    def quest_waiting_for_departure(quest_id):
        return (quest_id == guild_herb_order and quest_status(quest_id) in ("accepted", "progress")
                and not beginner_forest_can_leave())

    def quest_waypoint():
        if quest_tracked=="shelter_flower" and shelter.get("grave")=="flower":
            return "bus_stop"
        if not quest_tracked or director_waiting(quest_tracked) or quest_waiting_for_departure(quest_tracked):
            return None
        definition = quest_definitions[quest_tracked]
        if quest_status(quest_tracked) == "ready":
            if quest_tracked in (aurelia_toy_quest, aurelia_search_quest):
                return character_current_room("aurelia") if not aurelia_dark_aspect() else None
            if definition["source"]=="academy_board" and definition.get("location") in (None,"quest_board"):
                return "academy_hall"
            return definition.get("location")
        if quest_tracked=="guild_web_nest" and web_stage in ("evening","books","brief"):
            return "academy_guild" if web_stage=="brief" else "dormitory_5"
        if world_state["current_location"] == "bus_stop" and definition.get("stop_button"):
            return "bus_stop"
        if world_state["current_location"] == "beginner_forest" and definition.get("forest_button"):
            return "beginner_forest"
        for index, (kind, subject, amount) in enumerate(definition["objectives"]):
            if quest_progress(quest_tracked, index) >= amount:
                continue
            if kind == "visit":
                return subject
            if kind == "talk" and subject in character_schedules:
                return character_current_room(subject)
            return definition.get("waypoint")
        return None

    def quest_local_action(location):
        waypoint = quest_waypoint()
        if waypoint is None:
            return None
        definition = quest_definitions[quest_tracked]
        if quest_status(quest_tracked) == "ready" and definition["source"] == "academy_board" and not definition.get("ready_button"):
            return {"academy_hall": "academy_order", "quest_board": "academy_route_order"}.get(location)
        if waypoint != location:
            return None
        if quest_tracked=="shelter_flower" and waypoint=="bus_stop":
            return "shelter_grave"
        if quest_tracked=="guild_web_nest" and web_stage in ("evening","books","brief"):
            return "guild_liriel" if web_stage=="brief" else "room_bed"
        if location == "bus_stop" and definition.get("stop_button"):
            return definition["stop_button"]
        if location == "beginner_forest" and definition.get("forest_button"):
            return definition["forest_button"]
        if quest_status(quest_tracked) == "ready" and definition.get("ready_button"):
            return definition["ready_button"]
        if quest_status(quest_tracked) == "ready" and quest_tracked in (aurelia_toy_quest, aurelia_search_quest):
            return "academy_lunch_sit" if location == "dining_hall" else "aurelia_visit"
        for index, (kind, subject, amount) in enumerate(definition["objectives"]):
            if quest_progress(quest_tracked, index) < amount:
                return subject + "_visit" if kind == "talk" and subject else definition.get("waypoint_button")
        return None

    def quest_next_step(location):
        target = quest_waypoint()
        if target is None or target == location:
            return None
        visited = {location}
        frontier = [(location, None)]
        for current, first in frontier:
            options = [destination for _, _, destination, enabled, _ in academy_travel_options(current) if enabled]
            if current == "academy_courtyard":
                options.extend(location_database[key].get("map_destination", key)
                               for key in academy_courtyard_destinations if academy_location_available(key))
            for destination in options:
                if destination in visited:
                    continue
                visited.add(destination)
                next_step = first or destination
                if destination == target:
                    return next_step
                frontier.append((destination, next_step))
        return None

    def quest_refresh_clock():
        global quest_clock_high
        now = quest_now()
        quest_clock_high = now
        for publication_id in quest_definitions:
            quest_publish(publication_id)
        for quest_id, runs in quest_runs.items():
            if quest_id not in quest_definitions or not runs:
                continue
            run = runs[-1]
            if run["state"] != "accepted":
                continue
            definition = quest_definitions[quest_id]
            expired = run["deadline"] is not None and now >= run["deadline"]
            period_changed = run["period"] != quest_period(definition, now)
            if expired or (period_changed and definition.get("period_policy", "expire") == "expire"
                           and quest_status(quest_id, run) != "ready"):
                quest_close_run(quest_id, "failed")
                if quest_tracked == quest_id:
                    quest_track(None)

    def quest_event(kind, subject=None, amount=1, unique=None):
        if unique is not None:
            event_id = (kind, subject, unique)
            if event_id in quest_seen_events:
                return
            quest_seen_events[event_id] = True
        achievement_event(kind, subject, amount)
        league_add(kind)
        if not quest_runs or amount <= 0:
            return
        for quest_id, runs in quest_runs.items():
            if quest_id not in quest_definitions or not runs or runs[-1]["state"] != "accepted":
                continue
            run = runs[-1]
            quest_bonus_event(run,kind,subject,amount)
            definition = quest_definitions[quest_id]
            for index, (goal, target, required) in enumerate(definition["objectives"]):
                count = run["progress"].get(index, 0)
                if count >= required:
                    continue
                if definition.get("ordered") and index and quest_progress(quest_id, index-1, run) < definition["objectives"][index-1][2]:
                    break
                distinct = distinct_quest_events.get(goal)
                if distinct:
                    if kind != distinct or not subject:
                        continue
                    seen = run.setdefault("distinct", {}).setdefault(index, [])
                    if subject in seen:
                        continue
                    seen.append(subject)
                    run["progress"][index] = len(seen)
                elif goal != kind or goal in quest_live_objectives or (target is not None and target != subject):
                    continue
                else:
                    run["progress"][index] = min(required, count + amount)
                if not renpy.music.is_playing(channel="notice_fx"):
                    action_cue("journal", volume=.35)

    def quest_visit(location_id):
        global quest_last_location
        if quest_last_location != location_id:
            quest_last_location = location_id
            quest_event("visit", location_id)

    def quest_claim(quest_id):
        quest_refresh_clock()
        if quest_status(quest_id) != "ready":
            return
        definition = quest_definitions[quest_id]
        rewards = quest_reward(quest_id,quest_current(quest_id))
        delivered = quest_delivery(definition)
        items = rewards.get("items", {})
        if not inventory_can_exchange(delivered, items):
            renpy.notify(_("Освободи место для награды или проверь предметы для сдачи."))
            return
        quest_close_run(quest_id, "claimed")
        if definition["source"] == "guild_board" and world_state["current_location"] == "academy_guild":
            renpy.store.liriel_farewell_pending = True
        if quest_tracked == quest_id:
            quest_track(None)
        for item, count in delivered.items():
            inventory_remove(item, count)
        for item, amount in items.items():
            inventory_add(item, amount,source="quest",instance=rewards.get("instances",{}).get(item))
        inventory_gain_gold(rewards.get("gold", 0))
        reference = player["level"]
        earned_xp, points = gain_player_exp(rewards.get("xp", 0))
        bonus_xp = quest_pay_bonus(quest_current(quest_id)) or 0
        bonuses = companion_gain(squad_members, earned_xp + bonus_xp, reference)
        notify_player_level(points)
        for dish in rewards.get("recipes", ()):
            kitchen_learned_recipes[dish] = True
        for npc, amount in rewards.get("friendship", {}).items():
            activity = "quest:{}:{}".format(quest_id, len(quest_runs[quest_id]))
            character_change_friendship(npc, activity, amount)
        if quest_id == "academy_library_dust":
            academy_unlock_location("library")
        quest_event("quest", quest_id)
        quest_refresh_clock()
        renpy.retain_after_load()
        renpy.notify(renpy.translate_string(definition.get("outcome", _("Награда получена."))))
        notify_catchup(bonuses)
