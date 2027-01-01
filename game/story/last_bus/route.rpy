image bus_riven neutral = Transform("images/characters/riven/sprites/riven_neutral.webp", xysize=(960,1020), fit="contain", yalign=1.)
image bus_conductor neutral = Transform("images/characters/bus_conductor/sprites/bus_conductor_neutral.webp", xysize=(960,1020), fit="contain", yalign=1.)
image bus_driver neutral = Transform("images/characters/bus_driver/sprites/bus_driver_neutral.webp", xysize=(960,1020), fit="contain", yalign=1.)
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

init python:
    # CODEX_2 supplies these channels in game/core/last_bus_audio.rpy.
    def bus_sound(function, *args):
        handler = getattr(renpy.store, function, None)
        if callable(handler):
            handler(*args)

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
        $ bus_sound("bus_audio_end")
        jump academy_location
    $ bus_sound("bus_audio_end")
    $ quest_event("episode",bus_episodes[bus_day][0])
    $ quest_claim(bus_id())
    if not quest_completed(bus_id()):
        jump academy_location
    $ bus_day += 1
    $ bus_queue()
    if bus_day == 15:
        if renpy.has_label("chapter1_outro"):
            call expression "chapter1_outro" from c3_outro_return
        else:
            centered "Глава I\nПоследний рейс завершён" id last_bus_14_6b79f1dd
    elif bus_day==7:
        nyra "Рассвело. Если успею на первый рейс, застану Айронклад в гильдии." id last_bus_3b151871
    elif bus_day<=14:
        $ bus_hint = quest_definitions[bus_id()]["description"]
        "[bus_hint!t]" id last_bus_75b1281b
    jump academy_location

label bus_train:
    if bus_training and bus_training[0]==calendar_elapsed_days():
        $ renpy.notify(_("Сегодня вы уже тренировались. Бонус действует до конца дня."))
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
        if not bus_flags.get("practice_"+bus_stat):
            $ bus_flags["practice_"+bus_stat] = True
            show bus_riot happy at partner_position
            if bus_stat=="atk":
                "Риот снимает лапы и пытается развязать шнурок зубами."
                nyra "Я тебе руку отбила?!"
                riot "Нет, у меня бантик затянулся. Но я видела, как ты обрадовалась."
            elif bus_stat=="def":
                "Найра отступает на полшага. Кулак Риот свистит мимо уха."
                riot "Кто тебе показал, как я бью?"
                nyra "Ты. Вчера. Когда до звонка оставался один пирожок."
            else:
                "На последнем повороте Риот оглядывается. Найра уже ждёт её у финиша."
                riot "Ты срезала!"
                nyra "А ты зачем каждый круг через коня прыгаешь?"
                riot "Потому что могу."
            hide bus_riot
        else:
            $ renpy.notify({"atk":_("Атака +2 до вечера"),"def":_("Защита +2 до вечера"),"spd":_("Скорость +2 до вечера")}[bus_stat])
    else:
        nyra "Сначала бы отдышаться."
    jump academy_location

label bus_fight(pack, arena="cave", guest=None):
    $ renpy.dynamic("story_roster")
    $ story_roster = bus_party(guest)
    if story_roster is None:
        call screen forest_replacement(guest)
        if _return is False:
            return "retry"
        $ story_roster = bus_party(guest, _return)
    if not bus_entry_paid:
        if not pay_expedition(2, field=True):
            return "retry"
        $ bus_entry_paid = True
    $ bus_sound("bus_scene_end")
    $ squad_begin_expedition(story_roster)
    call dungeon_combat(pack[0],difficulty=2,support=pack[1:],background_kind=arena,roster=story_roster, reward_kind="story")
    $ bus_sound("bus_audio_end")
    if _return!="victory":
        if player["hp"]<=0:
            $ change_player_hp(1-player["hp"])
        nyra "Все за мной! Дорогу назад я хоть с закрытыми глазами найду." id bus_fight_16b0df33
        return "retry"
    return

