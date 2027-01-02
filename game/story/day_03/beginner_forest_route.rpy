image beginner_forest_bg = day01_background("beginner_forest", _("Лес новичков"), fallback="academy_garden")
image beginner_stream_bg = day01_background("beginner_forest_stream", _("Ручей"), fallback="academy_garden")
image beginner_clearing_bg = day01_background("beginner_forest_clearing", _("Поляна серебролиста"), fallback="academy_garden")
image beginner_spider_hollow_bg = day01_background("beginner_spider_hollow", _("Паучья ложбина"), fallback="academy_garden")
image forest_bus_interior = day01_background("forest_bus_interior", _("Автобус"), fallback="bus_stop")
image forest_bus_exterior = day01_background("forest_bus_exterior", _("Остановка"), fallback="bus_stop")

default momo_forest_compass_seen = False
default guild_gate_tutorial = False

screen forest_replacement(guest="aurelia", forest=False):
    modal True
    zorder 175
    $ cancel = Return(False)
    use nyra_player_panel(_("Кто временно уступит место?"), _("Вернуться"), cancel, (1840, 1040)):
        frame:
            pos (100, 175)
            xysize (1640, 200)
            padding (30, 16)
            background modal_surface("#29163F", "#C69A60", "#FCE2A1")
            hbox:
                spacing 30
                add Transform(game_art(character_portrait(guest)), xysize=(164,164), fit="contain")
                vbox:
                    yalign .5
                    spacing 12
                    text renpy.translate_string(_("Сюжетный союзник · {}")).format(character_name(guest)) size 42 bold True color "#FFE0A2"
                    text (_("После вылазки в лес вернётся обычный состав.") if forest else _("После боя вернётся обычный состав.")) size 34 color "#F4DEFF" xmaximum 1330
        grid 2 2:
            pos (100, 405)
            spacing 24
            for index, member in enumerate(squad_members):
                button:
                    id ("guest_slot_" + str(index))
                    style "modal_action_button"
                    xysize (808, 182)
                    padding (44, 16)
                    action Return(index)
                    hbox:
                        spacing 22
                        yalign .5
                        add Transform(game_art(character_portrait(member)), xysize=(142,142), fit="contain")
                        vbox:
                            yalign .5
                            spacing 6
                            text squad_display_name(member) size 38 bold True color "#FFF1CD" xmaximum 550
                            text renpy.translate_string(squad_roles[member][0]) size 30 color "#DED4FF" xmaximum 550
        textbutton _("Вернуться") id "guest_cancel" style "modal_action_button" xsize 590 xalign .5 ypos 820 action cancel

label guild_gate_departure:
    if world_state["current_location"] != "main_gate" or not guild_registered:
        jump academy_location
    window auto
    if not guild_issue_exit_permit():
        "Найре нужно освободить место в отделении для ключей, чтобы получить пропуск."
        jump academy_location
    if not guild_gate_open():
        "Выход к остановке открыт с 06:00 до 22:00."
        jump academy_location
    show nyra neutral at nyra_courtyard_position
    if beginner_forest_can_leave():
        show aurelia greeting at partner_position
        aurelia "Пропуск под рукой? Лириэль вписала меня сопровождающей. Если спросят, мы обе умеем читать карту." id guild_gate_departure_f0feac45
        "Найра показывает пропуск гильдии. Дежурный сверяет подписи и открывает калитку."
    else:
        "Дежурный проверяет печать гильдии на пропуске и открывает калитку."
    $ place_sound("gate")
    "За воротами дорога ведёт к автобусной остановке. На табличке указана цена поездки до Леса новичков."
    $ world_state["current_location"] = "bus_stop"
    jump academy_location

