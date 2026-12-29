define riot = Character(_("Риот"), color="#ff86bd")
define sylviel = Character(_("Сильвиэль"), color="#c8abff")
image bus_riot stern = Transform("images/characters/riot/sprites/riot_stern.webp", xysize=(960,1020), fit="contain", yalign=1.)
image bus_riot happy = Transform("images/characters/riot/sprites/riot_happy.webp", xysize=(960,1020), fit="contain", yalign=1.)
image bus_riot neutral = Transform("images/characters/riot/sprites/riot_neutral.webp", xysize=(960,1020), fit="contain", yalign=1.)
image bus_riot playful = Transform("images/characters/riot/sprites/riot_playful.webp", xysize=(960,1020), fit="contain", yalign=1.)
image bus_riot worried = Transform("images/characters/riot/sprites/riot_worried.webp", xysize=(960,1020), fit="contain", yalign=1.)
image bus_riot warning = Transform("images/characters/riot/sprites/riot_warning.webp", xysize=(960,1020), fit="contain", yalign=1.)

image bus_syl neutral = Transform("images/characters/sylvelle/sprites/sylvelle_neutral.webp", xysize=(960,1020), fit="contain", yalign=1.)
image bus_syl smirk = Transform("images/characters/sylvelle/sprites/sylvelle_smirk.webp", xysize=(960,1020), fit="contain", yalign=1.)
image bus_syl playful = Transform("images/characters/sylvelle/sprites/sylvelle_playful.webp", xysize=(960,1020), fit="contain", yalign=1.)
image bus_syl surprised = Transform("images/characters/sylvelle/sprites/sylvelle_surprised.webp", xysize=(960,1020), fit="contain", yalign=1.)
image bus_syl explaining = Transform("images/characters/sylvelle/sprites/sylvelle_explaining.webp", xysize=(960,1020), fit="contain", yalign=1.)
image bus_syl worried = Transform("images/characters/sylvelle/sprites/sylvelle_worried.webp", xysize=(960,1020), fit="contain", yalign=1.)

default bus_entry_paid = False

label last_bus:
    $ bus_entry_paid = False
    if not bus_ready() or world_state["current_location"]!=bus_episodes[bus_day][0] or (bus_day==14 and not forest_bus_running()):
        jump academy_location
    if not quest_current(bus_id()):
        $ quest_begin_story(bus_id())
    $ exit_scene_sprites()
    window auto
    call expression "last_bus_"+str(bus_day)
    if _return=="retry":
        jump academy_location
    $ quest_event("episode",bus_episodes[bus_day][0])
    $ quest_claim(bus_id())
    if not quest_completed(bus_id()):
        jump academy_location
    $ bus_day += 1
    $ bus_queue()
    if bus_day==7:
        nyra "Уже утро. Первый рейс — и к Айронклад в гильдию."
    elif bus_day<=14:
        $ bus_hint = quest_definitions[bus_id()]["description"]
        "[bus_hint!t]"
    jump academy_location

label bus_train:
    if bus_training and bus_training[0]==calendar_elapsed_days():
        show bus_riot stern at partner_position
        riot "На сегодня хватит. Ты мне второй секундомер не купишь."
        hide bus_riot
        jump academy_location
    menu:
        "Одна энергия. До конца дня выбранная характеристика Найры в бою вырастет на 2."
        "Удары по лапам · атака":
            $ bus_stat = "atk"
        "Спарринг · защита":
            $ bus_stat = "def"
        "Спринт · скорость":
            $ bus_stat = "spd"
        "В другой раз":
            jump academy_location
    if energy_spend(1):
        $ bus_training = (calendar_elapsed_days(),bus_stat)
        show bus_riot happy at partner_position
        riot "Личный рекорд! Честно. В этот раз часы шли."
        hide bus_riot
    else:
        nyra "Сначала бы отдышаться."
    jump academy_location

label bus_fight(pack, arena="cave", artwork=None):
    if not bus_entry_paid:
        if not pay_expedition(2, field=True):
            return "retry"
        $ bus_entry_paid = True
    $ squad_begin_expedition()
    call dungeon_combat(pack[0],difficulty=2,support=pack[1:],background_kind=arena,roster=bus_party(), reward_kind="story", arena_art=artwork)
    if _return!="victory":
        if player["hp"]<=0:
            $ change_player_hp(1-player["hp"])
        nyra "Отходим вместе! Теперь я знаю, откуда ждать удара."
        return "retry"
    return