label last_bus_5:
    show director neutral at partner_position
    academy_director "За тропу тебе премия. А за дверь я бы с тебя вычла. Твоя сестра чуть не снесла её, когда узнала, что ты вернулась." id last_bus_5_4cbd0993
    hide director
    show bus_riot neutral at partner_position
    nyra "Риот?! Ты как меня нашла?" id last_bus_5_7da5fe79
    show bus_riot playful at partner_position
    riot "Ты на каждом повороте оставляешь одну и ту же царапину. Иди сюда, дурочка." id last_bus_5_f1ea9832
    call chapter1_cg("d05_reunion") from c7_d05_reunion_return
    "Риот так крепко обнимает Найру, что медаль оставляет на щеке отпечаток единицы."
    riot "На третьем ударе часов я стояла у ворот. Ты опять руку протянула."
    nyra "Так ты видела?! А кто в семь лет на той ступеньке оба клыка оставил?"
    riot "Один. Второй я обменяла у тебя на обещание всегда меня брать с собой."
    show bus_riot happy at partner_position
    riot "Попробуй теперь от меня сбеги. У меня рекорд академии! Буду в спортзале. Там и душ уже починили." id last_bus_5_68bfb43c
    hide bus_riot
    academy_director "Найра, в старой шахте пропала смена. В гильдии ждут тебя. Допуск на обычную сложность я подписала." id last_bus_5_9b6d693c
    scene expression location_backdrop("images/locations/academy_guild.webp",_("Гильдия"))
    show liriel greeting at partner_position
    liriel "Найра, ты когда-нибудь ездила в автобусе под сиденьем?" id last_bus_5_670c16e0
    nyra "А что, так дешевле?" id last_bus_5_c8f11ff9
    liriel "Для вашей королевы пауков кто-то оплатил целый рейс." id last_bus_5_480ccb28
    hide liriel
    show bus_syl smirk at partner_position
    sylviel "Сильвиэль. Некромантка. Загляни королеве в глаз. У мёртвых прекрасная память на лица." id last_bus_5_34869cab
    scene forest_bus_interior
    call chapter1_cg("d05_memory") from c7_d05_memory_return
    "Доски ящика. Руки в чёрных рукавах. В щели трижды мелькает столб с одной глубокой зарубкой."
    menu:
        "Что запомнила королева?"
        "Автобус ходит кругами":
            $ bus_flags["loop"] = True
            show bus_syl playful at partner_position
            sylviel "Трижды мимо одной зарубки. На третьем круге водитель оставляет дверь открытой. Вот твой шанс." id last_bus_5_40eecf0a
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
        "Найра вздрагивает во сне. Под веткой отпечатался свежий след сапога. Носком к дереву." id last_bus_6_b75d85cd
    scene expression location_backdrop("images/locations/ritual_tree.webp", _("Засада на дереве с видом на поляну"))
    $ bus_sound("bus_cue", "branches")
    "Из клетки вырываются мотыльки. Внизу кто-то шепчет «Найтшейд». Найра едва не отзывается." id last_bus_6_bd88a59b
    scene expression location_backdrop("images/locations/forest_ritual.webp",_("Поляна обряда"))
    $ bus_sound("bus_cue", "ritual")
    $ bus_sound("bus_score", "alarm")
    call chapter1_cg("d06_ambush") from c7_d06_ambush_return
    "Из-под соседнего капюшона высовывается рука. Два пальца у запястья. Старый знак разведчиков — свой."
    if "momo" in squad_members:
        momo "Видишь клетку? Защёлка снаружи. Их сюда привезли."
    if "aurelia" in squad_members:
        aurelia "У крайнего школьный жетон. Дай мне отвести его от огня."
    "Человек у клетки" "Если ты меня слышишь, Найтшейд, не смотри сюда."
    menu:
        "Выбить фонари и напасть":
            call bus_fight(bus_packs["cult_patrol"], bus_enemy_arenas["cult_patrol"])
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
    "К рассвету Найра уже в сотый раз шепчет «Найтшейд». Где она слышала этот голос?" id last_bus_6_c67f1c4a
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
            liriel "Подпись знакомая. Я по такому же заказу чуть премию не выдала. Придержу деньги. Посмотрим, кто придёт ругаться." id last_bus_7_543e2292
        "Умолчать о знакомом голосе":
            liriel "Здесь ты так надавила пером, что порвала лист. Ладно. Оставим строку пустой." id last_bus_7_a752bfc1
    hide liriel
    if not bus_flags.get("advance"):
        $ inventory_gain_gold(academy_pickaxe_price)
        $ bus_flags["advance"] = True
    scene expression location_backdrop("images/locations/guild_mine_entrance.webp", _("Вход в шахту гильдии"))
    if not nyra_character_has_met("orren"):
        $ nyra_meet_character("orren")
        show orren neutral at partner_position
        orren "Я Оррен, веду спасательные работы. Кто у вас легче всех?" id c1_rescue
        nyra "А верёвку вы уже на меня накинули." id c1_rope
        orren "Вот и первый урок. Не снимай. Если дёрнешь дважды, я тебя вытащу." id c1_knot
        hide orren
    ironclad "На кирку я тебе дала. А теперь тихо… Слышишь три удара? Ещё живы. Стучи в ответ!" id last_bus_7_48b10a5b
    menu:
        "Купить кирку в магазине и вернуться" if not inventory_has("pickaxe"):
            return "retry"
        "Подпереть свод рудой · один удар киркой" if inventory_has("pickaxe"):
            scene expression location_backdrop("images/locations/guild_mine_tunnel.webp", _("Шахтный тоннель"))
            call bus_fight(bus_packs["mine_supports"], bus_enemy_arenas["mine_supports"], guest="ironclad")
            if _return=="retry":
                return "retry"
            $ inventory_use_tool("pickaxe")
            $ bus_flags["supports"] = True
        "Ответить тремя ударами и направить жуков к завалу":
            scene expression location_backdrop("images/locations/guild_mine_tunnel.webp", _("Шахтный тоннель"))
            "Жуки прогрызают проход. За последним шахтёром из стены вырывается рудный элементаль." id last_bus_7_f5ca03e8
            call bus_fight(bus_packs["mine_blockage"], bus_enemy_arenas["mine_blockage"], guest="ironclad")
            if _return=="retry":
                return "retry"
            if inventory_has("pickaxe"):
                $ inventory_use_tool("pickaxe")
                $ bus_loot.extend(["copper_ore"]*3)
                $ bus_collect()
                ironclad "Три куска меди. На зажим хватит."
    scene expression location_backdrop("images/locations/guild_ore_hall.webp", _("Рудный зал"))
    "Шахтёры выходят по одному. Медная труба под ногами всё ещё звенит, хотя молоты давно смолкли."
    $ nyra_meet_character("brann")
    show brann neutral at partner_position
    brann "Молотки на землю! Кто ещё внизу?" id c1_pipe
    nyra "Бранн, вы же сами всех пересчитали." id c1_headcount
    brann "Я тут старшим двадцать лет. Труба впервые стучит в ответ." id c1_listen
    ironclad "Дай сюда. На голой трубе эхо за второй удар сойдёт. Прижми рукавицу к стыку."
    $ bus_sound("bus_cue", "reply")
    "Айронклад отбивает три коротких. Бранн зажимает трубу обеими ладонями. Из глубины прилетает четвёртый."
    brann "Это я придумал. Четвёртый значит «ждите меня». Ребятам из старой смены всё часы переводил, чтоб не опаздывали."
    ironclad "А их кто-нибудь ждал?"
    "Бранн снимает с пояса фонарь. На дужке четырнадцать зарубок."
    brann "Каждую годовщину. До последнего рейса."
    "Айронклад берёт второй молоток. Четыре удара уходят вниз."
    ironclad "Сегодня подождём вдвоём."
    hide brann
    return

