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
    "likes": ("berry_dessert", "mint_lemonade", "honey_apple"),
    "dislikes": ("cabbage_stew", "fish_toast", "walnut_porridge"),
    "materials": (),
    "extra_food_tastes": {},
    "replies": {
        "liked": (
            _("Попробуйте сами, пока мы не съели всё!"),
            _("Внимание! Добавка исчезает за секунды!"),
            _("Теперь и в семейной упаковке!"),
        ),
        "neutral": (
            _("Подробности в ближайшей столовой."),
            _("Размер порции уточняйте у повара."),
            _("Предложение действует до конца обеда."),
        ),
        "disliked": (
            _("Вкусовые впечатления могут отличаться."),
            _("А теперь реклама стакана воды!"),
            _("Снимите это с эфира. Мы ещё жуём."),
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

define 5 commercial_data = character_data(
    key="commercial",
    name=commercial_name,
    speaker=commercial,
    role="voice",
    short_name=commercial_short_name,
    avatars=commercial_avatars,
    profile=commercial_profile,
    relationships=False,
    required_poses="",
    fallbacks={},
)
