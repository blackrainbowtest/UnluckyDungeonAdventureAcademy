default guild_herb_evening_seen = False

transform guild_companion_position:
    xcenter 1255
    yalign 1.0

image guild_hall_bg = day01_background("academy_guild", _("Гильдия экспедиций"), fallback="academy_main_hall")

label guild_late_registration:
    if guild_can_register():
        call guild_first_registration from guild_after_late_registration
    jump academy_location

label guild_first_registration:
    scene expression day01_background("academy_corridor", _("Главный коридор"))
    show nyra neutral at nyra_courtyard_position
    show aurelia greeting at partner_position
    window auto
    if not day_02_aurelia_met:
        aurelia "Ты Найра? Я Аурелия Фоксблейд. Момо говорила, что ты сегодня училась читать следы."
        $ character_change_friendship("aurelia", "introduction", 15)
        $ day_02_aurelia_met = True
    aurelia "Найра, есть минутка? Мне из сиротского приюта прислали записку. Серебролист для перевязок закончился."
    show nyra curious
    nyra "А что случилось? Столько раненых?"
    show aurelia thinking
    aurelia "Одна разбитая коленка. Потом ещё две девочки решили разбить свои точно так же. Им понравилось, что старшая получила после перевязки варенье."
    show nyra smile
    nyra "И ты дала варенье всем троим?"
    show aurelia warm_smile
    aurelia "Всем четырём. Та, которая удержалась на ногах, тоже заслужила. Пойдёшь со мной за травой? Ты разберёшь следы, а я знаю, где её искать."
    nyra "Пойду. Куда сначала?"
    aurelia "В гильдию. Я помогу оформить пропуск. В прошлый раз Лириэль вернула мой бланк за то, что я вместо своей фамилии написала благословение."

    $ world_state["current_location"] = "academy_guild"
    scene guild_hall_bg
    show nyra listening at nyra_courtyard_position
    show aurelia talking at guild_companion_position
    show liriel greeting at partner_position
    liriel "Аурелия, для молитв всё ещё есть графа «Примечания»." id guild_first_registration_afb7ef16
    aurelia "Я за серебролистом. И в этот раз у меня есть напарница." id guild_first_registration_fe1e20a7
    show liriel explaining
    liriel "Тогда распишись за неё. Найра, мне хватит одного имени." id guild_first_registration_965db6ca
    "Лириэль подвинула бланк. Аурелия показала, куда вписать имя, и расписалась в графе сопровождающей."
    show liriel serious
    liriel "Вот твой жетон. F — допуск к простым заказам. А теперь найди в энциклопедии зверя ранга E. Видишь разницу?" id guild_first_registration_45bd7b16
    show nyra thinking
    nyra "А если он сам меня найдёт? Показать жетон?" id guild_first_registration_b36a1559
    liriel "Беги. Потом покажешь мне на карте, где он тебя нашёл. Я туда завтра ещё двоих посылаю." id guild_first_registration_480eae06

    show liriel presenting_contract
    liriel "Мне три пучка серебролиста и отчёт. Листья парные, снизу светлые. Аурелия, на этот раз оставь корни в земле." id guild_first_registration_c269bcdd
    $ guild_registered = True
    $ guild_issue_exit_permit()
    $ first_herb_contract = not quest_current(guild_herb_order)
    $ quest_begin_story(guild_herb_order)
    if first_herb_contract and quest_current(guild_herb_order) and not bus_flags.get("intro"):
        $ bus_flags["intro"] = True
        if renpy.has_label("chapter1_intro"):
            call expression "chapter1_intro" from c3_intro_return
    $ calendar_set_hour(18)
    liriel "Уже шесть вечера. На сегодня всё, к воротам не спеши. Завтра после уроков покажешь дежурному пропуск. За калиткой будет автобусная остановка."

    scene expression day01_background("dormitory_05_corridor", _("Общежитие № 5"))
    show nyra relieved at nyra_courtyard_position
    show aurelia farewell at partner_position
    aurelia "Завтра после уроков пойдём к воротам вместе. А сегодня нам надо хорошенько отдохнуть."
    hide aurelia
    show momo presenting at partner_position, sprite_happy
    $ inventory_add("energy_drink", allow_overflow=True)
    $ inventory_add("bread_with_jam", allow_overflow=True)
    momo "Держи энергетик на завтра и хлеб с вареньем на завтрак. Бонусные ячейки энергии трать в тот же день: утром они сгорают."
    $ world_state["current_location"] = "dormitory_5"
    return