label last_bus_5:
    show director neutral at partner_position
    academy_director "За спасение тропы тебе полагается премия. А теперь познакомься с нашей новой рекордсменкой."
    hide director
    show bus_riot neutral at partner_position
    nyra "Риот?! Ты здесь откуда?"
    show bus_riot playful at partner_position
    riot "Вообще-то, старшая сестра, я тоже рада тебя видеть."
    "Риот так крепко обнимает Найру, что медаль оставляет на щеке отпечаток единицы."
    show bus_riot happy at partner_position
    riot "Заходи в спортзал. Побила рекорд по бегу и сломала секундомер. Или наоборот. Душ тоже открыт!"
    hide bus_riot
    academy_director "Как закончите семейный совет, загляни в гильдию. В старой шахте пропала смена. Допуск на нормальную сложность я подписала."
    scene expression location_backdrop("images/locations/academy_guild.webp",_("Гильдия"))
    show liriel greeting at partner_position
    liriel "Знаешь, как выглядит дно автобусного сиденья?"
    nyra "Боюсь спросить, откуда знаете вы."
    liriel "Я тоже не знаю. А она знает."
    hide liriel
    show bus_syl smirk at partner_position
    sylviel "Сильвиэль. Некромантка. Если вы закончили допрос мебели, взгляните в глаз королевы."
    scene forest_bus_interior
    "Доски ящика. Руки в чёрных рукавах. В щели трижды мелькает столб с одной глубокой зарубкой."
    menu:
        "Что запомнила королева?"
        "Автобус ходит кругами":
            $ bus_flags["loop"] = True
            show bus_syl playful at partner_position
            sylviel "Точно. На третьем круге водитель оставляет дверь открытой. Запомни это."
        "Кто-то вёз её в ящике":
            show bus_syl explaining at partner_position
            sylviel "С накладной гильдии. Кто-то заплатил за доставку, а потом за зачистку."
    hide bus_syl
    liriel "Завтра проследи за огнями на опушке. Вот деньги на билет."
    $ inventory_gain_gold(beginner_forest_fare)
    $ world_state["current_location"] = "academy_guild"
    return

label last_bus_6:
    if 6<=game_calendar["hour"]<20:
        menu:
            "Занять место на дереве до 20:00":
                $ calendar_set_hour(20)
            "Вернуться позже":
                return "retry"
    scene expression location_backdrop("images/locations/beginner_forest_night.webp", _("Лес новичков ночью"))
    with dissolve
    pause .7
    if "watch" not in bus_flags:
        $ bus_flags["watch"] = gear_roll(60)
    if not bus_flags["watch"]:
        $ bus_flags["watch"] = True
        nyra "Ой. Я уснула? Под веткой свежие следы. Вот теперь точно не сомкну глаз."
    scene expression location_backdrop("images/locations/ritual_tree.webp", _("Засада на дереве с видом на поляну"))
    "Из клетки вырываются светящиеся мотыльки. Один из людей в чёрном шепчет твоё имя."
    scene expression location_backdrop("images/locations/forest_ritual.webp",_("Поляна обряда"))
    menu:
        "Выбить фонари и напасть":
            call bus_fight(bus_packs["cave_moth"],"forest", artwork="images/locations/forest_ritual.webp")
            if _return=="retry":
                return "retry"
            $ bus_flags["robe"] = True
            "На ветке осталась роба. В подкладку зашит ученический жетон."
        "Подойти без оружия":
            "Голос под капюшоном" "Мы — Последняя смена. Если бы ты могла вернуть хоть одного человека, кого бы назвала?"
            menu:
                "Принести клятву и войти в круг":
                    $ bus_flags["cult"] = True
                    "На запястье проступает медная нить. Голос просит никому не говорить о списке пассажиров."
                "Сказать, что меня уже ждут":
                    "Незнакомец ручается за тебя и едва слышно произносит пароль."
                    $ bus_flags["password"] = True
        "Подслушать с дерева":
            "На каждом повороте скрипят тормоза. Найра перебирается по веткам под их прикрытием."
            $ bus_flags["password"] = True
            "Голос под капюшоном" "Пароль — пустое место. Премию платим только за полное истребление."
    nyra "У этой ветки два локтя. Оба упираются мне в спину."
    if game_calendar["hour"]>=20:
        $ calendar_sleep_next_day()
    else:
        $ calendar_set_hour(6)
    $ bus_flags["dawn"] = True
    return

