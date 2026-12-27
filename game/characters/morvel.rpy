# Морвель. Эмоции и позы с собственным изображением
# angry, casting, laughing, lovestruck, neutral, pounce, serious, silverleaf, smile, teasing, thinking
define -10 morvel_name = _("Морвель")
define -10 morvel_short_name = None
define morvel = Character(morvel_name, image="morvel", color="#CB9CF8")
define morvel_avatars = {}

define -5 morvel_profile = {
    "name": morvel_name,
    "description": _("Ведьма проклятий и алхимик. На золотой печати её флаконов виден отпечаток лапы."),
    "details": _("На чёрном бархате поблёскивает серебряная нить. Из фиолетового рукава торчит ложка для дегустации."),
    "revealed_details": _("Любимое зелье — очарование. Морвель уверяет, что оно нужно ей для контрольных опытов."),
    "likes": ("berry_herbal_tea", "plum_compote", "berry_dessert"),
    "dislikes": ("pepper_chicken", "hunter_pita", "walnut_porridge"),
    "materials": (),
    "extra_food_tastes": {},
    "replies": {
        "liked": (
            _("Рецепт оставишь? Обещаю не называть его твоим именем. Пока."),
            _("Так вот чем ты решила меня приворожить. Запишу пропорции."),
            _("М-м. Ещё ложечку, и я начну подозревать взаимность."),
        ),
        "neutral": (
            _("Ложку верну к полуночи. Если она не сбежит."),
            _("Никаких чар. Я проверила дважды. Во второй раз просто хотелось ещё."),
            _("Оставь блюдце. У меня к нему пара вопросов."),
        ),
        "disliked": (
            _("Признавайся, котёл тебе чем-то насолил?"),
            _("Снять это проклятие можно стаканом воды?"),
            _("За смелость ставлю пять. За послевкусие ты мне ещё ответишь."),
        ),
    },
    "night_replies": {"liked": (), "neutral": (), "disliked": ()},
    "new_food_replies": {"liked": (), "neutral": (), "disliked": ()},
}

define 5 morvel_data = character_data(
    key="morvel", name=morvel_name, speaker=morvel, role="npc",
    short_name=morvel_short_name, avatars=morvel_avatars, profile=morvel_profile,
    relationships=True, required_poses="angry casting laughing lovestruck neutral pounce serious silverleaf smile teasing thinking",
)
