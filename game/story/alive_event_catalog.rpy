define alive_events = {
    "momo_snack": {
        "label": "alive_momo_snack",
        "locations": ("dormitory_5_corridor", "dormitory_5_lounge", "dormitory_5_kitchen"),
        "cooldown": 3,
        "condition": lambda: "momo" in player_contacts and character_friendship("momo") >= 30
            and character_current_room("momo") is not None,
    },
    "lounge_dispute": {
        "label": "alive_lounge_dispute",
        "locations": ("dormitory_5_lounge",),
        "present": ("momo", "aurelia"),
        "cooldown": 4,
        "condition": lambda: day_02_aurelia_met and not aurelia_dark_aspect() and "momo" in player_contacts
            and "lounge_dispute" not in alive_event_progress,
    },
    "aurelia_night_game": {
        "label": "alive_aurelia_night_game",
        "locations": ("dormitory_5_lounge", "dormitory_5_corridor"),
        "present": ("momo", "aurelia"),
        "cooldown": 4,
        "condition": lambda: aurelia_night_seen and aurelia_dark_aspect()
            and "aurelia_night_game" not in alive_event_progress,
    },
    "ironclad_ore": {
        "label": "alive_ironclad_ore",
        "locations": ("academy_forge",),
        "present": ("ironclad",),
        "cooldown": 3,
        "condition": lambda: training_permit and "ironclad" in player_contacts
            and "ironclad_ore" not in alive_event_progress,
    },
    "ironclad_quick_repair": {
        "label": "alive_ironclad_quick_repair",
        "locations": ("academy_forge",),
        "present": ("ironclad",),
        "cooldown": 4,
        "condition": lambda: "ironclad" in player_contacts
            and "ironclad_quick_repair" not in alive_event_progress
            and ironclad_repair_candidate() is not None,
    },
}

init python:
    def alive_pick_event(location):
        if not day_01_completed or location not in alive_events_by_location:
            return None
        day = calendar_elapsed_days()
        if day < 2 and not day_02_after_classes_done:
            return None
        return alive_roll_event(location, day)