label last_bus_7:
    show liriel greeting at partner_position
    $ bus_flags.pop("report",None)
    menu:
        "Передать Лириэль полный отчёт":
            $ bus_flags["report"] = True
            liriel "Задержу оплату подозрительных заказов. Всё, что успею."
        "Умолчать о знакомом голосе":
            liriel "Ладно. Доверюсь твоему чутью."
    hide liriel
    if not bus_flags.get("advance"):
        $ inventory_gain_gold(academy_pickaxe_price)
        $ bus_flags["advance"] = True
    scene expression location_backdrop("images/locations/guild_mine_entrance.webp", _("Вход в шахту гильдии"))
    ironclad "Выдала аванс на кирку. Слышишь? Три удара. За завалом ещё живы."
    menu:
        "Купить кирку в магазине и вернуться" if not inventory_has("pickaxe"):
            return "retry"
        "Подпереть свод рудой · один удар киркой" if inventory_has("pickaxe"):
            scene expression location_backdrop("images/locations/guild_mine_tunnel.webp", _("Шахтный тоннель"))
            call bus_fight(bus_packs["beetle"], artwork="images/locations/guild_mine_tunnel.webp")
            if _return=="retry":
                return "retry"
            $ inventory_use_tool("pickaxe")
            $ bus_flags["supports"] = True
        "Ответить тремя ударами и направить жуков к завалу":
            scene expression location_backdrop("images/locations/guild_mine_tunnel.webp", _("Шахтный тоннель"))
            "Жуки прогрызают проход. За последним шахтёром из темноты выбирается матка."
            call bus_fight(bus_packs["crystal_crab"], artwork="images/locations/guild_mine_tunnel.webp")
            if _return=="retry":
                return "retry"
            if inventory_has("pickaxe"):
                $ inventory_use_tool("pickaxe")
                $ bus_loot.extend(["copper_ore"]*3)
                $ bus_collect()
                ironclad "Три куска меди. На зажим хватит."
    scene expression location_backdrop("images/locations/guild_ore_hall.webp", _("Рудный зал"))
    "Шахтёры выходят по одному. Медная труба под ногами всё ещё звенит, хотя молоты давно смолкли."
    return

label last_bus_8:
    liriel "Два заказа с одинаковой подписью. Одну группу поведёшь ты. Другую — выпускники."
    menu:
        "Оранжерея · переплести корни в изгородь":
            scene expression location_backdrop("images/locations/greenhouse.webp",_("Оранжерея"))
            nyra "Подрежем только те побеги, что тянутся к стеклу!"
            call bus_fight(bus_packs["rootling"],"forest", artwork="images/locations/greenhouse.webp")
            if _return=="retry":
                return "retry"
            $ bus_flags["garden"] = True
            "Изгородь гасит удар. Вдалеке со звоном разлетается купол обсерватории."
        "Обсерватория · увести стеклянных скатов зеркалом":
            scene expression location_backdrop("images/locations/observatory.webp",_("Обсерватория"))
            nyra "Аурелия, поворачивай зеркало! Я разберусь с теми, кто летит на свет."
            call bus_fight(bus_packs["mana_wisp"],"forest", artwork="images/locations/observatory.webp")
            if _return=="retry":
                return "retry"
            "Скаты послушно уходят за отражением луны. Внизу лопаются стёкла оранжереи."
    liriel "Выпускники уничтожили всех до единого. За это им положена премия. Только вот заказчик умер четырнадцать лет назад."
    return

