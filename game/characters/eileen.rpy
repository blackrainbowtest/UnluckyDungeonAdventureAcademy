# Эйлин
# Собственных спрайтов нет.

define -10 eileen_name = _("Эйлин")
define -10 eileen_short_name = None

define e = Character(eileen_name, color="#c8ffc8")

define eileen_avatars = {}

define -5 eileen_profile = {
    "name": eileen_name,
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

define 5 eileen_data = character_data(
    key="eileen",
    name=eileen_name,
    speaker=e,
    role="voice",
    short_name=eileen_short_name,
    avatars=eileen_avatars,
    profile=eileen_profile,
    relationships=False,
    poses="",
    fallbacks={},
)
