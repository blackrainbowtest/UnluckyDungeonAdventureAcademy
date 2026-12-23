# Лириэль
# Собственных спрайтов нет.
# Вместо рисунка показывается имя
# checking_herbs, explaining, greeting, neutral, presenting_contract, serious, warm_smile

define -10 liriel_name = _("Лириэль")
define -10 liriel_short_name = None

define liriel = Character(liriel_name, image="liriel")

define liriel_avatars = {}

define -5 liriel_profile = {
    "name": liriel_name,
    "description": _("Ведёт регистрацию в гильдии и принимает отчёты об экспедициях."),
    "details": "",
    "revealed_details": "",
    "likes": ("trail_sandwich", "cheese_toast", "mint_lemonade"),
    "dislikes": ("fish_toast", "mushroom_stew", "cabbage_stew"),
    "materials": (),
    "extra_food_tastes": {},
    "replies": {
        "liked": (
            _("За такое можно и табличку «Перерыв» перевернуть."),
            _("Вот оно, главное преимущество работы в гильдии!"),
            _("Запишу рецепт на обороте бланка. Чистого, обещаю."),
        ),
        "neutral": (
            _("Спасибо. Поставь рядом с печатью, пожалуйста."),
            _("Сейчас закончу с заявкой и попробую."),
            _("Успею перекусить до следующей группы. Спасибо!"),
        ),
        "disliked": (
            _("Придётся проветрить приёмную. Запах стойкий."),
            _("В графе «Повторить заказ» поставлю прочерк."),
            _("Пожалуй, одного раза хватит. Где там моя вода?"),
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

define 5 liriel_data = character_data(
    key="liriel",
    name=liriel_name,
    speaker=liriel,
    role="npc",
    short_name=liriel_short_name,
    avatars=liriel_avatars,
    profile=liriel_profile,
    relationships=True,
    required_poses="neutral greeting explaining serious",
    fallbacks={"warm_smile": "greeting", "presenting_contract": "explaining", "checking_herbs": "explaining"},
)
