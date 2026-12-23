# Незнакомка
# Эмоции и позы с собственным изображением
# laughing, neutral

define -10 unknown_student_name = _("Незнакомка")
define -10 unknown_student_short_name = None

define unknown_student = Character(unknown_student_name, image="unknown_student")

define unknown_student_avatars = {}

define -5 unknown_student_profile = {
    "name": unknown_student_name,
    "description": _("Студентка, с которой Найра познакомилась в первый день."),
    "details": "",
    "revealed_details": "",
    "likes": ("berry_oatmeal", "strawberry_pancakes", "plum_compote"),
    "dislikes": ("mushroom_stew", "pepper_chicken", "fish_toast"),
    "materials": (),
    "extra_food_tastes": {},
    "replies": {
        "liked": (
            _("А где такое дают? Я тоже хочу туда ходить!"),
            _("Ой, это моё любимое. Как ты угадала?"),
            _("Можно я запишу название? Очень вкусно."),
        ),
        "neutral": (
            _("Это мне? Спасибо."),
            _("Я сяду вон там, у окна."),
            _("Хочешь, взамен дам яблоко?"),
        ),
        "disliked": (
            _("Извини, мне как-то не очень."),
            _("А можно просто хлеба?"),
            _("Я думала, оно совсем другое на вкус."),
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

define 5 unknown_student_data = character_data(
    key="unknown_student",
    name=unknown_student_name,
    speaker=unknown_student,
    role="npc",
    short_name=unknown_student_short_name,
    avatars=unknown_student_avatars,
    profile=unknown_student_profile,
    relationships=True,
    required_poses="laughing neutral",
    fallbacks={},
)
