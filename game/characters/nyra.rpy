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
    "likes": ("cheese_toast", "trail_sandwich", "honey_apple"),
    "dislikes": ("cabbage_stew", "fish_toast", "chickpea_salad"),
    "materials": (),
    "extra_food_tastes": {},
    "replies": {
        "liked": (
            _("Вот ради этого я готова встать до звонка."),
            _("Пять минут назад я клялась, что сыта. Беру слова обратно."),
            _("А можно мне ещё одну порцию в дорогу?"),
        ),
        "neutral": (
            _("Съем сейчас, пока не началась пара."),
            _("Спасибо. Как раз хватит до ужина."),
            _("Так, куда я дела салфетку?"),
        ),
        "disliked": (
            _("Может, в столовой ещё можно поменяться?"),
            _("Я честно попробовала. Одного кусочка хватит."),
            _("У меня есть план. Найти того, кто это любит."),
        ),
    },
    "night_replies": {
        "liked": (),
        "neutral": (),
        "disliked": (),
    },
    "new_food_replies": {
        "liked": (),
        "neutral": (),
        "disliked": (),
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
    required_poses="neutral",
    fallbacks={"trapped": "shocked", "love_potion": "shocked", "holding_map": "neutral"},
)
