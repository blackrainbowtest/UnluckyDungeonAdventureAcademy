transform aurelia_cafeteria_position:
    day01_partner_position
    xalign 0.78

init 1 python hide:
    sprites = renpy.list_files()
    for pose, fallback in {
        "greeting": "neutral", "warm_smile": "neutral", "thinking": "neutral",
        "talking": "neutral", "listening": "neutral", "explaining": "neutral",
        "curious": "neutral", "confused": "neutral", "worried": "neutral",
        "farewell": "neutral", "healing": "worried", "praying": "thinking",
        "devout": "explaining", "holding_food_basket": "talking",
        "sad": "worried", "relieved": "warm_smile",
    }.items():
        path = "images/characters/aurelia/sprites/aurelia_" + pose + ".webp"
        renpy.image(("aurelia_dormitory_sprite", pose),
                    day01_sprite("aurelia", pose if path in sprites else fallback, "Аурелия", sprites))

label aurelia_holy_arrival:
    window auto
    $ aurelia_restored = aurelia_heal_nyra()
    if aurelia_restored:
        show aurelia_dormitory_sprite worried
        aurelia "Найра, сядь на минутку. Дай руку." id aurelia_holy_arrival_6b0c8cd4
        show aurelia_dormitory_sprite healing
        aurelia "Спасибо скажешь, когда перестанешь морщиться." id aurelia_holy_arrival_ab9aade2
        "Найра восстанавливает [aurelia_restored] HP."
        show aurelia_dormitory_sprite warm_smile

    if aurelia_journal_quest() and quest_status(aurelia_journal_quest()) == "ready":
        call aurelia_quest_return from aurelia_after_quest_return
    elif aurelia_toy_offer():
        call aurelia_offer_toy from aurelia_after_offer_toy

    if aurelia_open_food_offer():
        show aurelia_dormitory_sprite holding_food_basket
        aurelia "Я сегодня собираю еду для приюта. Если можешь поделиться, скажи. Детям и простой хлеб пригодится." id aurelia_after_offer_toy_cc508677
    return

label aurelia_holy_topics:
    show aurelia_dormitory_sprite listening
    menu:
        "Расскажи о Священном Свете":
            show aurelia_dormitory_sprite devout
            aurelia "Каждое утро я прошу Свет подсказать, кому сегодня нужна помощь. Иногда ответ приходит ещё до конца молитвы. Обычно он стучит в дверь и просит одолжить полотенце." id aurelia_holy_topics_df71f082
            nyra "А ты одалживаешь?"
            aurelia "Держу два чистых у двери. Свет ведь может послать сразу двоих." id aurelia_holy_topics_796b44db

        "Почему монстры злые?":
            nyra "Если крыса бросается на меня от голода, почему ты называешь её злой?"
            show aurelia_dormitory_sprite thinking
            aurelia "Я бы назвала её голодной. А если бы она вцепилась тебе в сапог, я бы сначала помогла, а потом уже подбирала слово." id aurelia_holy_topics_51e05bb4

        "Почему ты веришь только в Свет?" if world_state["current_location"] == "library":
            show aurelia_dormitory_sprite praying
            aurelia "В храме меня учили верить, что Свет один. Но если человек другой веры накормил голодного, я спрошу у него рецепт, а потом могу и о вере поговорить." id aurelia_holy_topics_00eed068

        "Почему тебя называют Святой?" if world_state["current_location"] == "dormitory_5_lounge":
            show aurelia_dormitory_sprite confused
            aurelia "В храме объявили об этом так торжественно, что я неделю не решалась сказать, что потеряла ключ от кладовки." id aurelia_holy_topics_366f9cbb
            show aurelia_dormitory_sprite warm_smile
            aurelia "С тех пор прошу звать меня по имени. Особенно когда нужно попросить помощи." id aurelia_holy_topics_3ec15765

        "Поговорить о стирке" if world_state["current_location"] == "dormitory_5_laundry":
            show aurelia_dormitory_sprite talking
            aurelia "Я попросила Свет указать, куда делся второй носок. Потом проверила рукав. В следующий раз начну с рукава." id aurelia_holy_topics_5b72359b

        "Пожертвовать храму 10 монет" if character_can_act("aurelia", "temple_donation"):
            if aurelia_donate_gold():
                show aurelia_dormitory_sprite warm_smile
                aurelia "Спасибо. В храме меняют лампы у входа. Теперь даже вечером будет видно, куда идти." id aurelia_holy_topics_4f3389a3
            else:
                show aurelia_dormitory_sprite warm_smile
                aurelia "Оставь монеты на обед. Я могу передать твоё доброе пожелание." id aurelia_holy_topics_13941c6c

        "Помочь с едой для приюта" if aurelia_food_offer_available():
            show aurelia_dormitory_sprite holding_food_basket
            aurelia "Если можешь, собери немного еды для приюта. Хлеб тоже подойдёт. Только оставь себе обед, ладно?" id aurelia_holy_topics_ca80885f
            call screen aurelia_food_donation
            if _return and aurelia_donate_food(_return):
                show aurelia_dormitory_sprite warm_smile
                aurelia "Спасибо! Разложу всё по порциям, чтобы хватило тем, кто ещё не вернулся." id aurelia_holy_topics_44f0a267

        "Закончить разговор":
            show aurelia_dormitory_sprite farewell
            aurelia "Пусть Свет хранит тебя, Найра. Увидимся." id aurelia_holy_topics_e18a0860

    return

