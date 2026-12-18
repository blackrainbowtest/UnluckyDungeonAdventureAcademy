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

define character_schedules = {
    "momo": (momo_hours, momo_schedule),
    "aurelia": (
        ((0, 6), (16, 19), (19, 22), (22, 24)),
        (("academy_courtyard", "dormitory_5_lounge", "dormitory_5_corridor", "academy_courtyard"),) * 5
        + (("academy_courtyard", None, "dormitory_5_corridor", "academy_courtyard"),) * 2,
    ),
    "ironclad": (((0, 24),), (("academy_forge",),) * 7),
}

define character_friend_threshold = 60
define character_relationship_levels = (
    (85, _("Лучшие друзья")), (character_friend_threshold, _("Друзья")), (30, _("Приятели")),
    (10, _("Знакомые")), (0, _("Незнакомые")),
)
define character_gift_points = {"liked": 6, "neutral": 2, "disliked": -4}
define character_heart = "images/ui/relationships/heart.png"

default npc_action_dates = {}

init python:
    def character_meeting_slot(npc_id):
        hours, _rooms = character_schedules[npc_id]
        return next((index for index, (start, end) in enumerate(hours)
                     if start <= game_calendar["hour"] < end), None)

    def character_current_room(npc_id):
        slot = character_meeting_slot(npc_id)
        if slot is not None:
            return character_schedules[npc_id][1][calendar_weekday()][slot]

    def character_next_meeting(npc_id):
        hours, rooms = character_schedules[npc_id]
        today = calendar_weekday()
        for offset in range(len(rooms) + 1):
            weekday = (today + offset) % len(rooms)
            for ((start, _end), room) in zip(hours, rooms[weekday]):
                if room and (offset or game_calendar["hour"] < start):
                    return weekday, start, room

    def character_friendship(npc_id):
        initial = 40 if npc_id == "momo" else (15 if npc_id == "aurelia" and day_02_aurelia_met else 0)
        return player_contacts.get(npc_id, {}).get("friendship", initial)

    def character_can_act(npc_id, activity):
        dates = momo_action_dates if npc_id == "momo" else npc_action_dates.get(npc_id, {})
        return dates.get(activity) != (game_calendar["day"], game_calendar["month"])

    def character_change_friendship(npc_id, activity, amount):
        if not character_can_act(npc_id, activity):
            return
        if amount > 0:
            amount += daily_food_bonuses.get("friendship", 0)
        previous = character_friendship(npc_id)
        current = max(0, min(100, previous + amount))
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

    def character_food_affinity(npc_id, item_id):
        profile = character_profiles[npc_id]
        if item_id in profile["likes"]:
            return "liked"
        if item_id in profile["dislikes"]:
            return "disliked"
        return "neutral"

    def character_profile_portrait(npc_id):
        portrait = npc_dialogue_portraits.get(npc_id)
        if portrait and renpy.loadable(portrait):
            return portrait
        sprite = "images/characters/{0}/sprites/{0}_neutral.png".format(npc_id)
        return sprite if renpy.loadable(sprite) else None

label character_offer_food(npc_id):
    call screen character_food_picker(npc_id)
    $ gift_item = _return
    if not gift_item or not character_can_act(npc_id, "gift"):
        return None
    if not item_database.get(gift_item, {}).get("edible") or not inventory_take_portion(gift_item):
        return None

    $ gift_affinity = character_food_affinity(npc_id, gift_item)
    $ gift_points = character_gift_points[gift_affinity]
    $ gift_profile = character_profiles[npc_id]
    $ gift_replies = gift_profile["night_replies"] if npc_id == "aurelia" and aurelia_dark_aspect() else gift_profile["replies"]
    $ gift_line = gift_replies[gift_affinity]
    if npc_id == "momo":
        $ gift_new_bond = momo_change_friendship("gift", gift_points)
        if gift_affinity == "liked":
            show day01_momo_sprite excited
        day01_momo "[gift_line!t]"
        return gift_new_bond

    $ character_change_friendship(npc_id, "gift", gift_points)
    if npc_id == "ironclad":
        ironclad "[gift_line!t]"
    else:
        day_02_aurelia "[gift_line!t]"
    return False