label last_bus_8:
    if not nyra_character_has_met("zeyra"):
        $ nyra_meet_character("zeyra")
        $ nyra_meet_character("selma")
        $ nyra_meet_character("aelyn")
        show zeyra neutral at rival_position
        zeyra "Найра? Я Зейра. Спорим на ужин, что моя тройка закончит раньше твоей?" id c1_race
        nyra "А двое других знают, что ты уже поставила их ужин?" id c1_terms
        hide zeyra
        show selma neutral at rival_position
        selma "Я Сэльма. На всякий случай уточню, я ем за четверых." id c1_meal
        hide selma
        show aelyn neutral at rival_position
        aelyn "Зейра, подними оба листа к свету." id c1_paper
        show aelyn focused
        aelyn "Видишь кляксу под подписью? Даже хвостик совпал." id c1_ink
        hide aelyn
        show zeyra focused at rival_position
        zeyra "Отбой. Аэлин, снимай копии. Сэльма, у дверей дежуришь ты." id c1_stake
        hide zeyra
        show selma focused at rival_position
        selma "Поздно. Выпускники уже у ворот. Найра, какой заказ им оставить?" id c1_gate
        hide selma
    liriel "На обоих заказах одна подпись. Выбирай, где сама проверишь, что происходит. На второй заказ уже рвутся выпускники." id last_bus_8_8b4b4c72
    menu:
        "Оранжерея · переплести корни в изгородь":
            scene expression location_backdrop("images/locations/greenhouse.webp",_("Оранжерея"))
            nyra "Подрежем только те побеги, что тянутся к стеклу!"
            call bus_fight(bus_packs["garden_shoots"], bus_enemy_arenas["garden_shoots"])
            if _return=="retry":
                return "retry"
            $ bus_flags["garden"] = True
            "Изгородь гасит удар. Вдалеке со звоном разлетается купол обсерватории."
        "Обсерватория · увести стеклянных скатов зеркалом":
            scene expression location_backdrop("images/locations/observatory.webp",_("Обсерватория"))
            nyra "Аурелия, поворачивай зеркало! Я разберусь с теми, кто летит на свет."
            call bus_fight(bus_packs["mirror_rays"], bus_enemy_arenas["mirror_rays"], guest="aurelia")
            if _return=="retry":
                return "retry"
            $ bus_flags["garden"] = False
            "Скаты послушно уходят за отражением луны. Внизу лопаются стёкла оранжереи."
    call bus_damage from c3_damage_return
    liriel "Выпускники перебили всех. Пришли за премией. А я нашла свидетельство о смерти заказчика. Дата смерти — четырнадцать лет назад." id last_bus_8_77df2a8d
    return

