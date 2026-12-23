define -10 aurelia_name = _("Аурелия Фоксблейд")
define -10 aurelia_short_name = _("Аурелия")

define -5 aurelia_profile = {
    "name": aurelia_name,
    "description": _("Лиса-зверолюд из рода Фоксблейд, святая рыцарь Священного Света. Помогает раненым и остаётся после занятий, если кому-то нужна практика."),
    "details": _("Дома Аурелию учили молитвам, магии Света и владению клинком Foxblade. В академии она просит звать её по имени и любит перечитывать конспекты в тишине."),
    "revealed_details": _("С 18:00 до рассвета в Аурелии пробуждается Тёмная Аурелия. Она говорит прямо, ищет острых ощущений и открыто спорит с тем, чего от неё ждут. В академии Аурелия надеется понять, как жить с этой частью себя."),
    "likes": ("vegetable_soup",),
    "dislikes": ("jam",),
    "replies": {
        "liked": _("Овощной суп? Спасибо. Я как раз хотела чего-нибудь тёплого."),
        "neutral": _("Спасибо, Найра. Это очень мило с твоей стороны."),
        "disliked": _("Спасибо, но варенье для меня слишком сладкое."),
    },
    "night_replies": {
        "liked": _("Горячий суп? Вот это я понимаю. Садись рядом, пока я в хорошем настроении."),
        "neutral": _("Так просто отдаёшь? А я уже придумала, как тебя уговорить."),
        "disliked": _("Слишком сладко. Забери себе, пока я не придумала, кого этим угостить."),
    },
}

define aurelia = Character(aurelia_name, image="aurelia")

define 5 aurelia_data = character_data(
    "aurelia", aurelia_name, aurelia,
    profile=aurelia_profile, short_name=aurelia_short_name,
    poses="neutral greeting warm_smile thinking talking listening explaining curious confused worried farewell",
    fallbacks={"healing": "worried", "praying": "thinking", "devout": "explaining", "holding_food_basket": "talking", "sad": "worried", "relieved": "warm_smile"},
)
