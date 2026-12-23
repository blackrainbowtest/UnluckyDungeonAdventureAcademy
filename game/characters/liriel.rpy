# Лириэль
# Собственных спрайтов нет.
# Вместо рисунка показывается имя
# checking_herbs, explaining, greeting, neutral, presenting_contract, serious, warm_smile

define -10 liriel_name = _("Лириэль")
define -10 liriel_short_name = None

define liriel = Character(liriel_name, image="liriel")

define liriel_avatars = {}

define -5 liriel_profile = {
    "name": liriel_name,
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

define 5 liriel_data = character_data(
    key="liriel",
    name=liriel_name,
    speaker=liriel,
    role="npc",
    short_name=liriel_short_name,
    avatars=liriel_avatars,
    profile=liriel_profile,
    relationships=False,
    poses="neutral greeting explaining serious",
    fallbacks={"warm_smile": "greeting", "presenting_contract": "explaining", "checking_herbs": "explaining"},
)