label last_bus_9:
    scene expression location_backdrop("images/locations/forest_bus_roof.webp", _("Крыша движущегося автобуса"))
    $ bus_sound("bus_cue", "roof")
    $ bus_sound("bus_cue", "wind")
    $ bus_sound("bus_score", "chase")
    show expression Transform("images/characters/blacktail_heavy/sprites/combat/blacktail_heavy_combat.webp", xzoom=-1.0, xysize=(850,990), fit="contain", xanchor=0.5, yanchor=1.0, xpos=1920, ypos=1200) as blacktail_heavy
    show expression Transform("images/characters/blacktail_scout/sprites/combat/blacktail_scout_combat.webp", xzoom=-1.0, xysize=(850,925), fit="contain", xanchor=0.5, yanchor=1.0, xpos=1150, ypos=1200) as blacktail_scout
    show expression Transform("images/characters/blacktail_assassin/sprites/combat/blacktail_assassin_combat.webp", xzoom=-1.0, xysize=(850,740), fit="contain", xanchor=0.5, yanchor=1.0, xpos=465, ypos=1200) as blacktail_assassin
    "Чёрные плащи мелькают на крыше автобуса. Один из разведчиков бросает Найре моток верёвки."
    "Разведчик" "Найтшейд! Держи!"
    hide blacktail_heavy
    hide blacktail_scout
    hide blacktail_assassin
    show bus_riot worried at partner_position
    riot "Найра, ты же сказала, что завязала."
    nyra "Смотри, какой узел."
    show bus_riot stern at partner_position
    riot "Про «Чёрный хвост», Найра. Посмотри на меня." id last_bus_9_21f933f7
    hide bus_riot
    "Найра узнаёт голос с поляны. Разведчик передаёт ей список тех, кого культ обещает вернуть. Посередине страницы — имя мамы."
    call chapter1_cg("d09_chase") from c7_d09_chase_return
    "Автобус входит в поворот. С крыши срывается лист с печатью депо. Найра прижимает его к жести ладонью."
    riot "Сейчас будет развилка! Найра, почему ты встала?"
    "Под пальцами — мамина подпись. Даже крохотная клякса там, где она всегда ставила точку вместо сердечка."
    menu:
        "Показать список Риот и доверить ей погоню":
            show bus_riot worried at partner_position
            riot "Мама… Дай руку. Нет, я сама поведу. Просто дай руку." id last_bus_9_4dd2dabd
            hide bus_riot
            "Риот отталкивается от бортика и уходит на соседнюю крышу. Верёвка натягивается, подхватывая Найру над просветом."
            call bus_fight(bus_packs["roof_rope"], bus_enemy_arenas["roof_rope"], guest="riot")
            if _return=="retry":
                return "retry"
            $ bus_flags["trust"] = True
        "Спрятать список и срезать путь":
            "Найра ныряет под балку. Риот приходится отпустить верёвку, чтобы не врезаться в опору."
            call bus_fight(bus_packs["roof_beam"], bus_enemy_arenas["roof_beam"], guest="riot")
            if _return=="retry":
                return "retry"
            "Найра складывает лист вчетверо, пряча мамино имя под большим пальцем." id last_bus_9_adaf650a
    return

