image beginner_forest_bg = day01_background("beginner_forest", _("Лес новичков"), fallback="academy_garden")
image beginner_stream_bg = day01_background("beginner_forest_stream", _("Ручей"), fallback="academy_garden")
image beginner_clearing_bg = day01_background("beginner_forest_clearing", _("Поляна серебролиста"), fallback="academy_garden")
image beginner_spider_hollow_bg = day01_background("beginner_spider_hollow", _("Паучья ложбина"), fallback="academy_garden")
image forest_bus_interior = day01_background("forest_bus_interior", _("Автобус"))

default momo_forest_compass_seen = False
default guild_gate_tutorial = False

screen forest_replacement():
    modal True
    frame:
        align (0.5, 0.5)
        padding (32, 28)
        background Solid("#241732")
        vbox:
            spacing 12
            text _("Кто подождёт на опушке?") size 36
            for index, member in enumerate(squad_members):
                textbutton squad_display_name(member) action Return(index)
            textbutton _("Вернуться") action Return(None)

label guild_gate_departure:
    if world_state["current_location"] != "main_gate" or not guild_registered:
        jump academy_location
    window auto
    if not guild_issue_exit_permit():
        "Найре нужно освободить место в отделении для ключей, чтобы получить пропуск."
        jump academy_location
    if not beginner_forest_can_travel():
        "Дежурный проверяет пропуск. На первую вылазку с Аурелией выйдете после уроков, с 15:00 до 18:00."
        jump academy_location
    show day01_nyra_sprite neutral at nyra_courtyard_position
    if beginner_forest_can_leave():
        show aurelia_dormitory_sprite greeting at day01_partner_position
        day_02_aurelia "Достань пропуск, Найра. Лириэль вписала меня сопровождающей. Дежурный сверит имена."
        "Найра показывает пропуск гильдии. Дежурный сверяет подписи и открывает калитку."
    else:
        "Дежурный сверяет имя на пропуске с записью о поручении и открывает калитку."
    "За воротами дорога ведёт к автобусной остановке. На табличке указана цена поездки до Леса новичков."
    $ world_state["current_location"] = "bus_stop"
    jump academy_location

label beginner_forest_bus:
    if world_state["current_location"] != "bus_stop" or not beginner_forest_can_travel():
        jump academy_location
    show day01_nyra_sprite curious at nyra_courtyard_position
    window auto
    $ forest_aurelia_pays = beginner_forest_can_leave() and not aurelia_forest_fare_given
    if inventory["gold"] < beginner_forest_fare and not forest_aurelia_pays:
        "На билет в Лес новичков не хватает золота."
        jump academy_location
    menu:
        "Купить билет в Лес новичков за [beginner_forest_fare] золота":
            if forest_aurelia_pays and aurelia_give_forest_fare(beginner_forest_fare):
                show aurelia_dormitory_sprite warm_smile at day01_partner_position
                day_02_aurelia "Я позвала тебя за травами, так что первый билет с меня. Вот двадцать золотых. Билет действует и обратно, придержи его."
            if beginner_forest_buy_ride():
                if not momo_forest_compass_seen:
                    call forest_bus_with_momo(forest_aurelia_pays) from guild_after_forest_bus_with_momo
                else:
                    scene forest_bus_interior
                    show day01_nyra_sprite neutral at nyra_courtyard_position
                "Автобус высаживает Найру на опушке. У столба видны указатели к тропам."
        "Остаться на остановке":
            pass
    jump academy_location