label beginner_forest_bus:
    if world_state["current_location"] != "bus_stop" or not beginner_forest_can_travel():
        jump academy_location
    show nyra curious at nyra_courtyard_position
    window auto
    $ forest_aurelia_pays = beginner_forest_can_leave() and not aurelia_forest_fare_given
    if inventory["gold"] < beginner_forest_fare and not forest_aurelia_pays:
        "На билет в Лес новичков не хватает золота."
        jump academy_location
    menu:
        "Купить билет в Лес новичков за [beginner_forest_fare] золота":
            if forest_aurelia_pays and aurelia_give_forest_fare(beginner_forest_fare):
                show aurelia warm_smile at partner_position
                aurelia "Убери кошелёк. Я тебя позвала, я и плачу. Держи двадцать золотых. Билет не выбрасывай, по нему же вернёмся." id beginner_forest_bus_e59d4be6
            if beginner_forest_buy_ride():
                $ place_sound("bus")
                scene forest_bus_exterior
                show nyra curious at bus_left
                with dissolve
                if not momo_forest_compass_seen:
                    call forest_bus_with_momo(forest_aurelia_pays) from guild_after_forest_bus_with_momo
                else:
                    scene forest_bus_interior
                    show nyra neutral at nyra_courtyard_position
                "Автобус высаживает Найру на опушке. У столба видны указатели к тропам."
        "Остаться на остановке":
            pass
    jump academy_location

label forest_bus_with_momo(aurelia_travels):
    $ momo_forest_compass_seen = True
    if aurelia_travels:
        show nyra curious at bus_left
        show aurelia thinking at guild_companion_position
        with move

    show momo showing_compass at bus_right
    momo "Смотри, я купила тот самый компас из рекламы. Стрелка показывает туда, о чём думаешь."
    show expression Transform("story_compass", xysize=(480, 480), fit="contain") as forest_compass at truecenter
    "Стрелка повернулась в сторону общежития."
    nyra "Ты думаешь о доме?"
    momo "О печенье. Оно дома."
    hide forest_compass
    if inventory_has("momo_magic_compass") or inventory_add("momo_magic_compass"):
        momo "Возьми на вылазку. Тут мелким шрифтом написано, что лучше думать о предмете, который уже видела."
    scene forest_bus_interior
    show nyra curious at bus_left
    show momo worried at bus_right
    if aurelia_travels:
        show aurelia thinking at guild_companion_position
        momo "Аурелия, благословишь меня, чтобы опять не укачало?"
        "Аурелия пересаживает Момо вперёд и приоткрывает окно."
        momo "А благословение?"
        show aurelia warm_smile
        aurelia "Сейчас. Только сначала отложи книгу и посмотри вдаль."
    else:
        momo "Сегодня сяду вперёд. В прошлый раз дочитала до середины главы и пропустила половину поездки с закрытыми глазами."
    show momo smile
    momo "На опушке подожду у автобуса. Если найду что-нибудь съедобное, сделаю вид, что это часть исследования."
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
        call screen forest_replacement(forest=True)
        if _return is False:
            jump academy_location
        $ forest_guest_roster = squad_guest_roster("aurelia", _return)
    if not pay_expedition(field=True):
        jump academy_location
    scene beginner_forest_bg
    show aurelia greeting at partner_position
    show nyra curious at nyra_courtyard_position
    window auto
    aurelia "Карту возьмёшь ты. Мне нужна свободная рука." id beginner_forest_departure_7307c516
    nyra "Для заклинания?" id beginner_forest_departure_3358def7
    show aurelia warm_smile
    "Аурелия обматывает конец верёвки вокруг запястья и протягивает Найре второй." id beginner_forest_departure_d4109f9d
    if "alchemy" not in academy_completed_subjects:
        aurelia "Если перепутаешь растения, переверни лист. У серебролиста листья парные и светлые снизу."
    $ squad_begin_expedition(forest_guest_roster)
    call beginner_forest_route(forest_guest_roster, forest_take_shortcut) from guild_after_beginner_forest
    $ forest_guest_roster = None
    jump academy_location