label last_bus_9:
    scene expression location_backdrop("images/locations/forest_bus_roof.webp", _("Крыша движущегося автобуса"))
    "Чёрные плащи мелькают на крыше автобуса. Один из разведчиков бросает Найре моток верёвки."
    "Разведчик" "Найтшейд! Держи!"
    show bus_riot worried at partner_position
    riot "Найра, ты же сказала, что завязала."
    nyra "Смотри, какой узел."
    show bus_riot stern at partner_position
    riot "Я про «Чёрный хвост»."
    hide bus_riot
    "Найра узнаёт голос с поляны. Разведчик передаёт ей список тех, кого культ обещает вернуть. Посередине страницы — имя мамы."
    menu:
        "Показать список Риот и доверить ей погоню":
            show bus_riot worried at partner_position
            riot "Я поведу. А ты держи меня за руку, ладно?"
            hide bus_riot
            call bus_fight(bus_packs["cave_bat"],"forest", artwork="images/locations/forest_bus_roof.webp")
            if _return=="retry":
                return "retry"
            $ bus_flags["trust"] = True
        "Спрятать список и срезать путь":
            call bus_fight(bus_packs["blade_stalker"],"forest", artwork="images/locations/forest_bus_roof.webp")
            if _return=="retry":
                return "retry"
            nyra "Если это ловушка, пусть захлопнется на мне."
    return

label last_bus_10:
    if not bus_flags.get("trust"):
        show bus_riot worried at partner_position
        riot "Разведчик рассказал мне про маму. Ты хоть раз спросила, страшно ли мне оставаться одной?"
        hide bus_riot
    morvel "Три глотка. Три чужие памяти. Если увидишь себя в окне — не открывай."
    scene forest_bus_interior
    $ bus_views = []
    while len(bus_views)<3:
        menu:
            "За тринадцать минут до обвала"
            "Водитель" if "wheel" not in bus_views:
                $ bus_views.append("wheel")
                "Тормоз проваливается до пола. Кондуктор выбивает дверь ногой и выпрыгивает первым."
            "Ученица" if "girl" not in bus_views:
                $ bus_views.append("girl")
                "Девочка суёт билет между страницами «Чуткой нити». За окном золотой глаз размером с дом."
            "Пассажир в робе" if "bell" not in bus_views:
                $ bus_views.append("bell")
                scene expression location_backdrop("images/locations/nine_bells.webp", _("Зал девяти колоколов"))
                "Девять медных колоколов принимают на себя горячее дыхание. Свод шахты останавливается в ладони от крыши."
                scene forest_bus_interior
    show bus_syl surprised at partner_position
    menu:
        "Кто удержал свод?"
        "Вишап подставил спину":
            $ bus_flags["heart"] = True
            show bus_syl explaining at partner_position
            sylviel "Да. Видишь просвет под левой лапой? Оттуда можно достать до сердца."
        "Колокола приняли удар":
            show bus_syl neutral at partner_position
            sylviel "Они лишь отводят силу дыхания. Свод держит дракон. Уже четырнадцать лет."
    show bus_syl worried at partner_position
    sylviel "Найра… можно я возьму тебя за руку? Под полом до сих пор кто-то стучит."
    hide bus_syl
    return

label last_bus_11:
    liriel "Нашла договоры. Культ расселяет тварей у колоколов. Каждая смерть обрушивает накопленную магию на медь."
    nyra "Мы сами ударили в первые три колокола, когда убили королеву…"
    liriel "Они хотят, чтобы Вишап выдохнул день аварии обратно. Следующий заказ — приют. Охотники уже выехали."
    scene expression location_backdrop("images/locations/orphanage.webp",_("Спальня приюта"))
    menu:
        "Перехватить охотников и показать им подложный договор" if bus_flags.get("report"):
            scene expression location_backdrop("images/locations/orphanage_yard.webp", _("Двор приюта"))
            "Лириэль успела остановить платёж. Командир рвёт договор и помогает открыть ворота."
            $ bus_flags["bells"] = True
        "Удержать гончих в круге света, пока выходят дети":
            scene expression location_backdrop("images/locations/orphanage_corridor.webp", _("Коридор приюта"))
            aurelia "Бейте только теней на стенах. Собаки их боятся!"
            call bus_fight(bus_packs["shade_hound"],"forest", artwork="images/locations/orphanage_corridor.webp")
            if _return=="retry":
                return "retry"
            $ bus_flags["bells"] = True
        "Разбить колокол и увести стаю на звон":
            scene expression location_backdrop("images/locations/orphanage_yard.webp", _("Двор приюта"))
            "Из-под кроватей вылезают щенки. Их мать уводит стаю за ворота. По потолку ползёт трещина."
    scene expression location_backdrop("images/locations/orphanage.webp",_("Спальня приюта"))
    aurelia "Знаешь, почему вожак всё возвращается? Вот тут спала девочка из автобуса. Он до сих пор стережёт её кровать."
    return

