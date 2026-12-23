# Незнакомка
# Эмоции и позы с собственным изображением
# laughing, neutral

define -10 unknown_student_name = _("Незнакомка")
define -10 unknown_student_short_name = None

define unknown_student = Character(unknown_student_name, image="unknown_student")

define unknown_student_avatars = {}

define -5 unknown_student_profile = {
    "name": unknown_student_name,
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

define 5 unknown_student_data = character_data(
    key="unknown_student",
    name=unknown_student_name,
    speaker=unknown_student,
    role="npc",
    short_name=unknown_student_short_name,
    avatars=unknown_student_avatars,
    profile=unknown_student_profile,
    relationships=False,
    poses="laughing neutral",
    fallbacks={},
)