label beginner_forest_route(roster, shortcut=False):
    $ world_state["current_location"] = "beginner_forest"
    $ quest_visit("beginner_forest")
    if shortcut:
        jump beginner_forest_clearing
    scene beginner_forest_bg
    show aurelia thinking at partner_position
    show nyra thinking at nyra_courtyard_position
    if "edge" not in beginner_forest_herb_sites:
        "У корней старого дерева Найра нашла два зелёных стебля. Один был круглолистом, у другого листья сидели парами."
        menu:
            "Перевернуть парные листья":
                nyra "Снизу серебрится. Вот тебе и урок алхимии."
            "Спросить Аурелию":
                show aurelia explaining
                aurelia "Вот этот. Смотри, листочки парами. Проведи пальцем с обратной стороны, там мелкий ворс."
        $ beginner_forest_herb_sites += ("edge",)

    scene beginner_stream_bg
    show aurelia worried at partner_position
    show nyra thinking at nyra_courtyard_position
    if not beginner_forest_stream_passed:
        nyra "Подожди. След тянется непрерывно. Если бы это была крыса, здесь были бы отпечатки лап."
        aurelia "Слизень. Он ползёт к воде. За тем корнем есть три зарубки, как на вчерашней карте. Можно пройти выше, пока он занят."
        nyra "А если он к вечеру выползет на тропу? Завтра сюда отправят ещё кого-нибудь с первым жетоном."
        show aurelia thinking
        aurelia "Может выползти. А если мы его спугнём, он может забиться под корни, и его уже никто не увидит. Я бы прошла выше и сказала Лириэль, где мы его оставили."
        show nyra curious
        nyra "И попросила бы её вписать это прямо на лист у ворот?"
        show aurelia explaining
        aurelia "Да. Если решишь расчистить берег сейчас, я встану с сухой стороны и прикрою. Только дождись, пока он отползёт от воды. Мы обе помним, как ставили ноги на уроке."
        menu:
            "Сразиться со слизнем вместе с Аурелией":
                nyra "Давай расчистим берег. Он уже уходит с мокрых камней. Я зайду сбоку, а ты оставь нам проход назад."
                aurelia "Хорошо. Если он юркнет под корни, за ним в воду не лезем. Скажешь «пора» — отходим вместе."
                call dungeon_combat("slime", background_kind="beginner_forest_stream", roster=roster, reward_kind="field") from guild_after_forest_slime
                if _return != "victory":
                    jump beginner_forest_return
                $ beginner_forest_stream_fought = True
                aurelia "Ты оставила мне проход у берега. На мокрых камнях я бы за тобой не успела."
                nyra "Скажем Лириэль, что берег чист. И всё равно оставим обход на карте. Завтра здесь может оказаться другой слизень."
            "Обойти слизня по сухому берегу":
                nyra "Пойдём по зарубкам. Только запомни, где он свернул. У стойки я иногда вспоминаю детали в совершенно обратном порядке."
                "Они прошли за корнями, пока слизень сползал к воде, и оставили на тропе маленькую метку из двух камней."
                show aurelia warm_smile
                aurelia "Запомнила. Поворот у корня, потом два камня. Если Лириэль нарисует их крупнее, чем сам ручей, я даже не стану спорить."
            "Вернуться на опушку":
                jump beginner_forest_return
        $ beginner_forest_stream_passed = True
        "Аурелия садится на камень и долго трёт ладонь о колено."
        nyra "Обожглась?"
        aurelia "Пишу детям, что у меня руки никогда не дрожат. А сама сейчас флягу открыть не могу."
        "Найра свинчивает крышку и садится рядом."
        nyra "Напиши, что у тебя теперь есть напарница. Очень сильная. Победила флягу."
        aurelia "Тиль попросит нарисовать поединок. Позировать будешь ты."

label beginner_forest_clearing:
    scene beginner_clearing_bg
    show aurelia thinking at partner_position
    show nyra curious at nyra_courtyard_position
    "На солнце серебристые листья почти белели. За поляной кусты были перехвачены длинными нитями."
    aurelia "Нити тянутся от самой земли. Если пойдёшь туда, заденешь ногой раньше, чем успеешь увидеть, кто их натянул."
    nyra "Серебролист здесь, на нашей стороне. Дальше сегодня незачем."
    show aurelia warm_smile
    aurelia "Свету спасибо и за то, что нужное растёт совсем близко. Давай срежем листья и оставим корни."
    $ forest_gather_target = max(1, 3 - inventory_transferable_count("silverleaf"))
    window hide
    call forest_gathering_run(forest_gather_target) from forest_after_first_gathering
    if not _return:
        window auto
        aurelia "Листья ещё остались. Давай попробуем снова."
        jump beginner_forest_return
    call nyra_react_to_find(nyra_find_reaction(forest_gathering_store_loot(_return))) from first_forest_find_reaction
    window auto
    if quest_status(guild_herb_order) == "ready":
        aurelia "Все три. Не прижимай их к крышке сумки. В приюте стараются высушить листья целыми."
        nyra "Принято. И ни разу не пришлось сушить носки."
        aurelia "Момо огорчится. Предложим ей самой проверить переправу."