label last_bus_10:
    if bus_flags.get("trust"):
        show bus_riot neutral at partner_position
        riot "Я всю ночь обводила её подпись. Смотри, у меня теперь тоже получается."
        nyra "Мама бы первым делом проверила твой дневник."
        riot "Я ей сама покажу. Если найдём. Спасибо, что дала мне прочесть."
        hide bus_riot
    else:
        show bus_riot worried at partner_position
        riot "Про маму я узнала от чужого человека. А если бы ты с той крыши сорвалась, мне бы тоже он сказал?" id last_bus_10_22ffb235
        nyra "Я думала, ты отпустишь верёвку."
        riot "Я и отпустила. Когда ты ушла под балку одна."
        hide bus_riot
    morvel "Три глотка. Три чужие памяти. Если увидишь себя в окне — не открывай."
    scene forest_bus_interior
    $ bus_sound("bus_cue", "brakes")
    $ bus_sound("bus_score", "crash")
    $ bus_views = []
    while len(bus_views)<3:
        menu:
            "За тринадцать минут до обвала"
            "Водитель" if "wheel" not in bus_views:
                $ bus_views.append("wheel")
                show bus_driver neutral at partner_position
                call chapter1_cg("d10_disaster") from c7_d10_disaster_return
                "Тормоз проваливается до пола. Кондуктор выбивает дверь ногой и выпрыгивает первым."
                hide bus_driver
            "Ученица" if "girl" not in bus_views:
                $ bus_views.append("girl")
                show bus_conductor neutral at partner_position
                "Девочка суёт билет между страницами «Чуткой нити». За окном золотой глаз размером с дом."
                hide bus_conductor
            "Пассажир в робе" if "bell" not in bus_views:
                $ bus_views.append("bell")
                scene expression location_backdrop("images/locations/nine_bells.webp", _("Зал девяти колоколов"))
                "Девять медных колоколов принимают на себя горячее дыхание. Свод шахты останавливается в ладони от крыши."
                scene forest_bus_interior
    $ bus_sound("bus_score", "silence")
    show bus_syl surprised at partner_position
    menu:
        "Кто удержал свод?"
        "Вишап подставил спину":
            $ bus_flags["heart"] = True
            show bus_syl explaining at partner_position
            sylviel "Вот куда ушла его левая лапа. Держит балку. А под ней теперь прямо к сердцу можно подобраться." id last_bus_10_ae6c1d2d
        "Колокола приняли удар":
            show bus_syl neutral at partner_position
            sylviel "Колокола отводят жар. Посмотри на лапы. Он четырнадцать лет не может их опустить." id last_bus_10_4d0a816e
    show bus_syl worried at partner_position
    sylviel "Дай руку, Найра. Слышишь, под полом стучат? Я уже дважды ответила." id last_bus_10_93b6a21f
    hide bus_syl
    return