label aurelia_offer_toy:
    show aurelia_dormitory_sprite worried
    if aurelia_toy_refusals >= 2:
        show aurelia_dormitory_sprite sad
        aurelia "Она всё-таки спустилась в канализацию. Воспитательница заметила, когда нашла открытый люк. Её ищут с утра." id aurelia_offer_toy_5b20efe7
        aurelia "Караул осмотрел двор. В стоки они ещё не спускались. Найра, я уже не знаю, к кому обратиться." id aurelia_offer_toy_fd10f6a3
        nyra "Покажи, где люк. Я спущусь."
        $ quest_begin_story(aurelia_search_quest)
        return
    if aurelia_toy_refusals:
        aurelia "Она вчера пыталась открыть решётку сама. Воспитательница её остановила. Найра, ты сейчас можешь помочь?" id aurelia_offer_toy_82e7ea0c
    else:
        aurelia "У девочки из приюта игрушка упала в решётку во дворе. Тряпичный заяц с одним ухом. Она говорит, что второе ухо он потерял, пока сторожил её сон." id aurelia_offer_toy_66cdd528
        aurelia "Ты умеешь искать дорогу под землёй. Сходишь за зайцем?" id aurelia_offer_toy_61da27c8
    menu (keep_question=True):
        "Я поищу игрушку":
            $ quest_begin_story(aurelia_toy_quest)
            show aurelia_dormitory_sprite warm_smile
            aurelia "Спасибо. Скажу воспитательнице, чтобы оставила девочку при себе, пока тебя нет." id aurelia_offer_toy_303e9cc9
        "Я не могу помочь":
            $ aurelia_decline_toy()
            aurelia "Хорошо. Я попробую найти кого-нибудь ещё." id aurelia_offer_toy_29e0e510
    return

label aurelia_quest_return:
    if aurelia_journal_quest() == aurelia_search_quest:
        show aurelia_dormitory_sprite sad
        nyra "Я нашла её. Дальше, за решёткой. Заяц был рядом."
        aurelia "Я обещала, что мы найдём зайца. Наверное, она решила, что мне некогда, и пошла сама." id aurelia_quest_return_96fc7bb0
        aurelia "Можно я отнесу его в приют? Там должны узнать об этом от меня." id aurelia_quest_return_5d49338f
    else:
        show aurelia_dormitory_sprite relieved
        nyra "Держи. Второго уха я так и не нашла."
        aurelia "Одного хватит. Она каждое утро спрашивала, не вернулся ли он." id aurelia_quest_return_294d9406
        aurelia "Возьми мой венец. В подземелье тебе его помощь ещё пригодится." id aurelia_quest_return_7884a4ba
    if not aurelia_complete_quest():
        aurelia "У тебя нет свободного места для венца. Я подержу его у себя до нашей следующей встречи." id aurelia_quest_return_516bedb1
    return
