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


default momo_room_talks = {}
default momo_personal_talks = ()
default momo_lounge_followup_seen = False

init python:
    def momo_room_conversation(room, completed):
        scenes = (momo_conversations[room], momo_room_followups[room]) + momo_extra_conversations[room]
        return scenes[completed % len(scenes)]

    def momo_personal_topic(room):
        friendship = character_friendship("momo")
        return next((topic for topic in momo_personal_topics
                     if topic["room"] == room and friendship >= topic["friendship"]
                     and topic["id"] not in momo_personal_talks), None)

label momo_free_roam_visit:
    if not momo_is_present():
        jump academy_location

    $ momo_room = world_state["current_location"]
    $ momo_topic = momo_personal_topic(momo_room)
    $ momo_topic_title = momo_topic["title"] if momo_topic else ""
    $ momo_new_bond = False
    show momo happy at partner_position
    if character_visit_is_busy("momo"):
        call character_visit_busy("momo") from momo_after_busy_visit
        jump momo_free_roam_exit
    show screen momo_relationship
    window auto

label momo_free_roam_menu:
    menu:
        "Выбрать тему разговора" if room_can_chat("momo"):
            call room_conversation("momo") from room_topics_momo
            if not _return:
                jump momo_free_roam_menu
            $ momo_new_bond = _return == "bond"
        "Поговорить" if character_can_act("momo", "talk"):
            if momo_room == "dormitory_5_lounge" and not momo_lounge_followup_seen and "lounge_dispute" in alive_event_progress:
                call momo_lounge_followup(alive_event_progress["lounge_dispute"]) from momo_after_lounge_followup
                $ momo_lounge_followup_seen = True
            $ momo_room_count = momo_room_talks.get(momo_room, 0)
            call momo_talk(momo_room_conversation(momo_room, momo_room_count)) from momo_after_room_talk
            $ momo_new_bond = _return
            $ momo_room_talks[momo_room] = momo_room_count + 1

        "[momo_topic_title!t]" if momo_topic and character_can_act("momo", "talk"):
            call momo_talk(momo_topic["dialogue"]) from momo_after_personal_talk
            $ momo_new_bond = _return
            $ momo_personal_talks += (momo_topic["id"],)

        "О персонаже":
            call character_visit_profile("momo") from momo_after_visit_profile
            if _return == "gift":
                jump momo_free_roam_gift
            jump momo_free_roam_menu

        "Угостить едой" if character_can_act("momo", "gift"):
            jump momo_free_roam_gift

        "Сыграть в три миски" if world_state["current_location"] == "dormitory_5_lounge" and character_can_act("momo", "bowls"):
            call momo_bowls from momo_after_bowls
            $ momo_new_bond = _return

        "Сыграть в «Камень, ножницы, бумага»" if momo_room == "dormitory_5_lounge" and character_can_act("momo", "rps"):
            call momo_rps_match(True) from momo_after_rps_match
            $ momo_new_bond = momo_change_friendship("rps", 5 if _return > 0 else 3 if _return < 0 else 4)

        "Попрощаться":
            $ character_visit_farewell("momo")
            jump momo_free_roam_exit

label momo_free_roam_finish:
    if momo_new_bond:
        show momo explaining
        momo "[momo_bond_reply!t]"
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

    show aurelia neutral at partner_position
    if character_visit_is_busy("aurelia"):
        call character_visit_busy("aurelia") from aurelia_after_busy_visit
        jump aurelia_lounge_exit
    show screen character_relationship("aurelia")
    window auto
    if not aurelia_dark_aspect():
        call aurelia_holy_arrival from aurelia_after_holy_arrival