screen character_relationship_meter(npc_id, compact=False):
    $ friendship = character_friendship(npc_id)
    $ level = next(title for threshold, title in character_relationship_levels if friendship >= threshold)
    vbox:
        spacing 12
        hbox:
            spacing 12
            if renpy.loadable(character_heart):
                add Transform(character_heart, xysize=(42, 42), fit="contain") yalign 0.5
            else:
                text "♥" color "#FF88C9" size 40 yalign 0.5
            text renpy.translate_string(level) size (31 if compact else 42) color "#FFF1C1" yalign 0.5
        bar:
            id "character_relationship_bar"
            value StaticValue(friendship, 100)
            xfill True
            ysize 18
            left_bar Solid("#FF88C9")
            right_bar Solid("#543455")
            thumb None
        text "{}%".format(friendship) id "character_relationship_value" size (28 if compact else 36) color "#FFC2E4"

screen character_relationship(npc_id):
    zorder 90
    frame:
        xalign 0.5
        ypos 32
        xsize 460
        padding (24, 15)
        background Solid("#21152BF5")
        vbox:
            spacing 10
            text renpy.translate_string(character_profiles[npc_id]["name"]):
                id "character_visit_name"
                size 35
                color "#FFF1C1"
            use character_relationship_meter(npc_id, compact=True)
            text (_("Разговор, угощение и игра занимают по 1 ч.") if npc_id in ("momo", "ironclad") else _("Разговор и угощение занимают по 1 ч.")):
                size 25
                color "#E9B2FF"

screen character_relationship_change(amount):
    zorder 160
    text "{:+d}%".format(amount):
        id "relationship_change_number"
        xcenter 1840
        ycenter 550
        font gui.interface_text_font
        size 84
        bold True
        color ("#FF88C9" if amount > 0 else "#83D8FF")
        outlines [(3, "#211229", 0, 0)]
        at squad_battle_number_motion
    timer 0.65 action Hide("character_relationship_change")

screen character_profile(npc_id, in_visit=False, from_contacts=False):
    modal True
    zorder 151
    default tab = "profile"
    $ profile = character_profiles[npc_id]
    $ can_interact = in_visit and not from_contacts
    $ close = Return() if can_interact else Hide("character_profile")
    $ close_id = "character_contact_profile_close" if from_contacts else "player_panel_close"

    # Close profiles restored from old saves that opened them from the corridor.
    if not in_visit and not from_contacts:
        timer 0.01 action close

    use nyra_player_panel(renpy.translate_string(profile["name"]), _("Закрыть профиль"), close, (1640, 1090), close_id=close_id):
        hbox:
            xalign 0.5
            ypos 136
            spacing 16
            for tab_id, title in (("profile", _("Профиль")), ("schedule", _("Расписание")), ("details", _("Подробности"))):
                textbutton title:
                    id ("character_profile_" + tab_id)
                    style "inventory_tab_button"
                    xysize (285, 70)
                    selected (tab == tab_id)
                    action SetScreenVariable("tab", tab_id)

        fixed:
            pos (60, 224)
            xysize (1520, 806)
            if tab == "profile":
                $ portrait = character_profile_portrait(npc_id)
                frame:
                    pos (26, 54)
                    xysize (414, 496)
                    padding (24, 24)
                    background Solid("#302039")
                    if portrait:
                        add Transform(portrait, xysize=(366, 448), fit="contain") align (0.5, 0.5)
                    else:
                        text renpy.translate_string(profile["name"])[0] align (0.5, 0.5) size 132 color "#E9B2FF"

                vbox:
                    pos (490, 85)
                    xsize 930
                    spacing 38
                    text renpy.translate_string(profile["description"]) size 43 color "#FFF1C1"
                    use character_relationship_meter(npc_id)
                    if can_interact and character_can_act(npc_id, "gift"):
                        textbutton _("Угостить едой"):
                            id "character_profile_gift"
                            style "inventory_action_button"
                            text_size 38
                            action Return("gift")
            elif tab == "schedule":
                if npc_id in character_schedules:
                    use character_profile_schedule(npc_id)
                else:
                    text _("Местоположение неизвестно.") align (0.5, 0.1) size 36 color "#FFF1C1"
            else:
                vbox:
                    pos (46, 54)
                    xsize 1410
                    spacing 32
                    text renpy.translate_string(profile["details"]) size 42 color "#FFF1C1"
                    if npc_id == "aurelia" and aurelia_night_seen:
                        text renpy.translate_string(profile["revealed_details"]) size 38 color "#E9B2FF"
                    text _("Любимая еда") id "character_favorite_food" size 42 color "#FFB2D9" bold True
                    for item_id in profile["likes"]:
                        text renpy.translate_string(item_database[item_id]["name"]) size 39 color "#FFF1C1"
                    if profile["dislikes"]:
                        text _("Нелюбимая еда") size 42 color "#9BDFFF" bold True
                        for item_id in profile["dislikes"]:
                            text renpy.translate_string(item_database[item_id]["name"]) size 39 color "#FFF1C1"
                    if profile.get("materials"):
                        text _("Любимые материалы") size 42 color "#9BDFFF" bold True
                        text ", ".join(renpy.translate_string(item_database[item_id]["name"]) for item_id in profile["materials"]):
                            size 39
                            color "#FFF1C1"
                            substitute False

