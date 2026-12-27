# Момо
# Эмоции и позы с собственным изображением
# affectionate, awkward, celebrating, combat, confident, curious, excited, explaining,
# follow_me, giggling, happy, holding_cookie, holding_phone, laughing, neutral,
# offering_cookie, pointing, pouting, presenting, proud, showing_phone, smile, surprised, teasing,
# thinking, very_happy, waving, worried

define -10 momo_name = _("Момо")
define -10 momo_short_name = None

define momo = Character(momo_name, image="momo")
define momo_message = Character(_("Момо (сообщение)"), kind=momo)

define momo_avatars = {}

define -5 momo_profile = {
    "name": momo_name,
    "description": _("Первая подруга Найры в академии и её самоназначенный экскурсовод. Знает, где в общежитии взять кружку, кого позвать играть и у какой двери лучше постучать дважды."),
    "details": _("Момо любит собирать соседей за одним столом, хотя волнуется, что снова придёт одна. Бережёт синюю заколку от сестры и заваривает чай по памяти. Если делает себе хлеб с вареньем, часто готовит второй ломоть для кого-нибудь ещё."),
    "revealed_details": "",
    "likes": ("bread_with_jam", "strawberry_pancakes", "berry_dessert", "blueberry_toast"),
    "dislikes": ("vegetable_soup", "cabbage_stew", "fish_toast"),
    "materials": (),
    "extra_food_tastes": {"baked_apple": "liked", "lemon": "disliked"},
    "replies": {
        "liked": (
            _("Хочешь, я поделюсь? Только решай быстро!"),
            _("У меня от одного запаха ноги сами на кухню побежали!"),
            _("Ты запомнила, что я люблю! Иди сюда, обниму!"),
        ),
        "neutral": (
            _("Спасибо! Разделим перекус на двоих?"),
            _("Я как раз собиралась ставить чайник. Тебе тоже налить?"),
            _("У меня есть две ложки. Одна даже чистая!"),
        ),
        "disliked": (
            _("Я сейчас скорчила рожицу? Ой. Прости!"),
            _("Уговор был попробовать. Я попробовала!"),
            _("Кажется, я знаю, кому это понравится больше. Можно отнесу?"),
        ),
    },
    "night_replies": {
        "liked": (),
        "neutral": (),
        "disliked": (),
    },
    "new_food_replies": {
        "liked": (
            _("Ой, какое вкусное! Запомни, в следующий раз я попрошу добавки."),
            _("Можно ещё кусочек? Вот такусенький!"),
            _("Я хотела оставить половину на потом. Не вышло."),
        ),
        "neutral": (),
        "disliked": (
            _("Спасибо, что поделилась. В другой раз мне лучше что-нибудь другое."),
            _("Ой, кисло! У меня даже уши свело!"),
            _("Ух! А у нас случайно сахара нет?"),
        ),
    },
}

define 5 momo_data = character_data(
    key="momo",
    name=momo_name,
    speaker=momo,
    role="npc",
    short_name=momo_short_name,
    avatars=momo_avatars,
    profile=momo_profile,
    relationships=True,
    required_poses="affectionate awkward celebrating confident curious excited explaining follow_me giggling happy holding_cookie holding_phone laughing neutral offering_cookie pointing presenting proud showing_compass showing_phone smile surprised teasing thinking very_happy waving worried",
)

init 6 python hide:
    if "happy" not in momo_data["sprites"] and "smile" in momo_data["sprites"]:
        momo_data["sprites"]["happy"] = momo_data["sprites"]["smile"]
