default cael_watch_choice = None
default cael_map_joke = False

label cael_visit:
    if not cael_available() or world_state["current_location"] != "academy_classroom":
        jump academy_location
    show nyra curious at nyra_courtyard_position
    show cael neutral at partner_position
    window auto
    if cael_watch_choice in ("share","wait") and cael_watch_choice not in personal_stories_heard:
        $ personal_stories_heard.add(cael_watch_choice)
        if cael_watch_choice == "share":
            cael "Я уже пообедал. Да, сидя. Да, обе перчатки снял. Что ещё у нас по списку?" id cael_break_1
        else:
            cael "Я оставил тебе место у двери. Вдвоём отсюда прекрасно видно, кто крадётся к пирожкам." id cael_break_2
    elif "cael_intro" not in personal_stories_heard:
        $ personal_stories_heard.add("cael_intro")
        cael "Заходи. Только потише. На последней парте человек впервые за неделю выспался." id cael_break_3
    else:
        $ cael_greeting = after_cycle("cael_greeting", (_("Заходи. Я как раз освободил стул. Книги посидят и на полу."), _("Если ищешь мел, он в коробке из-под печенья. Печенье тоже там. Осторожнее."), _("Подержишь угол карты? Вот так. А то река всё время сворачивается в трубочку.")))
        cael "[cael_greeting!t]"
label cael_topics:
    menu:
        "Выбрать тему разговора" if room_can_chat("cael"):
            call room_conversation("cael") from room_topics_cael
            if not _return:
                jump cael_topics
        "Вы правда держали карту вверх ногами?" if "cael0" not in personal_stories_heard:
            $ personal_stories_heard.add("cael0")
            show cael map
            cael "Совершенно верно. И сорок человек пошли за мной." id cael_break_4
            nyra "И далеко вы ушли?" id cael_break_5
            show cael smile
            cael "До кухни. Там повар выдал нам сорок мисок каши и очень точные указания, куда идти дальше." id cael_break_6
            menu:
                "Запишем как первую победу над голодом.":
                    $ cael_map_joke = True
                    cael "Сошлись на повара. Я заинтересованная сторона." id cael_break_7
                "Вам не было стыдно?":
                    show cael neutral
                    cael "До ужаса. Поэтому на уроке я рассказываю об этом первым. Потом вам легче поднять руку и сказать, что вы потерялись." id cael_break_8
        "Почему вы всегда стоите у двери?" if "cael1" not in personal_stories_heard:
            $ personal_stories_heard.add("cael1")
            show cael neutral
            cael "Считаю. Сколько вошло, сколько вышло. Если кто-то задержался, я иду проверить." id cael_break_9
            nyra "Даже здесь?" id cael_break_10
            cael "Однажды я привёл с перевала двенадцать учеников. В списке было двенадцать имён. Я сдал отчёт и лёг спать." id cael_break_11
            cael "Под утро меня разбудил конюх. Его сын нёс наши фонари. Мальчишку в список никто не внёс." id cael_break_12
            nyra "Вы его нашли?" id cael_break_13
            show cael smile
            cael "Он сам нас нашёл. Пришёл к завтраку, забрал мою булочку и сказал, что это за ночную смену." id cael_break_14
            show cael neutral
            cael "Теперь я считаю дважды. Иногда трижды. Тайдборн уже грозился вынести меня вместе с дверью." id cael_break_15
            menu:
                "Я пересчитаю. А вы идите обедать.":
                    $ cael_watch_choice = "share"
                    "Каэль протягивает Найре список. Пальцы в латной перчатке разжимаются только со второй попытки." id cael_break_16
                    nyra "Себя вы опять забыли вписать." id cael_break_17
                    show cael smile
                    cael "Тогда впиши. Каэль. Сегодня под твоей защитой." id cael_break_18
                "Подвиньтесь. Я подожду с вами.":
                    $ cael_watch_choice = "wait"
                    "Каэль сдвигает хвост со второго стула. Через минуту на парте перед Найрой оказывается половина тёплой булочки." id cael_break_19
                    show cael smile
                    cael "За дневную смену." id cael_break_20
        "Как звали девочку, которая сделала вторую зарубку?" if "cael2" not in personal_stories_heard:
            $ personal_stories_heard.add("cael2")
            show cael map
            cael "Тея. А почему ты спрашиваешь?" id cael_break_21
            nyra "В учебнике написано «неизвестный проводник». Про неё вообще ни слова." id cael_break_22
            show cael neutral
            cael "Дай сюда. На какой странице?" id cael_break_23
            "Каэль достаёт из-за уха карандаш. На полях появляются два имени, дата и крошечная лодка." id cael_break_24
            nyra "А в библиотечных книгах разве можно рисовать?" id cael_break_25
            show cael smile
            cael "Нет. Если спросят, скажи, что виноват неизвестный паладин." id cael_break_26
        "Я побегу. Спасибо, Каэль.":
            pass
    hide cael
    hide nyra
    jump academy_location
