# Телеведущий
# Эмоции и позы с собственным изображением
# neutral

define -10 tv_presenter_name = _("Телеведущий")
define -10 tv_presenter_short_name = None

define tv_presenter = Character(tv_presenter_name, image="tv_presenter")

define tv_presenter_avatars = {}

define -5 tv_presenter_profile = {
    "name": tv_presenter_name,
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

define 5 tv_presenter_data = character_data(
    key="tv_presenter",
    name=tv_presenter_name,
    speaker=tv_presenter,
    role="npc",
    short_name=tv_presenter_short_name,
    avatars=tv_presenter_avatars,
    profile=tv_presenter_profile,
    relationships=False,
    poses="neutral",
    fallbacks={},
)
