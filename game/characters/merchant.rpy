# Торговец
# Эмоции и позы с собственным изображением
# neutral

define -10 merchant_name = _("Торговец")
define -10 merchant_short_name = None

define merchant = Character(merchant_name, image="merchant")

define merchant_avatars = {}

define -5 merchant_profile = {
    "name": merchant_name,
    "description": _("Торговец академии. Даже в обед редко отходит от прилавка."),
    "details": "",
    "revealed_details": "",
    "likes": ("fish_toast", "spiced_pear", "chickpea_salad"),
    "dislikes": ("honey_oatmeal", "cabbage_stew", "chicken_broth"),
    "materials": (),
    "extra_food_tastes": {},
    "replies": {
        "liked": (
            _("Куплю ещё две порции. Говори цену!"),
            _("Вот это я понимаю, товар дня!"),
            _("Есть у меня знакомый трактирщик. Ему бы твой рецепт."),
        ),
        "neutral": (
            _("Благодарю. Угощение принимаю."),
            _("Успею перекусить, пока нет покупателей."),
            _("Присядь за прилавком, составь мне компанию."),
        ),
        "disliked": (
            _("Даже со скидкой второй раз не возьму."),
            _("Ох, зря я согласился на пробу."),
            _("На этот вкус у меня спроса нет."),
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

define 5 merchant_data = character_data(
    key="merchant",
    name=merchant_name,
    speaker=merchant,
    role="npc",
    short_name=merchant_short_name,
    avatars=merchant_avatars,
    profile=merchant_profile,
    relationships=True,
    required_poses="neutral",
    fallbacks={},
)