label forest_bus_with_momo(aurelia_travels):
    $ momo_forest_compass_seen = True
    if aurelia_travels:
        show aurelia_dormitory_sprite thinking at guild_companion_slide

    if renpy.loadable("images/characters/momo/sprites/momo_showing_compass.png"):
        show day01_momo_sprite showing_compass at day01_partner_enter
    else:
        show day01_momo_sprite presenting at day01_partner_enter, sprite_happy
    day01_momo "Смотри, я купила тот самый компас из рекламы. Стрелка показывает туда, о чём думаешь."
    if renpy.loadable("images/ui/story/momo_compass_closeup.png"):
        show expression Transform("images/ui/story/momo_compass_closeup.png", xysize=(480, 480), fit="contain") as forest_compass at truecenter
    "Стрелка повернулась в сторону общежития."
    nyra "Ты думаешь о доме?"
    day01_momo "О печенье. Оно дома."
    hide forest_compass
    if inventory_has("momo_magic_compass") or inventory_add("momo_magic_compass"):
        day01_momo "Возьми на вылазку. Тут мелким шрифтом написано, что лучше думать о предмете, который уже видела."
    scene forest_bus_interior
    show day01_nyra_sprite curious at nyra_courtyard_position
    show day01_momo_sprite worried at day01_partner_position
    if aurelia_travels:
        show aurelia_dormitory_sprite thinking at guild_companion_position
        day01_momo "Аурелия, благословишь меня, чтобы опять не укачало?"
        "Аурелия пересаживает Момо вперёд и приоткрывает окно."
        day01_momo "А благословение?"
        show aurelia_dormitory_sprite warm_smile
        day_02_aurelia "Сейчас. Только сначала отложи книгу и посмотри вдаль."
    else:
        day01_momo "Сегодня сяду вперёд. В прошлый раз дочитала до середины главы и пропустила половину поездки с закрытыми глазами."
    show day01_momo_sprite smile
    day01_momo "На опушке подожду у автобуса. Если найду что-нибудь съедобное, сделаю вид, что это часть исследования."
    return

label beginner_forest_clearing_entry:
    if not beginner_forest_stream_passed or "edge" not in beginner_forest_herb_sites:
        jump academy_location
    $ forest_take_shortcut = True
    jump beginner_forest_departure

label beginner_forest_entry:
    $ forest_take_shortcut = False

label beginner_forest_departure:
    if world_state["current_location"] != "beginner_forest" or not beginner_forest_can_leave():
        jump academy_location
    $ forest_guest_roster = squad_guest_roster("aurelia")
    if forest_guest_roster is None:
        call screen forest_replacement
        if _return is None:
            jump academy_location
        $ forest_guest_roster = squad_guest_roster("aurelia", _return)
    scene beginner_forest_bg
    show aurelia_dormitory_sprite greeting at day01_partner_position
    show day01_nyra_sprite curious at nyra_courtyard_position
    window auto
    day_02_aurelia "Вот карта и пустая сумка. Момо принесла верёвку, но взяла с меня слово, что мы не будем использовать её для сушки носков до возвращения."
    nyra "Почему?"
    show aurelia_dormitory_sprite warm_smile
    day_02_aurelia "Она хочет сама увидеть, кто из нас первая полезет в воду. Пусть ждёт объяснений после уроков."
    if "alchemy" not in academy_completed_subjects:
        day_02_aurelia "Если перепутаешь растения, переверни лист. У серебролиста листья парные и светлые снизу."
    $ squad_begin_expedition()
    call beginner_forest_route(forest_guest_roster, forest_take_shortcut) from guild_after_beginner_forest
    $ forest_guest_roster = None
    jump academy_location

