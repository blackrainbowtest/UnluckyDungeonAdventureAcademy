define -10 embertail_name = _("Эмбертейл")
define embertail = Character(embertail_name, image="embertail", color="#ff835d")

define -5 embertail_profile = {
    "name": embertail_name,
    "description": _("Мечница огня. Чем страшнее противник, тем труднее уговорить её дождаться сигнала."),
    "details": _("За насмешку над розовым бантом можно получить вызов на поединок. А если победишь, она до рассвета будет выпрашивать реванш."),
    "revealed_details": "",
    "likes": ("pepper_chicken", "hunter_pita", "mushroom_stew"),
    "dislikes": ("mint_lemonade",),
    "materials": ("fire_slime", "dragon_claw"),
    "extra_food_tastes": {},
    "replies": {
        "liked": (_("Вот теперь жжёт! А ты говорила, что перца много."),),
        "neutral": (_("Придержи меч. Только не за лезвие!"),),
        "disliked": (_("Мята?! У меня теперь изо рта сквозняк!"),),
    },
}

define 5 embertail_data = character_data("embertail", embertail_name, embertail, "npc", None, {}, embertail_profile, True, "neutral combat pouting")
