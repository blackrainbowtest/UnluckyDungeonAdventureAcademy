define momo_hours = ((6, 9), (12, 14), (16, 19), (19, 22))
define momo_schedule = (
    ("dormitory_5_kitchen", "dormitory_5_corridor", "dormitory_5_lounge", "dormitory_5_lounge"),       # Monday
    ("dormitory_5_bathroom", "dormitory_5_kitchen", "dormitory_5_laundry", "dormitory_5_lounge"),        # Tuesday
    ("dormitory_5_corridor", "dormitory_5_lounge", "dormitory_5_kitchen", "dormitory_5_bathroom"),       # Wednesday
    ("dormitory_5_kitchen", "dormitory_5_corridor", "dormitory_5_laundry", "dormitory_5_lounge"),        # Thursday
    ("dormitory_5_bathroom", "dormitory_5_kitchen", "dormitory_5_lounge", "dormitory_5_corridor"),        # Friday
    ("dormitory_5_laundry", "dormitory_5_lounge", "dormitory_5_bathroom", "dormitory_5_lounge"),         # Saturday
    ("dormitory_5_kitchen", "dormitory_5_lounge", "dormitory_5_corridor", "dormitory_5_kitchen"),        # Sunday
)

# Each scene has a prompt, two answers and Momo's response to each answer.

define dormitory_guest_details = {
    "momo": ("momo", _("Поговорить с Момо"), "momo_free_roam_visit"),
    "aurelia": ("aurelia", _("Поговорить с Аурелией"), "aurelia_lounge_visit"),
}

define character_schedules = {
    "riot": (((8,19),), (("gym",),)*7),
    "sylviel": (((16,22),), (("academy_guild",),)*7),
    "lirissa": (((10,11),(12,14)), (("academy_classroom","academy_classroom"),)*7),
    "momo": (momo_hours, momo_schedule),
    "aurelia": (
        ((0, 6), (9, 12), (12, 14), (14, 16), (16, 19), (19, 22), (22, 24)),
        (("academy_courtyard", "library", "dining_hall", "dormitory_5_laundry",
          "dormitory_5_lounge", "dormitory_5_corridor", "academy_courtyard"),) * 7,
    ),
    "ironclad": (((0, 24),), (("academy_forge",),) * 7),
}

init python:
    def character_meeting_slot(npc_id):
        hours, _rooms = character_schedules[npc_id]
        return next((index for index, (start, end) in enumerate(hours)
                     if start <= game_calendar["hour"] < end), None)

    def character_current_room(npc_id):
        if npc_id == "lirissa" and not lirissa_available():
            return None
        if npc_id in ("riot","sylviel") and bus_day <= 5:
            return None
        slot = character_meeting_slot(npc_id)
        if slot is not None:
            return character_schedules[npc_id][1][calendar_weekday()][slot]

    def character_next_meeting(npc_id):
        hours, rooms = character_schedules[npc_id]
        today = calendar_weekday()
        for offset in range(len(rooms) + 1):
            weekday = (today + offset) % len(rooms)
            for ((start, _end), room) in zip(hours, rooms[weekday]):
                if room and (offset or game_calendar["hour"] < start):
                    return weekday, start, room