label last_bus_12:
    scene expression location_backdrop("images/locations/old_depot.webp",_("Депо"))
    menu:
        "Сменить караул в робе культиста" if bus_flags.get("robe"):
            scene expression location_backdrop("images/locations/old_depot_hall.webp", _("Внутренний зал старого депо"))
            "Поддельный жетон подходит. Караульный просит передать сменщику, что его сын ждёт уже четырнадцать лет."
        "Назвать пароль «Пустое место»" if bus_flags.get("password"):
            scene expression location_backdrop("images/locations/old_depot_hall.webp", _("Внутренний зал старого депо"))
            "Диспетчер молча протягивает журнал заказов."
        "Показать медную нить и войти вместе с семьями" if bus_flags.get("cult"):
            $ bus_flags["families"] = True
            "Женщина с детской варежкой в руках освобождает место у колокола."
        "Пройти через ремонтный цех":
            scene expression location_backdrop("images/locations/old_depot_hall.webp", _("Внутренний зал старого депо"))
            call bus_fight(bus_packs["basalt_construct"], artwork="images/locations/old_depot_hall.webp")
            if _return=="retry":
                return "retry"
            $ bus_flags["bells"] = False
            "Пока падает последний голем, лопается ещё одна опора."
    scene expression location_backdrop("images/locations/cult_hideout.webp", _("Тайное убежище культистов"))
    "На глазах Найры кондуктор ставит подпись на пустом бланке. Лист падает на пол. Перо возвращается ровно туда, где уже оставило чернильную точку."
    nyra "Он повторяет одни и те же три секунды. А заказы вы вписываете потом."
    menu:
        "Убедить семьи изменить обряд" if bus_flags.get("families"):
            $ bus_flags["farewell"] = True
            nyra "Дайте им хоть раз доехать до конца."
        "Показать подлог гильдии":
            $ bus_flags["proof"] = True
            liriel "Приостанавливаю все зачистки. Мои ребята укрепят проход."
        "Отдать штурвал «Чёрному хвосту»":
            $ bus_flags["scouts"] = True
            "Разведчики натягивают трос над провалом."
    return

label last_bus_13:
    liriel "До выезда успеем помочь двоим. Остальные пойдут со мной выводить людей."
    $ bus_help = []
    while len(bus_help)<2:
        menu:
            "Риот · Фальстарт · спасение от хвоста" if "riot" not in bus_help:
                $ bus_help.append("riot")
                scene expression location_backdrop("images/locations/blacktail_headquarters.webp", _("Штаб «Чёрного хвоста»"))
                with dissolve
                pause .7
                if not bus_flags.get("trust"):
                    nyra "Я испугалась, что потеряю и тебя. Прости."
                scene expression location_backdrop("images/locations/old_viaduct.webp", _("Старый виадук"))
                "Под ногами разведчика оседает виадук. Риот срывается с места до сигнала."
                menu:
                    "Бежать навстречу, натягивая верёвку":
                        $ bus_flags["riot"] = True
                        show bus_riot happy at partner_position
                        riot "Поймали! Завтра повторим. Только давай без зрителей."
                        hide bus_riot
                    "Дождаться свистка и бросить конец вниз":
                        "Разведчик цепляется за верёвку. Риот молча показывает на оборванный второй конец."
                scene expression location_backdrop("images/locations/academy_guild.webp",_("Гильдия"))
            "Момо · Чужой голос · сорвать выдох" if "mimic" not in bus_help:
                $ bus_help.append("mimic")
                "Две Момо хором спрашивают, чего не хватает в гнезде на троих."
                menu:
                    "Книжной полки для Аурелии":
                        $ bus_flags["mimic"] = True
                        "Одна Момо смеётся. У второй от смеха откидывается крышка."
                        momo "Оставим его? Послушай, как он изображает директора!"
                    "Запаса каши":
                        "Мимик возмущённо выплёвывает половник и прячется под кроватью."
            "Аурелия · Пустая кровать · защита от огня" if "hound" not in bus_help:
                $ bus_help.append("hound")
                scene expression location_backdrop("images/locations/orphanage_corridor.webp", _("Коридор приюта"))
                aurelia "Вожак скребётся в дверь. За ней давно засыпанный ход."
                menu:
                    "Довериться вожаку":
                        $ bus_flags["hound"] = True
                        "Под грудой досок открывается лаз. Последнего ребёнка пёс выносит за воротник."
                    "Запечатать ход и вывести детей через двор":
                        "Все на месте. За перегородкой ещё долго слышны шаги."
                scene expression location_backdrop("images/locations/academy_guild.webp",_("Гильдия"))
            "Айронклад и Морвель · Тихая ковка · задержать вдох" if "clamp" not in bus_help:
                $ bus_help.append("clamp")
                if bus_flags.get("supports"):
                    ironclad "Шахтёры прислали балку. Ещё горячая!"
                morvel "Проклятие повторяет каждый звук. Бом… Бом…"
                menu:
                    "Ударить в паузе":
                        $ bus_flags["clamp"] = True
                        ironclad "Готово! Такой зажим даже дракон с первого раза не раскусит."
                    "Ударить в такт":
                        "Эхо раскалывает заготовку. Морвель успевает отвести осколки."
            "Закончить подготовку":
                return
    return