label guild_liriel_visit:
    $ nyra_meet_character("liriel")
    show nyra neutral at nyra_courtyard_position
    show liriel greeting at partner_position
    window auto
    if web_stage == "brief":
        jump web_brief
    elif quest_status("guild_web_nest") == "ready":
        jump web_report
    elif quest_status(guild_herb_order) == "ready":
        show aurelia listening at guild_companion_position
        show liriel checking_herbs
        liriel "Три пучка. Сухие листья и ни одной выдранной луковицы. Вы точно первый раз ходили по контракту?"
        liriel "Теперь отчёт. Одно предложение о встрече у ручья."
        if beginner_forest_stream_fought:
            menu:
                "Одолели слизня на сухом берегу.":
                    nyra "Выманили на сухое. Там и добили." id guild_liriel_visit_fd0ac555
                    $ guild_herb_report = "fight_plain"
                    liriel "Запишу, что тропу пока можно открыть."
                "Слизень отказался освободить берег добровольно.":
                    nyra "Пришлось объяснить на его языке." id guild_liriel_visit_4ac4e398
                    $ guild_herb_report = "fight_joke"
                    liriel "Запишу. Жалобу от слизня рассмотрю в порядке очереди."
        else:
            menu:
                "Обошли слизня по верхней тропе.":
                    nyra "Сверху сухо. С повязкой на ноге там тоже пройдёшь." id guild_liriel_visit_82c5a556
                    $ guild_herb_report = "bypass_plain"
                    liriel "Отмечу верхнюю тропу основной."
                "Разошлись по взаимному согласию.":
                    nyra "Он остался у ручья. Мы остались при своих сапогах." id guild_liriel_visit_d0526433
                    $ guild_herb_report = "bypass_joke"
                    liriel "Хорошо. В следующий раз возьми подпись второй стороны."
        nyra "И ещё. За поляной паутина. Я отметила место."
        aurelia "Я уже занесла ногу. Найра меня за пояс — хвать! До сих пор пряжка набок." id guild_liriel_visit_8ee7716e
        show liriel warm_smile
        liriel "Первое поручение закрыто. За травы держи плату. После четырёх поручений сможешь подать на ранг E."
        $ quest_claim(guild_herb_order)
        show aurelia warm_smile
        aurelia "Отнесу в приют. Там одна девочка храбрится, пока я промываю ранку. А потом просит подуть. Якобы мне на пальцы." id guild_liriel_visit_6103df6a
        liriel "На доске появится задание у сторожки. Там кто-то сгрыз подпорку. Хороший повод проверить, что ты помнишь о жуках."
    elif quest_status(guild_beetle_order) == "ready":
        liriel "Жука записала. Сторожку подопрут до вечера. Хорошо, что ты сначала осмотрела балки."
        $ quest_claim(guild_beetle_order)
        if not quest_completed(guild_beetle_order):
            jump academy_location_hud
        liriel "Пока рабочие ходили к сторожке, у дальней тропы пропали указатели. Повешу заказ. Если возьмёшься, начни с поляны, где видела паутину."
    elif quest_status(guild_spider_order) == "ready":
        if beginner_spider_signs_outcome == "rerouted":
            liriel "Значит, старые таблички у паука. Хорошо. На новую тропу отправлю плотника, а твою пометку оставлю на карте."
        else:
            liriel "Все указатели на месте. Отнесу их плотнику. Может, на этот раз он нарисует стрелки с обеих сторон."
        $ quest_claim(guild_spider_order)
    # Accept completed contracts before opening the next quest board.
    elif quest_completed(guild_herb_order) and not web_stage:
        jump web_invitation
    elif any(quest_status(key) == "ready" for key, definition in quest_definitions.items()
            if quest_remote_claim(definition)):
        show screen academy_quests(journal=True, claim_at="liriel")
        jump academy_location_hud
    else:
        if room_can_chat("liriel"):
            menu:
                "Выбрать тему разговора":
                    call room_conversation("liriel") from guild_topics_liriel
                    jump academy_location
                "Спросить о допуске":
                    pass
        $ rank = guild_rank()
        liriel "Твой допуск сейчас [rank]. Заказы и маршруты лежат на своих местах. Если на карте встретишь карандашную кляксу, это, скорее всего, предупреждение. Я стараюсь писать разборчивее."
    jump academy_location

label guild_board_visit:
    show screen academy_quests(board="guild_board")
    jump academy_location_hud

label guild_routes_visit:
    show nyra neutral at nyra_courtyard_position
    show liriel explaining at partner_position
    window auto
    $ rank = guild_rank()
    liriel "Твой ранг — [rank]. Короткая тропа ведёт в Лес новичков. Для средней сложности нужен D. Для сложной — C."
    if quest_completed(guild_spider_order) and beginner_spider_signs_outcome == "rerouted":
        "На карте Паучьей ложбины видна пометка Найры: «Указатели на месте. Просто теперь это его дом»."
    liriel "Если не знаешь, что выбрать, начинай с маршрута, на котором можешь сама показать дорогу обратно."
    jump academy_location

define guild_herb_report_lines = {
    "fight_plain": _("Одолели слизня на сухом берегу."),
    "fight_joke": _("Слизень отказался освободить берег добровольно."),
    "bypass_plain": _("Обошли слизня по верхней тропе."),
    "bypass_joke": _("Разошлись по взаимному согласию."),
}

label guild_read_herb_report:
    if guild_herb_report in guild_herb_report_lines:
        window auto
        $ guild_report_text = guild_herb_report_lines[guild_herb_report]
        "В копии первого отчёта осталась строка Найры."
        "«[guild_report_text!t]»"
    jump academy_location

label guild_herb_evening:
    $ guild_herb_evening_seen = True
    show nyra curious at nyra_courtyard_position
    window hide
    $ day01_play_sound("audio/sfx/phone_notification.ogg")
    $ guild_phone_headline = (_("Местная ассасинка обезвредила слизня. Слизень от комментариев отказался.") if beginner_forest_stream_fought
                             else _("Местная ассасинка завершила переговоры с липкой стороной."))
    $ guild_phone_messages = ((False, guild_phone_headline),)
    call screen story_phone_chat(character_name("momo"), character_portrait("momo"), guild_phone_messages, guild_evening_replies)
    $ guild_evening_answer = _return
    $ guild_phone_messages += ((True, dict(guild_evening_replies)[guild_evening_answer]),
                               (False, guild_evening_reactions[guild_evening_answer]))
    call screen story_phone_chat(character_name("momo"), character_portrait("momo"), guild_phone_messages, finished=True)
    hide nyra
    return

define guild_evening_replies = (
    ("A", _("Срочно: три пучка серебролиста доставлены целыми.")),
    ("B", _("Гильдия просит не печатать моё имя. На жетоне всё равно только буква.")),
)

define guild_evening_reactions = {
    "A": _("Отлично. Ставлю на первую полосу. Про носки напишу в следующем выпуске."),
    "B": _("Договорились. Подпишу «ассасинка, пожелавшая остаться буквой»."),
}
