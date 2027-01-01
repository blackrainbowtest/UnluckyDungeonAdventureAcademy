default ironclad_talk_count = 0
default ironclad_respect_seen = False

label ironclad_visit:
    window auto
    show ironclad neutral at partner_position
    show screen character_relationship("ironclad")
    if "ironclad" not in player_contacts:
        $ player_contacts["ironclad"] = {"friendship": forge_initial_friendship()}
        $ nyra_meet_character("ironclad")
        ironclad "Зови меня Айронклад! Ну-ка, возьми эту заготовку обеими руками. Хочу увидеть, как ты держишь вес." id ironclad_visit_2a632fa9
        if character_friendship("ironclad") >= 20:
            ironclad "Ха! Вот это хват. Ставь на наковальню. Я покажу, как не спустить всю силу на первый удар." id ironclad_visit_d89e3420
        else:
            ironclad "Руки у тебя тонкие. Ноги поставь шире и опусти плечи. Давай ещё раз, я подержу дальний край." id ironclad_visit_949c4efc

label ironclad_menu:
    hide screen character_relationship
    menu:
        "Выбрать тему разговора" if room_can_chat("ironclad"):
            call room_conversation("ironclad") from room_topics_ironclad
            if not _return:
                jump ironclad_menu
            $ calendar_advance_hour()
            jump academy_location
        "Рассказать о Нами" if nyra_character_has_met("nami") and not shelter.get("tools") and "ironclad" not in squad_members:
            call shelter_tools from ironclad_nami_return
        "Поговорить" if character_can_act("ironclad", "talk"):
            if character_visit_is_busy("ironclad"):
                call character_visit_busy("ironclad") from ironclad_after_busy_visit
                jump ironclad_menu
            show screen character_relationship("ironclad")
            call ironclad_talk from ironclad_after_talk
            $ character_change_friendship("ironclad", "talk", 3)
            $ calendar_advance_hour()
        "Вызвать Айронклад на армрестлинг" if character_can_act("ironclad", "arm_wrestle"):
            show screen character_relationship("ironclad")
            call ironclad_arm_wrestle from ironclad_after_arm_wrestle
        "Подарить материал" if character_can_act("ironclad", "gift"):
            window hide
            call screen ironclad_material_picker
            if _return and inventory_remove(_return):
                $ gifted_material = _return
                $ favored = gifted_material in character_profiles["ironclad"]["materials"]
                $ character_change_friendship("ironclad", "gift", 6 if favored else 2)
                $ calendar_advance_hour()
                show screen character_relationship("ironclad")
                window auto
                $ forge_response = renpy.translate_string(after_cycle(("ore", favored), forge_thanks[favored]))
                ironclad "[forge_response]"
        "Угостить едой" if character_can_act("ironclad", "gift"):
            jump ironclad_food_gift
        "О персонаже":
            window hide
            call character_visit_profile("ironclad") from ironclad_after_visit_profile
            window auto
            if _return == "gift":
                jump ironclad_food_gift
        "Медная руда для урока" if alive_event_progress.get("ironclad_ore") == "active":
            call alive_ironclad_deliver_ore from ironclad_after_alive_ore
        "Уйти":
            $ character_visit_farewell("ironclad")
            jump academy_location
    jump ironclad_menu

label ironclad_food_gift:
    show screen character_relationship("ironclad")
    call character_offer_food("ironclad") from ironclad_after_food_gift
    if _return is not None:
        $ calendar_advance_hour()
    jump ironclad_menu

label ironclad_talk:
    if character_friendship("ironclad") >= 45 and not ironclad_respect_seen:
        ironclad "Найра, помнишь, как я на твои руки посмотрела в первый день? Я решила, что с тобой в вылазку лучше не ходить. И промахнулась."
        nyra "Потому что я теперь сильнее?"
        ironclad "Потому что ты видишь, когда надо отойти и когда бить. Я бы на твоём месте ломилась напрямик. Покажешь мне как-нибудь, как выбираешь момент?"
        $ ironclad_respect_seen = True
        return

    $ ironclad_talk_index = ironclad_talk_count % (5 if day_02_aurelia_met else 4)
    if ironclad_talk_index == 0:
        ironclad "Следи за отметкой на наковальне. Зелёная — бей. Пропустила? Жди следующей. Один удар впустую дешевле кривого клинка."
    elif ironclad_talk_index == 1:
        ironclad "В гильдию меня взяли после того, как я принесла им свой первый кинжал и сама показала трещину у рукояти. Его так и не продали. У меня дома до сих пор висит."
    elif ironclad_talk_index == 2:
        ironclad "Roofbreaker я выковала сама. Ребята в гильдии смеялись, что им разве что крышу сносить. Теперь попросят починить крышу — сначала проверяют, какой молот у меня в руках."
    elif ironclad_talk_index == 3:
        ironclad "Момо вчера попросила устроить гонку с мешками угля. Пока я перекидывала мешок повыше, она уже была у двери. В следующий раз дам ей мешок побольше."
        nyra "А себе?"
        ironclad "Себе два. Чтоб уж по-честному."
    elif aurelia_night_seen:
        ironclad "Аурелия после заката велела встретить её с молотом и сказала, что хочет искр. Я разожгла горн. Оказалось, она звала меня на спарринг. Вот зачем говорить загадками?"
        nyra "И как спарринг?"
        ironclad "Хороший. Повторю, если в следующий раз так и скажет."
    else:
        ironclad "Аурелия принесла Foxblade на осмотр. Клинок отличной работы. И знаешь, о чём она меня спросила? Хватит ли масла на всю группу, если она возьмёт только половину флакона."
    $ ironclad_talk_count += 1
    return

label ironclad_arm_wrestle:
    if not character_can_act("ironclad", "arm_wrestle"):
        return
    ironclad "Локоть сюда. Если стол заскрипит, держи руку ровно. Это столу страшно."
    menu:
        "Попробовать взять силой":
            $ ironclad_match_won = player_stat_value("atk") >= 12
        "Выдержать первый рывок":
            $ ironclad_match_won = player_stat_value("vit") >= 11
        "Отложить на другой раз":
            ironclad "Ладно. Стол никуда не денется."
            return
    if ironclad_match_won:
        ironclad "Есть! Чисто положила. С меня реванш, как только перестану улыбаться."
    else:
        ironclad "Моя взяла. Хочешь совет? Подтяни локоть ближе к себе. Дальше дело тренировки."
    $ character_change_friendship("ironclad", "arm_wrestle", 5 if ironclad_match_won else 3)
    $ calendar_advance_hour()
    return
