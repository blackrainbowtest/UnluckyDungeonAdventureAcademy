default shelter = {}

init python:
    def shelter_actions(location, activities):
        if not guild_registered:
            return
        if location=="academy_guild":
            if not shelter.get("met"):
                title = _("Два места у окна")
            elif shelter.get("tools")=="bag":
                title = _("Сумка для Нами")
            elif shelter.get("grave")=="return":
                title = _("Ответ Люнетте")
            elif not shelter.get("bell"):
                title = _("Звон под полом")
            elif ("embertail" in squad_members and not shelter.get("page")) or ("ironclad" in squad_members and not shelter.get("tools")):
                title = _("Навестить Нами")
            elif shelter.get("bell") and shelter.get("grave") and not shelter.get("puzzle"):
                title = _("Задача Тиля")
            elif not shelter.get("grave"):
                title = _("Просьба Люнетты")
            else:
                return
            activities.append(("shelter_visit",title,Jump("shelter_visit")))
        if location=="bus_stop" and shelter.get("grave")=="flower":
            activities.append(("shelter_grave",_("Лес · белый цветок"),Jump("shelter_grave") if forest_bus_running() else None))

    def shelter_finish(key):
        if not quest_completed(key):
            quest_event("episode",key)
            quest_complete_story(key)

label shelter_visit:
    $ exit_scene_sprites()
    window auto
    if not shelter.get("met"):
        show liriel greeting at partner_position
        liriel "Тебе письмо. Улица Академии, дом с трещиной, девушке с самым большим рюкзаком."
        nyra "Как ты поняла, что мне?"
        liriel "Вчера ты застряла в дверях. Дети смотрели из окна напротив."
        "В конверте два картонных билета и приглашение на испытания городского транспорта. Дресс-код — чистые носки."
    scene expression location_backdrop("images/locations/orphanage_yard.webp", _("Двор приюта"))
    with dissolve
    show nami neutral at child_left
    show lunetta neutral at child_right
    if not shelter.get("met"):
        $ shelter["met"] = True
        $ nyra_meet_character("nami")
        $ nyra_meet_character("lunetta")
        if bus_day<=11:
            nami "Я Нами. Это Люнетта. Можешь встать вон там и не шевелиться?"
        else:
            nami "Люнетта, наша пассажирка пришла! Найра, встань у калитки. Только не шевелись."
        "По доске с грохотом съезжает игрушечный автобус. Найра ловит его между ступнями."
        lunetta "Тормоза работают."
        nyra "Это я, что ли, тормоза?"
        nami "До четверга. В четверг мне дадут пружинку."
        "Нами вписывает Найру в расписание. Карандашом, чтобы можно было взять выходной."
        $ quest_begin_story("shelter_bell", track=False)
    if "ironclad" in squad_members and not shelter.get("tools"):
        show ironclad neutral at partner_position
        nami "А почему у вас на молотке следы от зубов?"
        ironclad "Потому что кое-кто в семь лет до верстака не доставал. Лезешь по лестнице, обе руки заняты…"
        "Нами торжествующе показывает Люнетте свою отвёртку. На ручке два ряда маленьких вмятин."
        ironclad "Так. Завтра принесу тебе пояс с петлёй. И мне, пожалуй, тоже пора такой сшить."
        "Айронклад снимает с пояса старую сумку с инструментами и укорачивает ремень на три дырки."
        ironclad "А эта теперь твоя. Только ключ из бокового кармана не потеряй, я его под маленькие гайки стачивала."
        $ shelter["tools"] = "mentor"
        hide ironclad
    if "embertail" in squad_members and not shelter.get("page"):
        show embertail neutral at partner_position
        "Нами дёргает Эмбертейл за край ремня. Пряжка остаётся у неё в ладони."
        embertail "А я с этой штукой через овраг прыгала."
        nami "Больше не прыгайте. Сейчас заклепаю."
        embertail "Слушай, мне нужна оруженосица. По утрам в субботу. Сначала научишь меня замечать такие штуки."
        nami "И если я скажу, что прыгать нельзя?"
        embertail "Пойду в обход."
        "Нами просит записать это на обороте билета. Эмбертейл подписывает обе копии."
        $ shelter["page"] = True
        hide embertail
    if shelter.get("tools")=="bag":
        "Нами осторожно раскрывает сумку. В каждой петле свой инструмент. Одна пустует."
        nami "Вот сюда моя отвёртка влезет. Она откуда знала?"
        nyra "Я ей про зубы рассказала."
        $ shelter["tools"] = "delivered"
        $ shelter_finish("shelter_tools")
    if shelter.get("grave")=="return":
        call shelter_coin from shelter_coin_return
    menu:
        "Рассадить пассажиров Тиля" if shelter.get("bell") and shelter.get("grave") and not shelter.get("puzzle"):
            call shelter_seats from shelter_seats_return
        "Разобраться, кто звонит под полом" if not shelter.get("bell"):
            call shelter_mystery from shelter_mystery_return
        "Спросить Люнетту про цветок" if not shelter.get("grave"):
            lunetta "Когда я была маленькая, за мной после уроков приходил стражник. У всех папы, мамы, а у меня целый рыцарь."
            lunetta "Я знала его по шагам. У него в левом сапоге что-то щёлкало. Я до сих пор иногда бегу к двери."
            "Она вкладывает Найре в ладонь белый цветок с обмотанным мокрой тряпочкой стеблем."
            lunetta "Его похоронили за лесной остановкой. Там камень без имени, на нём шлем с вмятиной. Отвезёшь? Я заплачу."
            nyra "На какой стороне щёлкало, говоришь?"
            lunetta "Слева. Положи слева, ладно?"
            $ shelter["grave"] = "flower"
            $ quest_begin_story("shelter_flower", track=False)
            "На остановке в часы движения автобуса доступен рейс «Лес · белый цветок»."
        "Вернуться в гильдию":
            pass
    jump academy_location