label beginner_forest_route(roster, shortcut=False):
    $ world_state["current_location"] = "beginner_forest"
    $ quest_visit("beginner_forest")
    if shortcut:
        jump beginner_forest_clearing
    scene beginner_forest_bg
    show aurelia_dormitory_sprite thinking at day01_partner_position
    show day01_nyra_sprite thinking at nyra_courtyard_position
    if "edge" not in beginner_forest_herb_sites:
        "У корней старого дерева Найра нашла два зелёных стебля. Один был круглолистом, у другого листья сидели парами."
        menu:
            "Перевернуть парные листья":
                nyra "Снизу серебрится. Вот тебе и урок алхимии."
            "Спросить Аурелию":
                show aurelia_dormitory_sprite explaining
                day_02_aurelia "Вот этот. Смотри, листочки парами. Проведи пальцем с обратной стороны, там мелкий ворс."
        $ beginner_forest_herb_sites += ("edge",)

    scene beginner_stream_bg
    show aurelia_dormitory_sprite worried at day01_partner_position
    show day01_nyra_sprite thinking at nyra_courtyard_position
    if not beginner_forest_stream_passed:
        nyra "Подожди. След тянется непрерывно. Если бы это была крыса, здесь были бы отпечатки лап."
        day_02_aurelia "Слизень. Он ползёт к воде. За тем корнем есть три зарубки, как на вчерашней карте. Можно пройти выше, пока он занят."
        nyra "А если он к вечеру выползет на тропу? Завтра сюда отправят ещё кого-нибудь с первым жетоном."
        show aurelia_dormitory_sprite thinking
        day_02_aurelia "Может выползти. А если мы его спугнём, он может забиться под корни, и его уже никто не увидит. Я бы прошла выше и сказала Лириэль, где мы его оставили."
        show day01_nyra_sprite curious
        nyra "И попросила бы её вписать это прямо на лист у ворот?"
        show aurelia_dormitory_sprite explaining
        day_02_aurelia "Да. Если решишь расчистить берег сейчас, я встану с сухой стороны и прикрою. Только дождись, пока он отползёт от воды. Мы обе помним, как ставили ноги на уроке."
        menu:
            "Сразиться со слизнем вместе с Аурелией":
                nyra "Давай расчистим берег. Он уже уходит с мокрых камней. Я зайду сбоку, а ты оставь нам проход назад."
                day_02_aurelia "Хорошо. Если он юркнет под корни, за ним в воду не лезем. Скажешь «пора» — отходим вместе."
                call dungeon_combat("slime", background_kind="beginner_forest_stream", roster=roster) from guild_after_forest_slime
                if _return != "victory":
                    jump beginner_forest_return
                $ beginner_forest_stream_fought = True
                $ dungeon_reward_victory("slime", 5, 0, {})
                day_02_aurelia "Ты оставила мне проход у берега. На мокрых камнях я бы за тобой не успела."
                nyra "Скажем Лириэль, что берег чист. И всё равно оставим обход на карте. Завтра здесь может оказаться другой слизень."
            "Обойти слизня по сухому берегу":
                nyra "Пойдём по зарубкам. Только запомни, где он свернул. У стойки я иногда вспоминаю детали в совершенно обратном порядке."
                "Они прошли за корнями, пока слизень сползал к воде, и оставили на тропе маленькую метку из двух камней."
                show aurelia_dormitory_sprite warm_smile
                day_02_aurelia "Запомнила. Поворот у корня, потом два камня. Если Лириэль нарисует их крупнее, чем сам ручей, я даже не стану спорить."
            "Вернуться на опушку":
                jump beginner_forest_return
        $ beginner_forest_stream_passed = True

label beginner_forest_clearing:
    scene beginner_clearing_bg
    show aurelia_dormitory_sprite thinking at day01_partner_position
    show day01_nyra_sprite curious at nyra_courtyard_position
    "На солнце серебристые листья почти белели. За поляной кусты были перехвачены длинными нитями."
    day_02_aurelia "Нити тянутся от самой земли. Если пойдёшь туда, заденешь ногой раньше, чем успеешь увидеть, кто их натянул."
    nyra "Серебролист здесь, на нашей стороне. Дальше сегодня незачем."
    show aurelia_dormitory_sprite warm_smile
    day_02_aurelia "Свету спасибо и за то, что нужное растёт совсем близко. Давай срежем листья и оставим корни."
    $ forest_gather_target = max(1, 3 - inventory_transferable_count("silverleaf"))
    window hide
    call forest_gathering_run(forest_gather_target) from forest_after_first_gathering
    if not _return:
        window auto
        day_02_aurelia "Листья ещё остались. Давай попробуем снова."
        jump beginner_forest_return
    $ forest_gathering_store_loot(_return)
    window auto
    if quest_status(guild_herb_order) == "ready":
        day_02_aurelia "Все три. Не прижимай их к крышке сумки. В приюте стараются высушить листья целыми."
        nyra "Принято. И ни разу не пришлось сушить носки."
        day_02_aurelia "Момо огорчится. Предложим ей самой проверить переправу."

label beginner_forest_return:
    if not player["hp"]:
        $ change_player_hp(1)
        scene beginner_forest_bg
        show aurelia_dormitory_sprite worried at day01_partner_position
        show day01_nyra_sprite exhausted at nyra_courtyard_position
        day_02_aurelia "Не вставай сразу. Я помогу тебе добраться до автобусной стоянки на опушке. Травы подождут."
    $ squad_begin_expedition()
    $ world_state["current_location"] = "beginner_forest"
    $ calendar_advance_hour()
    return

