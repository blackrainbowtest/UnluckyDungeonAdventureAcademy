define momo_hours = ((6, 9), (12, 14), (16, 19), (19, 22))
define momo_schedule = (
    ("dormitory_5_kitchen", "dormitory_5_corridor", "dormitory_5_lounge", "dormitory_5_lounge"),       # Monday
    ("dormitory_5_bathroom", "dormitory_5_kitchen", "dormitory_5_laundry", "dormitory_5_lounge"),        # Tuesday
    ("dormitory_5_corridor", "dormitory_5_lounge", "dormitory_5_kitchen", "dormitory_5_bathroom"),       # Wednesday
    ("dormitory_5_kitchen", "dormitory_5_corridor", "dormitory_5_laundry", "dormitory_5_lounge"),        # Thursday
    ("dormitory_5_bathroom", "dormitory_5_kitchen", "dormitory_5_lounge", "dormitory_5_corridor"),        # Friday
    ("dormitory_5_laundry", "dormitory_5_lounge", "dormitory_5_bathroom", "dormitory_5_lounge"),         # Saturday
    ("dormitory_5_kitchen", "dormitory_5_lounge", "dormitory_5_corridor", "dormitory_5_kitchen"),        # Sunday
)

# Each scene has a prompt, two answers and Momo's response to each answer.
define momo_conversations = {
    "dormitory_5_corridor": (
        _("Пытаюсь повесить указатель к прачечной. Вчера кто-то по старой стрелке пришёл с бельём в душевую. Кто-то — это я."),
        _("Давай я подержу указатель, пока ты его клеишь."),
        _("Ты и с новой стрелкой умудришься заблудиться."),
        _("Тогда держи повыше. А если стрелка будет кривой, скажем, что так лучше видно."),
        _("Возможно. Но я сейчас правда стараюсь, знаешь?"),
    ),
    "dormitory_5_lounge": (
        _("Хочу устроить вечер игр. Только в прошлый раз пришла одна я. Печенье, правда, не пропало."),
        _("Позови меня, когда определишься с днём. Я приду."),
        _("Может, им просто скучно с тобой играть?"),
        _("Договорились. И первую партию начнём без ожидания остальных."),
        _("Если тебе скучно, так и скажи. За остальных отвечать не надо."),
    ),
    "dormitory_5_kitchen": (
        _("Я пробую заварить чай, как дома. Но дома я никогда не смотрела на часы, и теперь не помню, сколько ждать."),
        _("Налей нам по полчашки. Если слабый, дадим ему ещё минуту."),
        _("Оставь. От твоих экспериментов одна грязная посуда."),
        _("Точно! И если получится слишком крепко, поделим вину поровну."),
        _("Посуда моя. А чай я тогда попробую сама."),
    ),
    "dormitory_5_bathroom": (
        _("Ты не видела заколку у зеркала? Синюю, с отколотым уголком. Мне её сестра подарила."),
        _("Давай посмотрим у раковин. Маленькие вещи легко не заметить."),
        _("Из-за старой заколки столько суеты?"),
        _("Спасибо. Я даже не помню, когда в последний раз выходила из дома без неё."),
        _("Для меня это не просто заколка. Ладно, я ещё поищу."),
    ),
    "dormitory_5_laundry": (
        _("Машинка опять съела носок. Если найду его в подземелье у слизня, даже не удивлюсь."),
        _("Проверь под резинкой у дверцы. У меня там однажды застряла перчатка."),
        _("Если бы ты хоть раз стирала аккуратно, ничего бы не пропадало."),
        _("А вот же он! Найра, ты только что раскрыла дело о пропавшем носке."),
        _("Я хотела пожаловаться на машинку, а не выслушать лекцию."),
    ),
}

define momo_bond_attack = 2
default momo_bond_earned = False
default momo_action_dates = {}
default momo_room_talks = {}
default momo_personal_talks = ()

