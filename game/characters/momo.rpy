# Момо
# Эмоции и позы с собственным изображением
# affectionate, awkward, celebrating, combat, confident, curious, excited, explaining,
# follow_me, giggling, happy, holding_cookie, holding_phone, laughing, neutral,
# offering_cookie, pointing, presenting, proud, showing_phone, smile, surprised, teasing,
# thinking, very_happy, waving, worried
# Позы с заменой
# showing_compass → neutral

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
    "likes": ("bread_with_jam",),
    "dislikes": ("vegetable_soup",),
    "materials": (),
    "extra_food_tastes": {"baked_apple": "liked", "lemon": "disliked"},
    "replies": {
        "liked": _("О, с вареньем! Дай угадаю: у тебя тоже больше варенья оказалось на пальцах, чем на хлебе?"),
        "neutral": _("Спасибо! Разделим перекус на двоих?"),
        "disliked": _("Спасибо, что подумала обо мне. Овощной суп мне совсем не по вкусу."),
    },
    "night_replies": {
        "liked": "",
        "neutral": "",
        "disliked": "",
    },
    "new_food_replies": {
        "liked": _("Ой, какое вкусное! Запомни, в следующий раз я попрошу добавки."),
        "neutral": "",
        "disliked": _("Спасибо, что поделилась. В другой раз мне лучше что-нибудь другое."),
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
    poses="affectionate awkward celebrating confident curious excited explaining follow_me giggling happy holding_cookie holding_phone laughing neutral offering_cookie pointing presenting proud showing_compass showing_phone smile surprised teasing thinking very_happy waving worried",
    fallbacks={},
)