label shelter_grave:
    if shelter.get("grave")!="flower" or not forest_bus_running():
        jump academy_location
    $ exit_scene_sprites()
    window auto
    scene forest_bus_interior
    "Водитель пропускает Найру по билету Люнетты. У поворота он глушит мотор и показывает на тропинку."
    scene expression location_backdrop("images/locations/guard_grave.webp", _("У лесной остановки"))
    with fade
    "Под краем шлема прячется крохотный жестяной сверчок. Ветер качает травинку, и та едва слышно щёлкает по крылышку."
    menu:
        "Положить цветок слева, у сапога":
            "Найра приминает землю пальцем, чтобы стебель не укатился."
        "Закрепить цветок слева под ободом шлема":
            "Ветер трогает лепестки. Сверчок отвечает двумя быстрыми щелчками."
    nyra "Она уже выше меня по плечо. Если встанет на цыпочки, то по подбородок. Велела передать, что по подбородок."
    $ shelter["grave"] = "return"
    scene forest_bus_interior
    "На обратном пути Найра всю дорогу пробует повторить этот звук ногтем по пряжке."
    "Люнетта ждёт в приюте напротив гильдии."
    jump academy_location

label shelter_coin:
    "Найра дважды щёлкает по пряжке. Люнетта вздрагивает, потом берёт её руку и поправляет ритм."
    lunetta "Второй чуть попозже. Вот так. Теперь прямо он."
    "Из узелка на платке она достаёт одну монетку. Аурелия, заглянувшая во двор с корзиной белья, останавливается."
    $ shelter_loss = min(20,character_friendship("aurelia"))
    menu:
        "Взять монету (+1 зол., дружба с Аурелией −[shelter_loss])":
            $ shelter["grave"] = "paid"
            $ inventory_gain_gold(1)
            $ character_change_friendship("aurelia","shelter_coin",-20)
            lunetta "Я сама заработала. За ночники."
            aurelia "Знаю. Я один у тебя купила."
            "У калитки Аурелия просит Найру подождать."
            aurelia "Я в её возрасте тоже всем платила. Боялась, что просто так ко мне никто не придёт."
        "Оставить монету Люнетте":
            $ shelter["grave"] = "gift"
            nyra "А можно вместо денег ты меня научишь так щёлкать?"
            "К ужину у Найры получается через раз. Люнетта записывает её на второй урок."
    $ shelter_finish("shelter_flower")
    return

label shelter_tools:
    nyra "В приюте есть девчонка, Нами. Чинит всё, что попадает в руки. Отвёртку в зубах носит."
    "Айронклад машинально трогает передний зуб."
    ironclad "Знакомо. Подержи-ка."
    "Она вытряхивает из старой поясной сумки окалину, кладёт туда клещи, напильник и маленький ключ. Проверяет каждую застёжку."
    ironclad "Передай ей. Если спросит, почему ключ сточенный, пускай приходит. Покажу, в какую щель он пролезает."
    $ shelter["tools"] = "bag"
    $ quest_begin_story("shelter_tools", track=False)
    return