label last_bus_14:
    scene expression location_backdrop("images/locations/nine_bells.webp", _("Зал девяти колоколов"))
    "Двери открываются прямо в шахту. Кондуктор снова пересчитывает пассажиров. Одного не хватает."
    if bus_flags.get("loop"):
        nyra "Ждём третьего круга… Сейчас!"
    scene expression location_backdrop("images/locations/vishap_lair.webp", _("Логово Вишапа с местом под босса 3×3"))
    show bus_riot warning at partner_position
    riot "Слева! Он расправляет крылья!"
    hide bus_riot
    nyra "Выберем, куда бить. Крылья прикрывают сердце. Когда замахнётся хвостом, ударим по отмеченной части. Перед выдохом цельтесь в голову!"
    call bus_fight(bus_packs["vishap"],"boss_room", artwork="images/locations/vishap_lair.webp")
    if _return=="retry":
        return "retry"
    "Вишап поднимается. С потолка сыплется щебень. В открытых дверях видна рука кондуктора. Он вышел первым, чтобы держать дверь для остальных."
    if patrol_reunion:
        nyra "Место у окна свободно. Я проверила, все на месте. Теперь я подержу дверь."
        "Кондуктор смотрит на пробитый полумесяц и впервые за четырнадцать лет отпускает поручень."
    nyra "Я знаю, кого ты не досчитался. Себя."
    menu:
        "Перенести вес свода на колокола и отпустить Вишапа" if bus_flags.get("bells"):
            $ bus_flags["ending"] = "flight"
            scene expression location_backdrop("images/locations/academy_epilogue_dawn.webp", _("Академия на рассвете после финала"))
            "Девять нот сливаются в одну. Дракон впервые расправляет спину. На рассвете его тень скользит по окнам академии."
        "Дать семьям проститься с пассажирами" if bus_flags.get("farewell"):
            $ bus_flags["ending"] = "farewell"
            "Мама дышит на стекло. С той стороны появляются два кошачьих ушка и кривые усы. Риот дорисовывает хвост. Медная нить распускается."
        "Обрушить шахту за последним автобусом":
            $ bus_flags["ending"] = "collapse"
            scene expression location_backdrop("images/locations/mine_collapse.webp", _("Разрушенная шахта для ветки обрушения"))
            "Найра перерезает трос. Пыль догоняет автобус у ворот. Дороги под гору больше нет."
    $ world_state["current_location"] = "dormitory_5"
    scene expression location_backdrop("images/locations/nyra_room.webp",_("Комната Найры"))
    "Вечером Аурелия раскрывает «Чуткую нить». Между страниц лежит свежий билет. Детским почерком выведено «Спасибо, что подержали дверь»."
    nyra "Момо, ты чего плачешь?"
    momo "У меня ветка в глаз попала."
    nyra "Мы в комнате."
    momo "Очень длинная ветка."
    centered "Глава I\nПоследний рейс завершён"
    return