label beginner_forest_return:
    if not player["hp"]:
        $ change_player_hp(1)
        scene beginner_forest_bg
        show aurelia worried at partner_position
        show nyra exhausted at nyra_courtyard_position
        aurelia "Не вставай сразу. Я помогу тебе добраться до автобусной стоянки на опушке. Травы подождут."
    $ squad_begin_expedition()
    $ world_state["current_location"] = "beginner_forest"
    $ calendar_advance_hour()
    return

label beginner_watchpost_visit:
    if world_state["current_location"] != "beginner_forest" or not guild_watchpost_can_leave():
        jump academy_location
    if not pay_expedition(field=True):
        jump academy_location
    scene beginner_forest_bg
    window auto
    "Одна из подпорок сторожки покрыта свежими зарубками. Найра касается балки, и из-под настила выдвигаются челюсти пещерного жука."
    $ squad_begin_expedition()
    call dungeon_combat("beetle", background_kind="beginner_watchpost", reward_kind="field") from guild_after_watchpost_battle
    if _return == "victory":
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
    show nyra thinking at nyra_courtyard_position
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
            if not pay_expedition(field=True):
                jump academy_location
            $ squad_begin_expedition()
            call dungeon_combat("venom_spider", background_kind="beginner_spider_hollow", reward_kind="field") from guild_after_spider_hollow_battle
            if _return == "victory":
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
    partner_position
    ease 0.45 xpos 1255


label beginner_forest_free_gather:
    if world_state["current_location"] != "beginner_forest" or not quest_completed(guild_herb_order):
        jump academy_location
    scene beginner_clearing_bg
    window hide
    call forest_gathering_run from forest_after_free_gathering
    if _return:
        call nyra_react_to_find(nyra_find_reaction(forest_gathering_store_loot(_return))) from free_forest_find_reaction
    jump academy_location


label beginner_forest_edge_visit:
    if guild_rank() not in ("F", "E") or not beginner_forest_route_clear():
        jump academy_location
    scene beginner_forest_bg
    window auto
    show nyra thinking at nyra_courtyard_position
    "На окраине леса тропа выходит к старой сторожке. Здесь можно потренироваться на слизнях."
    menu:
        "Осмотреть следы у тропы":
            if not pay_expedition(field=True):
                jump academy_location
            $ squad_begin_expedition()
            call dungeon_combat("slime", background_kind="beginner_forest_edge", reward_kind="field") from forest_after_edge_battle
            if _return == "victory":
                $ quest_event("dungeon", "beginner_forest_edge")
            elif not player["hp"]:
                $ change_player_hp(1)
            $ calendar_advance_hour()
        "Вернуться к указателям":
            pass
    jump academy_location

label forest_tree_rest:
    if world_state["current_location"] != "beginner_forest" or forest_bus_running():
        jump academy_location
    menu:
        "Последний автобус ушёл. Устроиться на толстой ветке до шести утра?"
        "Переночевать на дереве":
            if game_calendar["hour"] >= 22:
                $ calendar_sleep_next_day()
            else:
                $ calendar_set_hour(6)
            nyra "Кажется, я нашла единственную ветку в лесу, у которой локтей больше, чем у меня."
        "Остаться на опушке":
            pass
    jump academy_location

transform bus_left:
    xcenter 435
    yalign 1.0
    zoom .88

transform bus_right:
    xcenter 2110
    yalign 1.0
    zoom .88
