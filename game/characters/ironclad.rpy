define -10 ironclad_name = _("Айронклад")

define -5 ironclad_profile = {
    "name": ironclad_name,
    "description": _("Мастер оружия и доспехов из Гильдии свободных ремесленников. Начинает знакомство с проверки хвата и держит слово, даже когда это обходится ей дорого."),
    "details": _("Выросла в семье кузнецов и сама выковала двуручный молот Roofbreaker. Мечтает сделать оружие, которое войдёт в историю. Сильными руками её легко впечатлить, а заработать её доверие можно честной работой."),
    "materials": ("iron_ore", "mithril_ore", "iron_ingot", "dragon_claw", "fire_slime"),
    "likes": ("vegetable_soup", "mushroom_stew"),
    "dislikes": (),
    "replies": {
        "liked": _("Вот это еда! После такой миски можно до вечера махать молотом. Спасибо, Найра."),
        "neutral": _("Спасибо. Поставлю подальше от горна и съем, когда остынет заготовка."),
    },
}

define ironclad = Character(ironclad_name, image="ironclad")

define 5 ironclad_data = character_data(
    "ironclad", ironclad_name, ironclad,
    profile=ironclad_profile,
)
