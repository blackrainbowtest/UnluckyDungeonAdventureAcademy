# Найра
# Эмоции и позы с собственным изображением
# affectionate, angry, annoyed, arms_crossed, awkward, blushing, bored, charmed, confident,
# confused, crying, curious, deadpan, disappointed, disgusted, embarrassed, excited,
# exhausted, explaining, facepalm, flirty, flustered, furious, grateful, guilty,
# hands_on_hips, happy, holding_map, hungry, innocent, jealous, laughing, listening,
# looking_down, looking_left, looking_right, looking_up, love_potion, loving, nervous,
# neutral, pointing, pouting, proud, reading, ready, relieved, sad, scared, serious,
# shocked, shrug, shy, smile, smug, sneaking, stop, surprised, suspicious, talking, teasing,
# terrified, thinking, trapped, victory, waiting, waving, winking, worried, yawning

define -10 nyra_name = _("Найра")
define -10 nyra_short_name = None

define nyra = Character("player['name']", dynamic=True, show_is_nyra=True)

define nyra_avatars = {
    "nyra_01": "images/characters/nyra/avatars/nyra_01.webp",
    "nyra_02": "images/characters/nyra/avatars/nyra_02.webp",
    "nyra_03": "images/characters/nyra/avatars/nyra_03.webp"
}

define -5 nyra_profile = {
    "name": nyra_name,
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

define 5 nyra_data = character_data(
    key="nyra",
    name=nyra_name,
    speaker=nyra,
    role="player",
    short_name=nyra_short_name,
    avatars=nyra_avatars,
    profile=nyra_profile,
    relationships=False,
    poses="neutral",
    fallbacks={"trapped": "shocked", "love_potion": "shocked", "holding_map": "neutral"},
)
