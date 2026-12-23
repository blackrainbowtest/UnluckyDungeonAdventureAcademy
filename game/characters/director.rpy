# Директор
# Эмоции и позы с собственным изображением
# neutral
# Позы с заменой
# amused → neutral, curious → neutral, deadpan → neutral, explaining → neutral,
# giving_key → neutral, reading → neutral, serious → neutral, strict → neutral, warm_smile → neutral

define -10 director_name = _("Директор")
define -10 director_short_name = None

define academy_director = Character(director_name, image="director")

define director_avatars = {}

define -5 director_profile = {
    "name": director_name,
    "description": _("Директор академии. Ценит пунктуальность и тихие обеды в кабинете."),
    "details": "",
    "revealed_details": "",
    "likes": ("spiced_pear", "garden_salad", "fish_toast"),
    "dislikes": ("pepper_chicken", "honey_oatmeal", "hunter_pita"),
    "materials": (),
    "extra_food_tastes": {},
    "replies": {
        "liked": (
            _("Пожалуй, совещание подождёт пять минут."),
            _("Передайте повару мою благодарность. Великолепно."),
            _("Как удачно. Именно это я и хотела заказать на обед."),
        ),
        "neutral": (
            _("Благодарю. Оставьте на столике у окна."),
            _("Очень любезно. Чаю желаете?"),
            _("Съедим до того, как прозвенит звонок."),
        ),
        "disliked": (
            _("Я ценю ваше внимание. Но порцию поменьше, пожалуйста."),
            _("В следующий раз я выберу сама."),
            _("С моего первого курса вкус у этого блюда так и не изменился. Увы."),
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

define 5 director_data = character_data(
    key="director",
    name=director_name,
    speaker=academy_director,
    role="npc",
    short_name=director_short_name,
    avatars=director_avatars,
    profile=director_profile,
    relationships=True,
    required_poses="amused curious deadpan explaining giving_key neutral reading serious strict warm_smile",
    fallbacks={},
)
