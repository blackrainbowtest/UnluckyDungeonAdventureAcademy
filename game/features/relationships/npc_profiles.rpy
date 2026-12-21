define character_profiles = {
    "momo": {
        "name": _("Момо"),
        "description": _("Первая подруга Найры в академии и её самоназначенный экскурсовод. Знает, где в общежитии взять кружку, кого позвать играть и у какой двери лучше постучать дважды."),
        "details": _("Момо любит собирать соседей за одним столом, хотя волнуется, что снова придёт одна. Бережёт синюю заколку от сестры и заваривает чай по памяти. Если делает себе хлеб с вареньем, часто готовит второй ломоть для кого-нибудь ещё."),
        "likes": ("bread_with_jam",),
        "dislikes": ("vegetable_soup",),
        "replies": {
            "liked": _("О, с вареньем! Дай угадаю: у тебя тоже больше варенья оказалось на пальцах, чем на хлебе?"),
            "neutral": _("Спасибо! Разделим перекус на двоих?"),
            "disliked": _("Спасибо, что подумала обо мне. Овощной суп мне совсем не по вкусу."),
        },
    },
    "aurelia": {
        "name": _("Аурелия Фоксблейд"),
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
    },
    "ironclad": {
        "name": _("Айронклад"),
        "description": _("Мастер оружия и доспехов из Гильдии свободных ремесленников. Начинает знакомство с проверки хвата и держит слово, даже когда это обходится ей дорого."),
        "details": _("Выросла в семье кузнецов и сама выковала двуручный молот Roofbreaker. Мечтает сделать оружие, которое войдёт в историю. Сильными руками её легко впечатлить, а заработать её доверие можно честной работой."),
        "materials": ("iron_ore", "mithril_ore", "iron_ingot", "dragon_claw", "fire_slime"),
        "likes": ("vegetable_soup", "mushroom_stew"),
        "dislikes": (),
        "replies": {
            "liked": _("Вот это еда! После такой миски можно до вечера махать молотом. Спасибо, Найра."),
            "neutral": _("Спасибо. Поставлю подальше от горна и съем, когда остынет заготовка."),
        },
    },
}

define character_friend_threshold = 60
define character_relationship_levels = (
    (85, _("Лучшие друзья")), (character_friend_threshold, _("Друзья")), (30, _("Приятели")),
    (10, _("Знакомые")), (0, _("Незнакомые")),
)
define character_gift_points = {"liked": 6, "neutral": 2, "disliked": -4}
define character_heart = "images/ui/relationships/heart.webp"

default npc_action_dates = {}
default character_tasted_food = {}

define character_extra_food_tastes = {
    "momo": {"baked_apple": "liked", "lemon": "disliked"},
    "aurelia": {"mushroom_stew": "liked", "berry_preserves": "disliked"},
    "ironclad": {"hunter_pita": "liked", "mint_lemonade": "disliked"},
}

define character_new_food_replies = {
    "momo": {
        "liked": _("Ой, какое вкусное! Запомни, в следующий раз я попрошу добавки."),
        "disliked": _("Спасибо, что поделилась. В другой раз мне лучше что-нибудь другое."),
    },
    "aurelia": {
        "liked": _("Как вкусно, Найра. Если ещё будешь готовить, позови меня."),
        "disliked": _("Спасибо, что предложила. Мне этот вкус не по душе."),
    },
    "ironclad": {
        "liked": _("Вот это удачная проба. Ещё порцию я бы взяла и завтра."),
        "disliked": _("Не моё. В другой раз оставь себе, а я возьму что-нибудь другое."),
    },
}

init python:
    def character_friendship(npc_id):
        initial = 40 if npc_id == "momo" else (15 if npc_id == "aurelia" and day_02_aurelia_met else 0)
        return player_contacts.get(npc_id, {}).get("friendship", initial)

    def character_can_act(npc_id, activity):
        dates = momo_action_dates if npc_id == "momo" else npc_action_dates.get(npc_id, {})
        return dates.get(activity) != (game_calendar["day"], game_calendar["month"])

    def character_change_friendship(npc_id, activity, amount):
        if not character_can_act(npc_id, activity):
            return
        previous = character_friendship(npc_id)
        current = previous + character_friendship_delta(npc_id, amount)
        if npc_id == "momo":
            day01_add_momo_contact()
        player_contacts.setdefault(npc_id, {})["friendship"] = current
        dates = momo_action_dates if npc_id == "momo" else npc_action_dates.setdefault(npc_id, {})
        dates[activity] = (game_calendar["day"], game_calendar["month"])
        if activity == "talk":
            quest_event("talk", npc_id)
        if current != previous:
            achievement_event("friendship", npc_id)
            renpy.show_screen("character_relationship_change", current - previous)

    def character_friendship_delta(npc_id, amount):
        if amount > 0:
            amount += daily_food_bonuses.get("friendship", 0)
        current = character_friendship(npc_id)
        return max(0, min(100, current + amount)) - current

    def character_known_food_affinity(npc_id, item_id):
        return character_tasted_food.get(npc_id, {}).get(item_id)

    def character_note_food(npc_id, item_id, affinity):
        character_tasted_food.setdefault(npc_id, {})[item_id] = affinity

    def character_food_affinity(npc_id, item_id):
        profile = character_profiles[npc_id]
        if item_id in profile["likes"]:
            return "liked"
        if item_id in profile["dislikes"]:
            return "disliked"
        return character_extra_food_tastes.get(npc_id, {}).get(item_id, "neutral")

    def character_profile_portrait(npc_id):
        portrait = npc_dialogue_portraits.get(npc_id)
        if portrait and renpy.loadable(portrait):
            return portrait
        sprite = "images/characters/{0}/sprites/{0}_neutral.webp".format(npc_id)
        return sprite if renpy.loadable(sprite) else None

init python:
    def forge_initial_friendship():
        strength = nyra_starting_strength
        if strength is None:
            strength = player["stats"]["atk"] + player["stats"]["vit"]
        return min(25, 5 + 4 * max(0, strength - 10))


default character_visit_counts = {}

init python:
    def character_visit_count(npc_id, kind, advance=False):
        context = (calendar_elapsed_days(), world_state["current_location"])
        record = character_visit_counts.get(npc_id, {})
        counts = record.get("counts", {}) if record.get("context") == context else {}
        count = counts.get(kind, 0)
        if advance:
            count += 1
            character_visit_counts[npc_id] = {"context": context, "counts": dict(counts, **{kind: count})}
        return count

    def character_visit_is_busy(npc_id):
        return character_visit_count(npc_id, "farewell") >= 2

    def character_visit_farewell(npc_id):
        character_visit_count(npc_id, "farewell", advance=True)