label beginner_watchpost_visit:
    if world_state["current_location"] != "beginner_forest" or not guild_watchpost_can_leave():
        jump academy_location
    scene beginner_forest_bg
    window auto
    "Одна из подпорок сторожки покрыта свежими зарубками. Найра касается балки, и из-под настила выдвигаются челюсти пещерного жука."
    $ squad_begin_expedition()
    call dungeon_combat("beetle", background_kind="beginner_watchpost") from guild_after_watchpost_battle
    if _return == "victory":
        $ dungeon_reward_victory("beetle", 5, 0, {})
        $ quest_event("dungeon", "beginner_watchpost")
        "Найра отмечает повреждённую балку на карте. Лириэль сможет прислать работников с новой подпоркой."
    elif not player["hp"]:
        $ change_player_hp(1)
        "Дозор помогает Найре вернуться на опушку."
    $ squad_begin_expedition()
    $ calendar_advance_hour()
    jump academy_location

label beginner_spider_hollow_visit:
    if world_state["current_location"] != "beginner_forest" or not guild_forest_contract_can_leave(guild_spider_order):
        jump academy_location
    scene beginner_spider_hollow_bg
    show day01_nyra_sprite thinking at nyra_courtyard_position
    window auto
    "У последней развилки остался пустой столб. На земле видна борозда: кто-то тащил табличку к ложбине."
    if inventory_has("momo_magic_compass"):
        nyra "На старой табличке была белая стрелка. Попробую думать только о ней."
        "Стрелка компаса дрогнула и указала на проход за корнями."
        nyra "Работает. Главное, сейчас не думать о печенье."
    else:
        "Найра идёт по борозде, пока не замечает за корнями белую краску."
    "Три указателя стоят у входа в гнездо, как стенка от ветра. Между ними натянуты нити. В глубине шевелится ядовитый паук."
    menu:
        "Забрать таблички и сразиться с пауком":
            $ squad_begin_expedition()
            call dungeon_combat("venom_spider", background_kind="beginner_spider_hollow") from guild_after_spider_hollow_battle
            if _return == "victory":
                $ dungeon_reward_victory("venom_spider", 10, 0, {})
                $ beginner_spider_signs_outcome = "recovered"
                "Найра отвязывает таблички и возвращает их к развилке, пока на тропе ещё светло."
            elif not player["hp"]:
                $ change_player_hp(1)
                "Найра приходит в себя у опушки. Дозорный оставил рядом флягу с водой."
            $ squad_begin_expedition()
        "Оставить гнездо в покое и отметить обход":
            $ beginner_spider_signs_outcome = "rerouted"
            "Найра ставит временные метки на сухой тропе. Новые указатели поставит плотник гильдии."
            nyra "Указатели на месте. Просто теперь это его дом. Так и запишу."
        "Вернуться на опушку":
            jump academy_location
    if beginner_spider_signs_outcome:
        $ quest_event("dungeon", "beginner_spider_hollow")
    $ calendar_advance_hour()
    jump academy_location


transform guild_companion_slide:
    day01_partner_position
    ease 0.45 xpos 1255


label beginner_forest_free_gather:
    if world_state["current_location"] != "beginner_forest" or not quest_completed(guild_herb_order):
        jump academy_location
    scene beginner_clearing_bg
    window hide
    call forest_gathering_run from forest_after_free_gathering
    if _return:
        $ forest_gathering_store_loot(_return)
    jump academy_location


label beginner_forest_edge_visit:
    if guild_rank() not in ("F", "E") or not beginner_forest_can_return():
        jump academy_location
    scene beginner_forest_bg
    window auto
    show day01_nyra_sprite thinking at nyra_courtyard_position
    "На окраине леса тропа выходит к старой сторожке. Здесь можно потренироваться на слизнях."
    menu:
        "Осмотреть следы у тропы":
            $ squad_begin_expedition()
            call dungeon_combat("slime", background_kind="beginner_forest_edge") from forest_after_edge_battle
            if _return == "victory":
                $ dungeon_reward_victory("slime", 5, 0, {})
                $ quest_event("dungeon", "beginner_forest_edge")
            elif not player["hp"]:
                $ change_player_hp(1)
            $ calendar_advance_hour()
        "Вернуться к указателям":
            pass
    jump academy_location