label last_bus_11:
    liriel "Вот за что я платила. Культ сгоняет тварей к колоколам. Мы убиваем их, и вся магия бьёт в медь." id last_bus_11_881039c0
    nyra "Мы сами ударили в первые три колокола, когда убили королеву…"
    liriel "Хотят, чтобы Вишап выдохнул обратно день аварии. Найра, я подписала ещё один заказ. Приют. Догони охотников!" id last_bus_11_6b41975f
    scene expression location_backdrop("images/locations/orphanage.webp",_("Спальня приюта"))
    "Аурелия, не глядя, поддевает ногтем третью доску у двери. В щели лежит ключ на выцветшей ленте."
    aurelia "Я здесь жила. Когда меня забрали, неделю спала в сапогах. Боялась, вдруг ночью позовут обратно, а я долго шнурую."
    "Найра тянется к шнуркам на её сапогах. Аурелия уже стоит босиком."
    aurelia "Ступай куда я. На третьей половице просыпается весь этаж."
    if shelter.get("bell"):
        "Из-под пола доносятся два тихих удара. Найра отвечает костяшкой по трубе."
        nyra "Марта приняла дежурство. Дети уже идут к ней."
        "В щели у двери появляется рука Нами. По одному, держась за подол её рубашки, из спальни выбираются малыши."
    if not nyra_character_has_met("marta"):
        $ nyra_meet_character("marta")
        $ nyra_meet_character("til")
        $ nyra_meet_character("nella")
        show marta neutral at partner_position
        marta "Нелла, отдай ключ. Я обещала вывести всех детей." id c1_keys
        show nella neutral at child_left
        nella "А вы обещали, что к нам можно с собаками!" id c1_lock
        hide marta
        show til neutral at child_right
        til "Марта, он у меня автобус отнял. Я полез под кровать, а он меня за воротник — и вон." id c1_bus
        nyra "А потом что было?" id c1_danger
        til "А потом на кровать потолок упал." id c1_beam
        hide til
        show marta neutral at partner_position
        marta "Нелла, открывай. За пса отвечаю я." id c1_deal
        hide marta
        hide nella
    menu:
        "Перехватить охотников и показать им подложный договор" if bus_flags.get("report"):
            scene expression location_backdrop("images/locations/orphanage_yard.webp", _("Двор приюта"))
            "Лириэль успела остановить платёж. Командир рвёт договор и помогает открыть ворота."
            $ bus_flags["bells"] = True
        "По сигналу Нами вывести детей через мастерскую" if shelter.get("bell"):
            scene expression location_backdrop("images/locations/sewer_workshop.webp", _("Подземная мастерская"))
            "Ключ всё там же, в нижнем ящике. Найра отпирает решётку. У лестницы неподвижно стоит Тиль."
            til "Я в воду не пойду."
            "Люнетта капает зелье на носки его сапог. В тёмном проходе вспыхивают две лиловые точки."
            lunetta "Водитель, включайте дальний свет. У нас пассажиры."
            "Тиль даёт гудок. За ним через сухой проход тянется целая вереница светящихся башмаков."
            $ bus_flags["bells"] = True
            $ shelter["passage"] = True
        "Удержать гончих в круге света, пока выходят дети":
            scene expression location_backdrop("images/locations/orphanage_corridor.webp", _("Коридор приюта"))
            aurelia "Не трогай пса! Видишь, от чего он пятится? Бей по теням на стене!" id last_bus_11_dc6104a9
            call bus_fight(bus_packs["shelter_shadows"], bus_enemy_arenas["shelter_shadows"], guest="aurelia")
            if _return=="retry":
                return "retry"
            $ bus_flags["bells"] = True
        "Разбить колокол и увести стаю на звон":
            scene expression location_backdrop("images/locations/orphanage_yard.webp", _("Двор приюта"))
            $ bus_sound("bus_cue", "shelter")
            "Из-под кроватей вылезают щенки. Их мать уводит стаю за ворота. По потолку ползёт трещина."
    scene expression location_backdrop("images/locations/orphanage.webp",_("Спальня приюта"))
    call chapter1_cg("d11_rescue") from c7_d11_rescue_return
    $ nyra_meet_character("nami")
    $ nyra_meet_character("lunetta")
    show nami neutral at child_left
    if shelter.get("met"):
        nami "Найра, к порогу! У нас тормоза на смену пришли!"
        "Найра ловит ногой укатившуюся гайку. Впервые за весь вечер у Нами перестают дрожать руки."
    else:
        nami "Люнетта, посвети. Я колесо нашла, а гайку не вижу." id c1_nut
    show lunetta neutral at child_right
    if shelter.get("grave") in ("paid","gift"):
        "В темноте дважды щёлкает пряжка. На второй щелчок Люнетта зажигает огонёк."
        lunetta "Ты запомнила промежуток."
    else:
        lunetta "Только капельку. А то в прошлый раз мыши до утра светились." id c1_mice
    "Нами затягивает гайку. У игрушечного автобуса Тиля загораются лиловые фары." id c1_lamps
    hide lunetta
    show marta warm at partner_position
    marta "Тиль велел узнать, сколько с него за ремонт. У него полпряника." id c1_fare
    nami "Два места у окна. И пусть в этот раз довезёт нас до моря." id c1_seats
    hide nami
    hide marta
    "Автобус катится по одеялу и съезжает в ямку у края кровати." id c1_dip
    aurelia "Я каждое утро расправляла это одеяло. К вечеру опять ямка у ног. Он всё ждёт девочку из автобуса." id last_bus_11_e14e0f17
    return