init python:
    def momo_meeting_slot():
        hour = game_calendar["hour"]
        for index, (start, end) in enumerate(momo_hours):
            if start <= hour < end:
                return index
        return None

    def momo_scheduled_room():
        slot = momo_meeting_slot()
        if slot is not None:
            return momo_schedule[calendar_weekday()][slot]
        return None

    def momo_next_meeting():
        weekday = calendar_weekday()
        for index, (start, _end) in enumerate(momo_hours):
            if game_calendar["hour"] < start:
                return weekday, start, momo_schedule[weekday][index]

        tomorrow = (weekday + 1) % len(momo_schedule)
        return tomorrow, momo_hours[0][0], momo_schedule[tomorrow][0]

    def momo_is_present():
        return day_01_completed and momo_scheduled_room() == world_state["current_location"]

    def momo_friendship():
        return player_contacts.get("momo", {}).get("friendship", 40)

    def momo_can_act(activity):
        return momo_action_dates.get(activity) != (game_calendar["day"], game_calendar["month"])

    def momo_room_conversation(room, completed):
        scenes = (momo_conversations[room],) + momo_extra_conversations[room]
        return scenes[completed % len(scenes)]

    def momo_personal_topic(room):
        friendship = momo_friendship()
        return next((topic for topic in momo_personal_topics
                     if topic["room"] == room and friendship >= topic["friendship"]
                     and topic["id"] not in momo_personal_talks), None)

    def momo_change_friendship(activity, amount):
        global momo_bond_earned
        if not momo_can_act(activity):
            return False

        day01_add_momo_contact()
        previous = momo_friendship()
        current = max(0, min(100, previous + amount))
        player_contacts["momo"]["friendship"] = current
        momo_action_dates[activity] = (game_calendar["day"], game_calendar["month"])
        if current != previous:
            notice = renpy.translate_string(_("Отношения с Момо: {change:+d}%"))
            renpy.notify(notice.format(change=current - previous))
        if current == 100 and not momo_bond_earned:
            momo_bond_earned = True
            return True
        return False

label momo_free_roam_visit:
    if not momo_is_present():
        jump academy_location

    $ momo_room = world_state["current_location"]
    $ momo_topic = momo_personal_topic(momo_room)
    $ momo_topic_title = momo_topic["title"] if momo_topic else ""
    $ momo_new_bond = False
    show day01_momo_sprite happy at day01_partner_position
    show screen momo_relationship
    window auto

    menu:
        "Поговорить" if momo_can_act("talk"):
            $ momo_room_count = momo_room_talks.get(momo_room, 0)
            call momo_talk(momo_room_conversation(momo_room, momo_room_count)) from momo_after_room_talk
            $ momo_new_bond = _return
            $ momo_room_talks[momo_room] = momo_room_count + 1

        "[momo_topic_title!t]" if momo_topic and momo_can_act("talk"):
            call momo_talk(momo_topic["dialogue"]) from momo_after_personal_talk
            $ momo_new_bond = _return
            $ momo_personal_talks += (momo_topic["id"],)

        "Угостить хлебом с вареньем" if momo_can_act("gift") and inventory_has("bread_with_jam"):
            if inventory_remove("bread_with_jam"):
                $ momo_new_bond = momo_change_friendship("gift", 6)
                show day01_momo_sprite excited
                day01_momo "[momo_gift_reply!t]"

        "Сыграть в три миски" if world_state["current_location"] == "dormitory_5_lounge" and momo_can_act("bowls"):
            call momo_bowls from momo_after_bowls
            $ momo_new_bond = _return

        "Сыграть в «Камень, ножницы, бумага»" if momo_room == "dormitory_5_lounge" and momo_can_act("rps"):
            call momo_rps_match(True) from momo_after_rps_match
            $ momo_new_bond = momo_change_friendship("rps", 5 if _return > 0 else 3 if _return < 0 else 4)

        "Попрощаться":
            pass

    if momo_new_bond:
        show day01_momo_sprite explaining
        day01_momo "[momo_bond_reply!t]"
        $ renpy.notify(renpy.translate_string(_("Дружба с Момо · постоянно +{amount} к атаке")).format(amount=momo_bond_attack))

    hide screen momo_relationship
    jump academy_location

label momo_talk(momo_scene):
    day01_momo "[momo_scene[0]!t]"
    menu:
        "[momo_scene[1]!t]":
            $ momo_new_bond = momo_change_friendship("talk", 8)
            show day01_momo_sprite happy
            day01_momo "[momo_scene[3]!t]"
        "[momo_scene[2]!t]":
            $ momo_new_bond = momo_change_friendship("talk", -5)
            show day01_momo_sprite neutral
            day01_momo "[momo_scene[4]!t]"
    return momo_new_bond

