define -10 momo_name = _("Момо")

define -5 momo_profile = {
    "name": momo_name,
    "description": _("Первая подруга Найры в академии и её самоназначенный экскурсовод. Знает, где в общежитии взять кружку, кого позвать играть и у какой двери лучше постучать дважды."),
    "details": _("Момо любит собирать соседей за одним столом, хотя волнуется, что снова придёт одна. Бережёт синюю заколку от сестры и заваривает чай по памяти. Если делает себе хлеб с вареньем, часто готовит второй ломоть для кого-нибудь ещё."),
    "likes": ("bread_with_jam",),
    "dislikes": ("vegetable_soup",),
    "replies": {
        "liked": _("О, с вареньем! Дай угадаю: у тебя тоже больше варенья оказалось на пальцах, чем на хлебе?"),
        "neutral": _("Спасибо! Разделим перекус на двоих?"),
        "disliked": _("Спасибо, что подумала обо мне. Овощной суп мне совсем не по вкусу."),
    },
}

define momo = Character(momo_name, image="momo")

define momo_message = Character(_("Момо (сообщение)"), kind=momo)

define 5 momo_data = character_data(
    "momo", momo_name, momo,
    profile=momo_profile,
    poses="affectionate awkward celebrating confident curious excited explaining follow_me giggling happy holding_cookie holding_phone laughing neutral offering_cookie pointing presenting proud showing_compass showing_phone smile surprised teasing thinking very_happy waving worried",
)