label shelter_epilogue:
    scene expression location_backdrop("images/locations/orphanage_yard.webp", _("Двор приюта"))
    with dissolve
    show nami neutral at child_left
    show lunetta neutral at child_right
    if bus_flags["ending"]=="flight":
        "На крыше игрушечного автобуса торчат два крыла из промокашки. Тиль просит расчистить взлётную полосу."
        nami "К морю теперь по воздуху. С горки уже получается."
        nyra "А приземляться?"
        "Обе девочки смотрят на Найрины ботинки."
    elif bus_flags["ending"]=="farewell":
        "У калитки очередь. Каждый, кто выходит со двора, должен дать кому-нибудь из детей помахать ему вслед."
        lunetta "А можно я тебе два раза? Я за своего тоже хочу."
        "Найра доходит до угла. Возвращается. И идёт ещё раз, совсем медленно."
    else:
        "Тиль замуровал игрушечный тоннель глиной. Нами весь обед прокладывала объезд между корнями старой липы."
        nami "На семь минут дольше. Зато теперь мимо нашей калитки."
        "На новой остановке две скамеечки из бельевых прищепок. На одной уже сидит оловянный кондуктор."
    if shelter.get("passage"):
        "На каждой паре детских сапог белеет номер рейса. Тиль пересчитал пассажиров и больше не даёт стирать цифры."
    if shelter.get("tools") in ("mentor","delivered"):
        "С пояса Нами свисает сумка Айронклад. Из самой узкой петли торчит знакомая погрызенная ручка."
        nami "А ключом я теперь достаю до самой дальней гайки. Даже колёса снимать не надо."
    if shelter.get("page"):
        show embertail neutral at partner_position
        "У ворот Эмбертейл терпеливо ждёт, пока Нами проверит все ремни. На плече у девочки крошечная нашивка с огненным хвостом."
        embertail "Первая суббота моей оруженосицы. Выходим на пять минут позже."
        nami "На двадцать. Мост разобрали."
        embertail "Я помню. В обход."
        hide embertail
    if shelter.get("grave")=="paid":
        "Найра нащупывает в кармане шов. Она так и не запомнила, на что ушла та монетка."
        nyra "Я завтра приду. Даже если чинить будет нечего."
        lunetta "Тогда я оставлю тебе место за завтраком."
    elif shelter.get("grave")=="gift":
        "У калитки Найра два раза щёлкает пряжкой. Из открытого окна ей отвечают в точности с такой же паузой."
    return

label shelter_seats:
    hide nami
    hide lunetta
    show til neutral at child_right
    $ nyra_meet_character("til")
    $ quest_begin_story("shelter_seats",track=False)
    til "Найра, будешь кондуктором? У меня трое пассажиров и три места. Если хоть один сядет не туда, меня съедят."
    "На скамейке три места подряд. Слева у окна, посередине и справа у прохода. На земле ждут медведь, заяц и тряпичный волк."
    menu shelter_seating:
        "Волк хочет сидеть левее зайца. Медведь отказывается садиться рядом с волком. Заяц боится окна. Как посадить их слева направо?"
        "Медведь, заяц, волк":
            til "Волк смотрит в затылок зайцу. Он же просил сесть левее!"
            jump shelter_seating
        "Волк, медведь, заяц":
            "Медведь с тяжёлым вздохом падает со скамейки. Тиль показывает на его заштопанное ухо."
            til "Вот поэтому рядом нельзя."
            jump shelter_seating
        "Волк, заяц, медведь":
            "Тиль пристёгивает пассажиров одним длинным шарфом."
            nyra "А заяц точно не против сидеть рядом с волком?"
            til "Да он его дедушка. Волк просто плохо видит. Ему у окна светлей читать."
        "Сначала разобраться, кому нельзя сидеть рядом":
            nyra "Чтобы медведь и волк не сидели рядом, их придётся рассадить по краям. Тогда кто у нас в середине?"
            jump shelter_seating
        "Придумать позже":
            hide til
            return
    "Тиль протягивает Найре дырокол. Первый билет кондуктор пробивает себе."
    $ shelter["puzzle"] = True
    $ shelter_finish("shelter_seats")
    hide til
    return
