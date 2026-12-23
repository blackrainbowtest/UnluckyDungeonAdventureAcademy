# Директор
# Эмоции и позы с собственным изображением
# neutral
# Позы с заменой
# amused → neutral, curious → neutral, deadpan → neutral, explaining → neutral,
# giving_key → neutral, reading → neutral, serious → neutral, strict → neutral, warm_smile → neutral

define -10 director_name = _("Директор")
define -10 director_short_name = None

define academy_director = Character(director_name, image="director")

define director_avatars = {}

define -5 director_profile = {
    "name": director_name,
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

define 5 director_data = character_data(
    key="director",
    name=director_name,
    speaker=academy_director,
    role="npc",
    short_name=director_short_name,
    avatars=director_avatars,
    profile=director_profile,
    relationships=False,
    poses="amused curious deadpan explaining giving_key neutral reading serious strict warm_smile",
    fallbacks={},
)
