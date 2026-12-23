# Инструктор
# Эмоции и позы с собственным изображением
# neutral

define -10 instructor_name = _("Инструктор")
define -10 instructor_short_name = None

define instructor = Character(instructor_name, image="instructor")

define instructor_avatars = {}

define -5 instructor_profile = {
    "name": instructor_name,
    "description": _("Инструктор академии. Между занятиями принимает угощения в преподавательской."),
    "details": "",
    "revealed_details": "",
    "likes": ("hunter_pita", "pepper_chicken", "walnut_porridge"),
    "dislikes": ("berry_dessert", "blueberry_toast", "plum_compote"),
    "materials": (),
    "extra_food_tastes": {},
    "replies": {
        "liked": (
            _("Вот теперь я и сам готов пробежать ещё круг!"),
            _("Отлично! Так и запишем в походное меню."),
            _("Ставлю высший балл. Добавка есть?"),
        ),
        "neutral": (
            _("Спасибо. На обед у нас десять минут."),
            _("Сначала уберу учебные мечи."),
            _("Перерыв объявляю открытым."),
        ),
        "disliked": (
            _("После такого мне захочется спать прямо на плацу."),
            _("Сладкое перед тренировкой? Я пас."),
            _("Моя ошибка. Надо было уточнить, что я люблю."),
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

define 5 instructor_data = character_data(
    key="instructor",
    name=instructor_name,
    speaker=instructor,
    role="npc",
    short_name=instructor_short_name,
    avatars=instructor_avatars,
    profile=instructor_profile,
    relationships=True,
    required_poses="neutral",
    fallbacks={},
)
