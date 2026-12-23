# Торговец
# Эмоции и позы с собственным изображением
# neutral

define -10 merchant_name = _("Торговец")
define -10 merchant_short_name = None

define merchant = Character(merchant_name, image="merchant")

define merchant_avatars = {}

define -5 merchant_profile = {
    "name": merchant_name,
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

define 5 merchant_data = character_data(
    key="merchant",
    name=merchant_name,
    speaker=merchant,
    role="npc",
    short_name=merchant_short_name,
    avatars=merchant_avatars,
    profile=merchant_profile,
    relationships=False,
    poses="neutral",
    fallbacks={},
)