label last_bus_12:
    scene expression location_backdrop("images/locations/old_depot.webp",_("Депо"))
    $ bus_sound("bus_cue", "depot")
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
        "Остановить повтор рейса в зале депо":
            scene expression location_backdrop("images/locations/old_depot_hall.webp", _("Внутренний зал старого депо"))
            nyra "Опять тот же пассажир. Я уже трижды видела, как он отдаёт билет. Надо разорвать петлю!" id c5_loop
            call bus_fight(bus_packs["depot_loop"], bus_enemy_arenas["depot_loop"])
            if _return=="retry":
                return "retry"
            "Пассажир наконец выходит. Кондуктор прячет компостер и проходит сквозь дверь." id c5_exit
        "Пройти через ремонтный цех":
            scene expression location_backdrop("images/locations/old_depot_hall.webp", _("Внутренний зал старого депо"))
            call bus_fight(bus_packs["depot_cult"], bus_enemy_arenas["depot_cult"])
            if _return=="retry":
                return "retry"
            $ bus_flags["bells"] = False
            "Стражник роняет меч. За спиной главы культа трещит ещё одна опора." id last_bus_12_55315af2
    scene expression location_backdrop("images/locations/cult_hideout.webp", _("Тайное убежище культистов"))
    "Женщина у стола распускает рукавичку. Пряжа ложится на пол кудрявой дорожкой."
    "Женщина" "Он уехал в сентябре. Я ему пару к зиме связала. С тех пор каждую осень перевязываю на размер больше."
    "Найра подбирает с пола крошечную выкройку. На обрывке газеты обведена детская ладонь."
    nyra "Можно я подержу нитку?"
    "Женщина" "Вот здесь прижми. У него мизинчик вечно мёрз."
    "На глазах Найры кондуктор ставит подпись на пустом бланке. Лист падает на пол. Перо возвращается ровно туда, где уже оставило чернильную точку."
    nyra "Три секунды по кругу. Вы ему пустой лист подсовываете, а потом вписываете, кого убить." id last_bus_12_e8b4a878
    menu:
        "Убедить семьи изменить обряд" if bus_flags.get("families"):
            $ bus_flags["farewell"] = True
            nyra "Если пустить всё с начала, он снова сядет в тот автобус. И вы опять будете вязать эти варежки."
            "Женщина" "А если я здесь отпущу нить, сколько у меня будет времени?"
            nyra "Пока я держу дверь."
            "Женщина снимает со спицы последнюю петлю. Зовёт остальных по именам."
        "Показать подлог гильдии":
            $ bus_flags["proof"] = True
            liriel "Снимайте с доски все зачистки. Кто уже взял заказ — за мной. Будем крепить свод." id last_bus_12_455b10d0
        "Отдать штурвал «Чёрному хвосту»":
            $ bus_flags["scouts"] = True
            "Разведчики натягивают трос над провалом."
    return

label last_bus_13:
    $ nyra_meet_character("veyla")
    $ nyra_meet_character("sorenna")
    show veyla neutral at partner_position
    veyla "Мой купол выдержит один выдох. Соренна, сколько у тебя людей на выходе?" id c1_ward
    show sorenna neutral at nyra_courtyard_position
    sorenna "По следам — шестеро. Обратно прошли пятеро." id c1_track
    veyla "Отменяю зачёт по защитным чарам. Иду с тобой." id c1_lesson
    sorenna "Зачёт по следопытству сдали пятеро. Шестого пойдём вытаскивать." id c1_six
    hide sorenna
    hide veyla
    call chapter1_cg("d13_eve") from c7_d13_eve_return
    liriel "Выбери два дела. Потом выезжаем. Тех, кто останется, заберу выводить людей." id last_bus_13_9e949884
    $ bus_help = []
    while len(bus_help)<2:
        menu:
            "Риот · Фальстарт · спасение от хвоста" if "riot" not in bus_help:
                $ bus_help.append("riot")
                scene expression location_backdrop("images/locations/blacktail_headquarters.webp", _("Штаб «Чёрного хвоста»"))
                with dissolve
                pause .7
                if not bus_flags.get("trust"):
                    nyra "Я всё думала, как уберечь тебя от плохих новостей. А потом чуть сама такой новостью не стала. Прости." id last_bus_13_757fdef4
                show bus_riven neutral at partner_position
                "Ривен" "На виадуке мой разведчик. Заберёте его по свистку." id blacktail_viaduct_order
                riot "А если мост рухнет раньше, командир?" id blacktail_viaduct_question
                "Ривен" "Тогда, Риот, свистеть я буду тебе вслед." id blacktail_viaduct_reply
                hide bus_riven
                scene expression location_backdrop("images/locations/old_viaduct.webp", _("Старый виадук"))
                "Под ногами разведчика оседает виадук. Риот срывается с места до сигнала."
                menu:
                    "Бежать навстречу, натягивая верёвку":
                        $ bus_flags["riot"] = True
                        show bus_riot happy at partner_position
                        riot "Ты побежала ко мне. Даже свистка не дождалась." id last_bus_13_637088ea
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
                aurelia "Я этот ход сама заколотила. А он так же скрёбся, когда за дверью плакали дети." id last_bus_13_38a245b9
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
                morvel "Молот придержи. Слышишь второе «бом»? Это проклятие за тобой повторяет." id last_bus_13_7e07361a
                menu:
                    "Ударить в паузе":
                        $ bus_flags["clamp"] = True
                        ironclad "Готово! Такой зажим даже дракон с первого раза не раскусит."
                    "Ударить в такт":
                        "Эхо раскалывает заготовку. Морвель успевает отвести осколки."
            "Закончить подготовку":
                jump bus_supper
    jump bus_supper
    return

