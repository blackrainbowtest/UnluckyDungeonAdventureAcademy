# Айронклад
# Эмоции и позы с собственным изображением
# combat, listening, neutral, serious, smile, talking, thinking

define -10 ironclad_name = _("Айронклад")
define -10 ironclad_short_name = None

define ironclad = Character(ironclad_name, image="ironclad")

define ironclad_avatars = {}

define -5 ironclad_profile = {
    "name": ironclad_name,
    "description": _("Мастер оружия и доспехов из Гильдии свободных ремесленников. Начинает знакомство с проверки хвата и держит слово, даже когда это обходится ей дорого."),
    "details": _("Выросла в семье кузнецов и сама выковала двуручный молот Roofbreaker. Мечтает сделать оружие, которое войдёт в историю. Сильными руками её легко впечатлить, а заработать её доверие можно честной работой."),
    "revealed_details": "",
    "likes": ("vegetable_soup", "mushroom_stew"),
    "dislikes": (),
    "materials": ("iron_ore", "mithril_ore", "iron_ingot", "dragon_claw", "fire_slime"),
    "extra_food_tastes": {"hunter_pita": "liked", "mint_lemonade": "disliked"},
    "replies": {
        "liked": _("Вот это еда! После такой миски можно до вечера махать молотом. Спасибо, Найра."),
        "neutral": _("Спасибо. Поставлю подальше от горна и съем, когда остынет заготовка."),
        "disliked": "",
    },
    "night_replies": {
        "liked": "",
        "neutral": "",
        "disliked": "",
    },
    "new_food_replies": {
        "liked": _("Вот это удачная проба. Ещё порцию я бы взяла и завтра."),
        "neutral": "",
        "disliked": _("Не моё. В другой раз оставь себе, а я возьму что-нибудь другое."),
    },
}

define 5 ironclad_data = character_data(
    key="ironclad",
    name=ironclad_name,
    speaker=ironclad,
    role="npc",
    short_name=ironclad_short_name,
    avatars=ironclad_avatars,
    profile=ironclad_profile,
    relationships=True,
    poses="neutral",
    fallbacks={},
)
