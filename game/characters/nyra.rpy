define -10 nyra_name = _("Найра")

define nyra = Character("player['name']", dynamic=True, show_is_nyra=True)

# Доступные аватары Nyra.
define nyra_avatars = {
    "nyra_01": "images/characters/nyra/avatars/nyra_01.webp",
    "nyra_02": "images/characters/nyra/avatars/nyra_02.webp",
    "nyra_03": "images/characters/nyra/avatars/nyra_03.webp"
}

define 5 nyra_data = character_data(
    "nyra", nyra_name, nyra,
    role="player", avatars=nyra_avatars,
    fallbacks={"trapped": "shocked", "love_potion": "shocked", "holding_map": "neutral"},
)