define momo_gift_reply = _("О, с вареньем! Дай угадаю: у тебя тоже больше варенья оказалось на пальцах, чем на хлебе?")
define momo_bond_reply = _("Если перед боем страшно, сожми рукоять и медленно выдохни. Меня это спасает, когда руки дрожат. А если забудешь, представь, что я рядом и напоминаю.")
define momo_bowls_prompt = _("Одна из трёх мисок прячет печенье. Я уже всё перемешала. На какую ставишь?")
define momo_bowls_win = _("Угадала! Забирай печенье. Я для тебя выбрала самое хрустящее.")
define momo_bowls_miss = _("Пусто! Но у меня припасено ещё одно. Иначе какой смысл звать тебя играть?")

label momo_bowls:
    $ momo_hidden_bowl = renpy.random.randint(1, 3)
    day01_momo "[momo_bowls_prompt!t]"
    menu:
        "Левая миска":
            $ momo_bowl_choice = 1
        "Средняя миска":
            $ momo_bowl_choice = 2
        "Правая миска":
            $ momo_bowl_choice = 3

    if momo_bowl_choice == momo_hidden_bowl:
        $ momo_new_bond = momo_change_friendship("bowls", 7)
        show day01_momo_sprite excited
        day01_momo "[momo_bowls_win!t]"
    else:
        $ momo_new_bond = momo_change_friendship("bowls", 3)
        show day01_momo_sprite giggling
        day01_momo "[momo_bowls_miss!t]"
    return momo_new_bond

screen momo_relationship():
    zorder 90
    $ friendship = momo_friendship()
    frame:
        xalign 0.5
        ypos 32
        xsize 560
        padding (24, 18)
        background Solid("#21152BF5")
        vbox:
            spacing 10
            text _("Отношения с Момо · [friendship]%"):
                id "momo_relationship_value"
                xalign 0.5
                size 36
                color "#FFF1C1"
            bar:
                value StaticValue(friendship, 100)
                xfill True
                ysize 18
                left_bar Solid("#E9B2FF")
                right_bar Solid("#543455")
                thumb None

screen momo_weekly_schedule():
    modal True
    zorder 150
    $ today = calendar_weekday()
    $ active_slot = momo_meeting_slot()
    $ current_room = momo_scheduled_room()

    if current_room:
        $ room_name = renpy.translate_string(location_database[current_room]["name"])
        $ status = renpy.translate_string(_("Момо сейчас здесь · {room}")).format(room=room_name)
    else:
        $ next_weekday, next_hour, next_room = momo_next_meeting()
        $ next_day = renpy.translate_string(academy_weekdays[next_weekday])
        $ room_name = renpy.translate_string(location_database[next_room]["name"])
        $ status = renpy.translate_string(_("Момо занята. Следующая встреча · {day}, {hour:02d}:00 · {room}")).format(day=next_day, hour=next_hour, room=room_name)

    use nyra_player_panel(_("Расписание Момо"), _("Закрыть"), Hide("momo_weekly_schedule"), (2070, 1120)):
        vbox:
            xalign 0.5
            ypos 162
            xsize 1910
            spacing 10
            hbox:
                spacing 10
                xoffset 10
                null width 242
                for slot, (start, end) in enumerate(momo_hours):
                    fixed:
                        xysize (400, 50)
                        text "{:02d}:00–{:02d}:00".format(start, end):
                            align (0.5, 0.5)
                            size 34
                            color ("#FFF1C1" if slot == active_slot else "#E9B2FF")

            for weekday, rooms in enumerate(momo_schedule):
                frame:
                    xfill True
                    background Solid("#482445" if weekday == today else "#25192D")
                    padding (10, 6)
                    hbox:
                        spacing 10
                        fixed:
                            xysize (242, 82)
                            text renpy.translate_string(academy_weekdays[weekday]) yalign 0.5 size 30 color "#FFF1C1"
                        for slot, room in enumerate(rooms):
                            fixed:
                                xysize (400, 82)
                                if weekday == today and slot == active_slot:
                                    add Solid("#67365B")
                                text renpy.translate_string(location_database[room]["name"]):
                                    align (0.5, 0.5)
                                    xmaximum 380
                                    text_align 0.5
                                    size 31
                                    color "#FFF1C1"

            text status:
                id "momo_schedule_status"
                xalign 0.5
                size 34
                color "#FFF1C1"
                substitute False
