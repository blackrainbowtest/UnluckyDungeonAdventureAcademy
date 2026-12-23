# Телеведущий
# Эмоции и позы с собственным изображением
# neutral

define -10 tv_presenter_name = _("Телеведущий")
define -10 tv_presenter_short_name = None

define tv_presenter = Character(tv_presenter_name, image="tv_presenter")

define tv_presenter_avatars = {}

define -5 tv_presenter_profile = {
    "name": tv_presenter_name,
    "description": _("Ведёт новости и прогноз погоды. Угощения можно передать в студию."),
    "details": "",
    "revealed_details": "",
    "likes": ("mint_lemonade", "honey_apple", "chicken_broth"),
    "dislikes": ("fish_toast", "pepper_chicken", "walnut_porridge"),
    "materials": (),
    "extra_food_tastes": {},
    "replies": {
        "liked": (
            _("Срочная новость! У нас появилось новое любимое блюдо."),
            _("Если спросят, куда делась вторая порция, я в эфире."),
            _("Вот ради чего стоило прийти на утреннюю смену."),
        ),
        "neutral": (
            _("До эфира две минуты. Успею!"),
            _("Спасибо. Только микрофон выключу."),
            _("Режиссёр машет рукой. Доем за кадром."),
        ),
        "disliked": (
            _("Вырежем этот момент на монтаже."),
            _("Дайте воды, мне ещё прогноз читать."),
            _("Очень надеюсь, что камера сейчас смотрит в другую сторону."),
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

define 5 tv_presenter_data = character_data(
    key="tv_presenter",
    name=tv_presenter_name,
    speaker=tv_presenter,
    role="npc",
    short_name=tv_presenter_short_name,
    avatars=tv_presenter_avatars,
    profile=tv_presenter_profile,
    relationships=True,
    required_poses="neutral",
    fallbacks={},
)
