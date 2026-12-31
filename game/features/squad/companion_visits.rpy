default companion_news = set()
default companion_plans = {}
default companion_last_visit = -1
default companion_asked = {}

init python:
    def companion_busy(key):
        return companion_plans.get(key) == calendar_elapsed_days()

    def companion_day_off():
        global squad_members
        if not companion_plans or not squad_editable():
            return
        today = calendar_elapsed_days()
        for key, date in list(companion_plans.items()):
            if today == date and key in squad_members:
                # Keep their equipment. A temporary replacement may use the empty slot.
                squad_members = tuple(None if member == key else member for member in squad_members)
                renpy.notify(character_short_name(key) + _(" сегодня по делам. В отряд можно взять замену."))
            elif today > date:
                del companion_plans[key]
                renpy.notify(character_short_name(key) + _(" снова доступна в разделе «Отряд»."))

    def companion_encounter(room):
        global companion_last_visit
        if not day_01_completed or momo_morning_stage or not squad_editable():
            return
        for key in squad_recruits():
            if key not in companion_news and character_friendship(key) >= character_friend_threshold:
                companion_news.add(key)
                if key not in squad_members:
                    return ("invite", key)
        if room == "academy_hall":
            for quest in ("companions_apples","companions_echo"):
                if quest_status(quest) == "ready":
                    return ("finish",quest)
        today = calendar_elapsed_days()
        if (room not in ("academy_hall","academy_courtyard","academy_guild")
                or today == companion_last_visit or not 8 <= game_calendar["hour"] < 21
                or (web_stage and web_stage != "done")):
            return
        companion_last_visit = today
        if room == "academy_hall" and campus_pending:
            return campus_offer()
        if ("embertail" in squad_members and embertail_joined and web_stage == "done"
                and bus_day != 13 and today-companion_asked.get("duel",-10)>=5 and renpy.random.randrange(100)<20):
            companion_asked["duel"] = today
            companion_plans["embertail"] = today+1
            return ("duel",None)
        offers = [q for q,who in (("companions_apples","aurelia"),("companions_echo","momo"))
                  if nyra_character_has_met(who) and quest_can_accept(q,story=True)
                  and today-companion_asked.get(q,-5)>=2 and (who=="aurelia" or quest_completed(guild_herb_order))]
        if offers and renpy.random.randrange(100)<65:
            quest = renpy.random.choice(offers)
            companion_asked[quest] = today
            return ("offer",quest)
        if room == "academy_hall" and not campus_pending:
            return campus_offer()

label companion_visit(event):
    if event[0] in ("payoff","rumour"):
        call campus_visit(event[0],event[1]) from campus_after_visit
        return
    window auto
    if event[0] == "invite":
        $ companion_name = character_short_name(event[1])
        "[companion_name] теперь может вступить в отряд. Открой «Отряд», выбери свободное место и нажми на портрет друга."
        return
    if event[0] == "duel":
        show embertail neutral at partner_position with dissolve
        embertail "Завтра без меня. Один стражник сказал, что ещё никто не выбил у него меч из рук."
        nyra "А если выбьешь с первого раза?"
        embertail "Тогда до вечера буду учить его держать меч. Послезавтра я снова с тобой."
        hide embertail with dissolve
    elif event[1] == "companions_apples":
        show aurelia warm_smile at partner_position with dissolve
        if event[0] == "finish":
            $ quest_claim(event[1])
            if quest_completed(event[1]):
                aurelia "Только из печи? Чудесно. Ты будешь рыцарем. Я обещала детям, что рыцарь не струсит."
                "В приюте из-под зелёного одеяла торчат шесть лап. Седьмая осторожно тянется за яблоком."
                menu:
                    "Положить меч к лапам дракона":
                        nyra "Сдаюсь. Вы явно превосходите меня числом."
                        "Из-под одеяла шёпотом спорят, кто из них теперь король."
                    "Попроситься в драконы":
                        nyra "У вас хвост занят?"
                        "До конца спектакля Аурелия держит одеяло, а Найра виляет хвостом под бурные аплодисменты."
                aurelia "Слышала, как они смеялись? Малышка у окна за всю неделю впервые вышла играть."
        else:
            aurelia "Найра, выручай. В приюте сегодня спектакль. Дракон отказывается есть принцессу."
            nyra "Уважаю."
            aurelia "Требует печёное яблоко с корицей. Поможешь? Я захвачу тебя по дороге из главного корпуса."
            menu:
                "Я за яблоком. Принцессу не трогать!":
                    $ quest_begin_story(event[1], track=False)
                "Сегодня не успею":
                    aurelia "Тогда пока разучим с ним грозный рык."
        hide aurelia with dissolve
    else:
        show momo waving at partner_position with dissolve
        if event[0] == "finish":
            $ quest_claim(event[1])
            $ forge_known["gear_grip_gloves"] = True
            $ forge_known["gear_hunters_gloves"] = True
            $ renpy.notify(_("Момо поделилась чертежами перчаток с накладками и перчаток охотника."))
            momo "Ну? Когда замок щёлкнул, что ты услышала вторым?"
            menu:
                "Второй щелчок. Эхо!":
                    momo "Ха! Значит, я выиграла. Держи половину."
                "Как у меня стучат зубы":
                    momo "Ладно, это тоже щёлкает. Разделим выигрыш, пока судья не узнал."
            nyra "А с кем ты спорила?"
            momo "С собой. Пришлось отложить деньги в оба кармана."
        else:
            momo "Найра! Спорим, в Начальной пещере даже сундук открывается дважды?"
            nyra "И платят дважды?"
            momo "Вот и проверим. Когда откроешь сундук, прислушайся. Я жду в главном корпусе!"
            menu:
                "По рукам":
                    $ quest_begin_story(event[1], track=False)
                "В другой раз":
                    momo "Тогда пока поставлю на себя."
        hide momo with dissolve
    return