screen character_profile_schedule(npc_id):
    $ hours, rooms = character_schedules[npc_id]
    $ today = calendar_weekday()
    $ active_slot = character_meeting_slot(npc_id)
    $ current_room = character_current_room(npc_id)
    if npc_id == "aurelia" and academy_aurelia_at_table():
        $ current_room = "dining_hall"
    $ cell_width = (1480 - 220) // len(hours)
    if current_room:
        $ place = renpy.translate_string(location_database[current_room]["name"])
        $ status = renpy.translate_string(_("Сейчас · {room}")).format(room=place)
    else:
        $ next_meeting = character_next_meeting(npc_id)
        if next_meeting:
            $ day, hour, room = next_meeting
            $ day_name = renpy.translate_string(academy_weekdays[day])
            $ place = renpy.translate_string(location_database[room]["name"])
            $ status = renpy.translate_string(_("Следующая встреча · {day}, {hour:02d}:00 · {room}")).format(day=day_name, hour=hour, room=place)
        else:
            $ status = renpy.translate_string(_("Местоположение неизвестно."))

    vbox:
        xalign 0.5
        xsize 1480
        spacing 8
        hbox:
            null width 220
            for start, end in hours:
                fixed:
                    xysize (cell_width, 46)
                    text "{:02d}:00–{:02d}:00".format(start, end) align (0.5, 0.5) size 31 color "#FFF1C1"
        for weekday, day_rooms in enumerate(rooms):
            fixed:
                xysize (1480, 62)
                add Solid("#482445" if weekday == today else "#25192D")
                hbox:
                    fixed:
                        xysize (220, 62)
                        text renpy.translate_string(academy_weekdays[weekday]) xpos 15 yalign 0.5 size 30 color "#FFF1C1"
                    for slot, room in enumerate(day_rooms):
                        fixed:
                            xysize (cell_width, 62)
                            if room and weekday == today and slot == active_slot:
                                add Solid("#67365B")
                            text (renpy.translate_string(location_database[room]["name"]) if room else "—"):
                                align (0.5, 0.5)
                                text_align 0.5
                                xmaximum (cell_width - 16)
                                size 30
                                color "#FFF1C1"
        text "{:02d}:00 · {}".format(game_calendar["hour"], status):
            id "character_schedule_status"
            xalign 0.5
            size 32
            color "#FFF1C1"
            substitute False


screen character_food_picker(npc_id):
    modal True
    zorder 150
    $ food = [item_id for item_id, item in item_database.items() if item.get("edible") and inventory_has(item_id)]
    $ title = renpy.translate_string(_("Угощение · {name}")).format(name=renpy.translate_string(character_profiles[npc_id]["name"]))

    use nyra_player_panel(title, _("Закрыть"), Return(), (980, 830)):
        viewport:
            pos (55, 163)
            xysize (870, 580)
            mousewheel True
            draggable True
            vbox:
                xfill True
                spacing 14
                if not food:
                    text _("В инвентаре нет еды для угощения.") size 37 color "#FFF1C1"
                for item_id in food:
                    $ food_name = renpy.translate_string(item_database[item_id]["name"])
                    textbutton "{} · ×{}".format(food_name, inventory_ingredient_portions(item_id)):
                        id ("character_food_" + item_id)
                        xfill True
                        style "inventory_action_button"
                        text_size 38
                        action Return(item_id)
