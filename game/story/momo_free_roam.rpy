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
        _("Помнишь, как я вызвалась показать тебе общежитие? Сегодня сама пришла с бельём в душевую. Теперь вешаю стрелку к прачечной ровно там, где свернула."),
        _("Давай я подержу указатель, пока ты его клеишь."),
        _("Ты и с новой стрелкой умудришься заблудиться."),
        _("Тогда держи повыше. А если стрелка будет кривой, скажем, что так лучше видно."),
        _("Возможно. Но я сейчас правда стараюсь, знаешь?"),
    ),
    "dormitory_5_lounge": (
        _("Я опять испекла печенье для вечера игр. В прошлый раз сидела тут одна и съела половину, пока ждала. Как думаешь, лучше раздать приглашения лично?"),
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
define dormitory_guest_details = {
    "momo": ("day01_momo_sprite", _("Поговорить с Момо"), "momo_free_roam_visit"),
    "aurelia": ("aurelia_dormitory_sprite", _("Поговорить с Аурелией"), "aurelia_lounge_visit"),
}

image aurelia_dormitory_sprite neutral = day01_sprite("aurelia", "neutral", _("Аурелия Фоксблейд"), renpy.list_files())

default momo_bond_earned = False
default momo_action_dates = {}
default momo_room_talks = {}
default momo_personal_talks = ()
default momo_lounge_followup_seen = False

init python:
    def dormitory_guests(location):
        if not day_01_completed:
            return ()
        return tuple(guest for guest in dormitory_guest_details
                     if character_current_room(guest) == location)

    def momo_is_present():
        return "momo" in dormitory_guests(world_state["current_location"])

    def momo_friendship():
        return character_friendship("momo")

    def momo_can_act(activity):
        return character_can_act("momo", activity)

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

        character_change_friendship("momo", activity, amount)
        if momo_friendship() == 100 and not momo_bond_earned:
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

label momo_free_roam_menu:
    menu:
        "Поговорить" if momo_can_act("talk"):
            if momo_room == "dormitory_5_lounge" and not momo_lounge_followup_seen and "lounge_dispute" in alive_event_progress:
                call momo_lounge_followup(alive_event_progress["lounge_dispute"]) from momo_after_lounge_followup
                $ momo_lounge_followup_seen = True
            $ momo_room_count = momo_room_talks.get(momo_room, 0)
            call momo_talk(momo_room_conversation(momo_room, momo_room_count)) from momo_after_room_talk
            $ momo_new_bond = _return
            $ momo_room_talks[momo_room] = momo_room_count + 1

        "[momo_topic_title!t]" if momo_topic and momo_can_act("talk"):
            call momo_talk(momo_topic["dialogue"]) from momo_after_personal_talk
            $ momo_new_bond = _return
            $ momo_personal_talks += (momo_topic["id"],)

        "О персонаже":
            call screen character_profile("momo", in_visit=True)
            if _return == "gift":
                jump momo_free_roam_gift
            jump momo_free_roam_menu

        "Угостить едой" if momo_can_act("gift"):
            jump momo_free_roam_gift

        "Сыграть в три миски" if world_state["current_location"] == "dormitory_5_lounge" and momo_can_act("bowls"):
            call momo_bowls from momo_after_bowls
            $ momo_new_bond = _return

        "Сыграть в «Камень, ножницы, бумага»" if momo_room == "dormitory_5_lounge" and momo_can_act("rps"):
            call momo_rps_match(True) from momo_after_rps_match
            $ momo_new_bond = momo_change_friendship("rps", 5 if _return > 0 else 3 if _return < 0 else 4)

        "Попрощаться":
            jump momo_free_roam_exit

label momo_free_roam_finish:
    if momo_new_bond:
        show day01_momo_sprite explaining
        day01_momo "[momo_bond_reply!t]"
        $ renpy.notify(renpy.translate_string(_("Дружба с Момо · постоянно +{amount} к атаке")).format(amount=momo_bond_attack))

    $ calendar_advance_hour()

label momo_free_roam_exit:
    hide screen momo_relationship
    jump academy_location

label momo_free_roam_gift:
    call character_offer_food("momo") from momo_after_food_gift
    if _return is None:
        jump momo_free_roam_menu
    $ momo_new_bond = _return
    jump momo_free_roam_finish

label aurelia_lounge_visit:
    if "aurelia" not in dormitory_guests(world_state["current_location"]):
        jump academy_location

    show aurelia_dormitory_sprite neutral at day01_partner_position
    show screen character_relationship("aurelia")
    window auto

label aurelia_lounge_menu:
    menu:
        "Поговорить" if not aurelia_dark_aspect() and character_can_act("aurelia", "talk"):
            call aurelia_day_talk from aurelia_after_day_talk

        "Поговорить после заката" if aurelia_dark_aspect() and character_can_act("aurelia", "night_talk"):
            call aurelia_night_talk from aurelia_after_night_talk

        "О персонаже":
            call screen character_profile("aurelia", in_visit=True)
            if _return == "gift":
                jump aurelia_lounge_gift
            jump aurelia_lounge_menu

        "Угостить едой" if character_can_act("aurelia", "gift"):
            jump aurelia_lounge_gift

        "Попрощаться":
            jump aurelia_lounge_exit

label aurelia_lounge_finish:
    $ calendar_advance_hour()

label aurelia_lounge_exit:
    hide screen character_relationship
    hide aurelia_dormitory_sprite
    jump academy_location

label aurelia_lounge_gift:
    call character_offer_food("aurelia") from aurelia_after_food_gift
    if _return is None:
        jump aurelia_lounge_menu
    jump aurelia_lounge_finish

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

label momo_lounge_followup(outcome):
    if outcome == "sofa":
        day01_momo "Мы теперь начинаем у дивана, если кто-то занят за столом. Аурелия пришла на второй раунд и обыграла меня с первой попытки."
    elif outcome == "later":
        day01_momo "Представляешь, Аурелия оставила мне место рядом с собой. Пока ждали остальных, она успела выучить все правила."
    else:
        day01_momo "Мы с Аурелией потом ещё сыграли. Она попросила в следующий раз объяснять правила обычным голосом. Мой шёпот, говорит, слышно через всю комнату."
    return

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
    use character_relationship("momo")
