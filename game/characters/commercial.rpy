# Реклама
# Собственных спрайтов нет.

define -10 commercial_name = _("Реклама")
define -10 commercial_short_name = None

define commercial = Character(commercial_name)

define commercial_avatars = {}

define -5 commercial_profile = {
    "name": commercial_name,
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

define 5 commercial_data = character_data(
    key="commercial",
    name=commercial_name,
    speaker=commercial,
    role="voice",
    short_name=commercial_short_name,
    avatars=commercial_avatars,
    profile=commercial_profile,
    relationships=False,
    poses="",
    fallbacks={},
)
