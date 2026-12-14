# Saved state uses event IDs rather than labels or references to the catalog.
default alive_roll_day = -1
default alive_checked = set()
default alive_event_day = -1
default alive_last_seen = {}
default alive_event_progress = {}

define alive_base_chance = 5
define alive_max_chance = 12

init python:
    def alive_index_events(events):
        by_location = {}
        for event_id, event in events.items():
            for location in event["locations"]:
                by_location.setdefault(location, []).append(event_id)
        return by_location

    def alive_available_events(location, day, present):
        available = []
        for event_id in alive_events_by_location.get(location, ()):
            event = alive_events[event_id]
            if day < alive_last_seen.get(event_id, -event["cooldown"]) + event["cooldown"]:
                continue
            if len(present) < event.get("min_present", 0) or not present.issuperset(event.get("present", ())):
                continue
            if event["condition"]():
                available.append(event_id)
        return available

    def alive_pick_event(location):
        global alive_roll_day, alive_event_day
        if not day_01_completed or location not in alive_events_by_location:
            return None
        day = calendar_elapsed_days()
        if day <= alive_event_day or (day < 2 and not day_02_after_classes_done):
            return None
        # Keep a single day's checks and avoid fresh rolls if the clock moves backward.
        if day < alive_roll_day:
            return None
        if day > alive_roll_day:
            alive_roll_day = day
            alive_checked.clear()
        check = (location, game_calendar["hour"])
        if check in alive_checked:
            return None

        present = {npc_id for npc_id in character_schedules if character_current_room(npc_id) == location}
        available = alive_available_events(location, day, present)
        if not available:
            return None

        alive_checked.add(check)
        chance = min(alive_max_chance, alive_base_chance + max(0, len(present) - 1) * 3)
        if renpy.random.randint(1, 100) > chance:
            return None

        event_id = renpy.random.choice(available)
        alive_event_day = day
        alive_last_seen[event_id] = day
        return alive_events[event_id]["label"]

define 20 alive_events_by_location = alive_index_events(alive_events)