label last_bus_14:
    scene expression location_backdrop("images/locations/nine_bells.webp", _("Зал девяти колоколов"))
    "Двери открываются в шахту. Кондуктор водит пальцем по списку. Доходит до конца. Начинает сначала." id last_bus_14_dc43685b
    if bus_flags.get("proof"):
        "На каждой балке белеет сорванный с доски заказ. На обороте — подписи тех, кто остался держать распорки."
        liriel "Подписала первой. На этот раз я прочитала и мелкий шрифт."
    elif bus_flags.get("scouts"):
        "Разведчики выдёргивают Найру за страховку. Там, где она стояла, камень летит в темноту."
        riot "Дёрни дважды, если хвост пойдёт в нашу сторону. Они вытянут весь ряд."
    if bus_flags.get("loop"):
        nyra "Ждём третьего круга… Сейчас!"
    scene expression location_backdrop("images/locations/vishap_lair.webp", _("Логово Вишапа с местом под босса 3×3"))
    $ bus_sound("bus_score", "vishap")
    show bus_riot warning at partner_position
    "В стене открывается золотой глаз. По зрачку, как по чёрному озеру, плывёт отражение автобуса."
    call chapter1_cg("d14_awake") from c7_d14_awake_return
    "Вишап делает первый за четырнадцать лет вдох. Над головой одновременно подпрыгивают девять тяжёлых языков."
    riot "Слева! Он расправляет крылья!"
    hide bus_riot
    nyra "Крылья закрывают сердце! Замахнётся хвостом — бейте по метке. Втянет воздух — в голову!" id last_bus_14_1515e9ff
    call bus_fight(bus_packs["vishap"],"boss_room", guest="riot")
    if _return=="retry":
        return "retry"
    $ bus_sound("bus_cue", "vault")
    "Вишап поднимается. С потолка сыплется щебень. В открытых дверях видна рука кондуктора. Он вышел первым, чтобы держать дверь для остальных."
    "На полу лежит его список. Найра проводит пальцем по строчкам. Против каждого имени — дырочка от компостера. Внизу ещё одна строчка, без имени."
    nyra "Вы себя не посчитали." id last_bus_14_d8815717
    if patrol_reunion:
        nyra "У окна ещё одно место. Идите, я подержу." id last_bus_14_eb93c3f7
        "Кондуктор смотрит на пробитый полумесяц и впервые за четырнадцать лет отпускает поручень."
    $ bus_sound("bus_score", "silence")
    if not patrol_reunion:
        "Найра вписывает в пустую строчку «Кондуктор» и подставляет лист под его руку. Щёлк. Дверь остаётся у неё в ладони."
    menu:
        "Перенести вес свода на колокола и отпустить Вишапа" if bus_flags.get("bells"):
            $ bus_flags["ending"] = "flight"
            $ bus_sound("bus_score", "flight")
            call chapter1_cg("d14_flight") from c7_d14_flight_return
            scene expression location_backdrop("images/locations/academy_epilogue_dawn.webp", _("Академия на рассвете после финала"))
            $ bus_sound("bus_cue", "nine")
            "Девять нот сливаются в одну. Дракон впервые расправляет спину. На рассвете его тень скользит по окнам академии."
        "Дать семьям проститься с пассажирами" if bus_flags.get("farewell"):
            $ bus_flags["ending"] = "farewell"
            $ bus_sound("bus_score", "farewell")
            "Мама дышит на стекло. С той стороны появляются два кошачьих ушка и кривые усы. Риот дорисовывает хвост. Медная нить распускается."
        "Обрушить шахту за последним автобусом":
            $ bus_flags["ending"] = "collapse"
            $ bus_sound("bus_score", "collapse")
            scene expression location_backdrop("images/locations/mine_collapse.webp", _("Разрушенная шахта для ветки обрушения"))
            "Найра перерезает трос. Пыль догоняет автобус у ворот. Дороги под гору больше нет."
    call bus_aftermath from c3_aftermath_return
    call bus_epilogue from c3_epilogue_return
    return