label aurelia_lounge_menu:
    menu:
        "Выбрать тему разговора" if room_can_chat("aurelia"):
            call room_conversation("aurelia") from room_topics_aurelia
            if not _return:
                jump aurelia_lounge_menu
        "Поговорить" if not aurelia_dark_aspect() and character_can_act("aurelia", "talk"):
            call aurelia_day_talk from aurelia_after_day_talk

        "Поговорить после заката" if aurelia_dark_aspect() and character_can_act("aurelia", "night_talk"):
            call aurelia_night_talk from aurelia_after_night_talk

        "О персонаже":
            call character_visit_profile("aurelia") from aurelia_after_lounge_profile
            if _return == "gift":
                jump aurelia_lounge_gift
            jump aurelia_lounge_menu

        "Угостить едой" if character_can_act("aurelia", "gift"):
            jump aurelia_lounge_gift

        "Попрощаться":
            $ character_visit_farewell("aurelia")
            jump aurelia_lounge_exit

label aurelia_lounge_finish:
    $ calendar_advance_hour()

label aurelia_lounge_exit:
    hide screen character_relationship
    hide aurelia
    jump academy_location

label aurelia_lounge_gift:
    call character_offer_food("aurelia") from aurelia_after_food_gift
    if _return is None:
        jump aurelia_lounge_menu
    jump aurelia_lounge_finish

label momo_talk(momo_scene):
    momo "[momo_scene[0]!t]"
    menu (question=renpy.translate_string(momo_scene[0]), question_speaker=character_name("momo"), question_portrait=character_portrait("momo")):
        "[momo_scene[1]!t]":
            $ momo_new_bond = momo_change_friendship("talk", 8)
            show momo happy
            momo "[momo_scene[3]!t]"
        "[momo_scene[2]!t]":
            $ momo_new_bond = momo_change_friendship("talk", -5)
            show momo neutral
            momo "[momo_scene[4]!t]"
    return momo_new_bond

label momo_lounge_followup(outcome):
    if outcome == "sofa":
        momo "Мы теперь начинаем у дивана, если кто-то занят за столом. Аурелия пришла на второй раунд и обыграла меня с первой попытки." id momo_lounge_followup_95ed9e7c
    elif outcome == "later":
        momo "Представляешь, Аурелия оставила мне место рядом с собой. Пока ждали остальных, она успела выучить все правила." id momo_lounge_followup_6b8c3961
    else:
        momo "Мы с Аурелией потом ещё сыграли. Она попросила в следующий раз объяснять правила обычным голосом. Мой шёпот, говорит, слышно через всю комнату." id momo_lounge_followup_91d4ebc8
    return

define momo_bond_reply = _("Если перед боем страшно, сожми рукоять и медленно выдохни. Меня это спасает, когда руки дрожат. А если забудешь, представь, что я рядом и напоминаю.")
define momo_bowls_prompt = _("Смотри, куда я кладу печенье. Сначала буду мешать медленно… А потом только успевай за лапками!")
define momo_bowls_win = _("Угадала! Забирай печенье. Я для тебя выбрала самое хрустящее.")
define momo_bowls_miss = _("Пусто! Но у меня припасено ещё одно. Иначе какой смысл звать тебя играть?")

label momo_bowls:
    momo "[momo_bowls_prompt!t]"
    window hide None
    $ momo_start_bowl, momo_swaps, momo_hidden_bowl = momo_bowl_round()
    call screen momo_bowl_table("look", cookie=momo_start_bowl)
    call screen momo_bowl_table("shuffle", moves=momo_swaps)
    call screen momo_bowl_table("choose")
    $ momo_bowl_choice = _return
    call screen momo_bowl_table("result", cookie=momo_hidden_bowl, picked=momo_bowl_choice)
    window auto

    if momo_bowl_choice == momo_hidden_bowl:
        $ momo_new_bond = momo_change_friendship("bowls", 7)
        show momo excited
        momo "[momo_bowls_win!t]"
    else:
        $ momo_new_bond = momo_change_friendship("bowls", 3)
        show momo giggling
        momo "[momo_bowls_miss!t]"
    return momo_new_bond
