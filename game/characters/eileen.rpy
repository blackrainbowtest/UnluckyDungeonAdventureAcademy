# Эйлин
# Собственных спрайтов нет.

define -10 eileen_name = _("Эйлин")
define -10 eileen_short_name = None

define e = Character(eileen_name, color="#c8ffc8")

define eileen_avatars = {}

define -5 eileen_profile = {
    "name": eileen_name,
    "description": "",
    "details": "",
    "revealed_details": "",
    "likes": ("blueberry_toast", "spiced_pear", "strawberry_pancakes"),
    "dislikes": ("cabbage_stew", "hunter_pita", "pepper_chicken"),
    "materials": (),
    "extra_food_tastes": {},
    "replies": {
        "liked": (
            _("Можно сохранить этот момент прямо сейчас?"),
            _("Ух ты! Хочу повторить эту сцену."),
            _("Кажется, я открыла лучшую концовку."),
        ),
        "neutral": (
            _("Спасибо! Какой у нас следующий выбор?"),
            _("Я оставлю немного на потом."),
            _("Съедим вместе? Так веселее."),
        ),
        "disliked": (
            _("А кнопка отката ещё работает?"),
            _("Пожалуй, выберу другую ветку меню."),
            _("Мне бы сейчас чего-нибудь сладкого."),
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

define 5 eileen_data = character_data(
    key="eileen",
    name=eileen_name,
    speaker=e,
    role="voice",
    short_name=eileen_short_name,
    avatars=eileen_avatars,
    profile=eileen_profile,
    relationships=False,
    required_poses="",
    fallbacks={},
)
