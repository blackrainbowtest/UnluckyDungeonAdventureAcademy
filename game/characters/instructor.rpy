# Инструктор
# Эмоции и позы с собственным изображением
# neutral

define -10 instructor_name = _("Инструктор")
define -10 instructor_short_name = None

define instructor = Character(instructor_name, image="instructor")

define instructor_avatars = {}

define -5 instructor_profile = {
    "name": instructor_name,
    "description": "",
    "details": "",
    "revealed_details": "",
    "likes": (),
    "dislikes": (),
    "materials": (),
    "extra_food_tastes": {},
    "replies": {
        "liked": "",
        "neutral": "",
        "disliked": "",
    },
    "night_replies": {
        "liked": "",
        "neutral": "",
        "disliked": "",
    },
    "new_food_replies": {
        "liked": "",
        "neutral": "",
        "disliked": "",
    },
}

define 5 instructor_data = character_data(
    key="instructor",
    name=instructor_name,
    speaker=instructor,
    role="npc",
    short_name=instructor_short_name,
    avatars=instructor_avatars,
    profile=instructor_profile,
    relationships=False,
    poses="neutral",
    fallbacks={},
)
