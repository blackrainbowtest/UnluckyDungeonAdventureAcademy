define liriel = Character(_("Лириэль"), image="liriel")
default guild_herb_evening_seen = False

init 1 python hide:
    art = renpy.list_files()
    for pose, fallback in {
        "neutral": "neutral", "greeting": "neutral", "explaining": "neutral",
        "serious": "neutral", "warm_smile": "greeting",
        "presenting_contract": "explaining", "checking_herbs": "explaining",
    }.items():
        path = "images/characters/liriel/sprites/liriel_" + pose + ".webp"
        renpy.image(("guild_liriel_sprite", pose),
                    day01_sprite("liriel", pose if path in art else fallback, _("Лириэль"), art))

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
    show day01_nyra_sprite neutral at nyra_courtyard_position
    show aurelia_dormitory_sprite greeting at day01_partner_position
    window auto
    if not day_02_aurelia_met:
        day_02_aurelia "Ты Найра? Я Аурелия Фоксблейд. Момо говорила, что ты сегодня училась читать следы."
        $ character_change_friendship("aurelia", "introduction", 15)
        $ day_02_aurelia_met = True
    day_02_aurelia "Найра, есть минутка? Мне из сиротского приюта прислали записку. Серебролист для перевязок закончился."
    show day01_nyra_sprite curious
    nyra "А что случилось? Столько раненых?"
    show aurelia_dormitory_sprite thinking
    day_02_aurelia "Одна разбитая коленка. Потом ещё две девочки решили разбить свои точно так же. Им понравилось, что старшая получила после перевязки варенье."
    show day01_nyra_sprite smile
    nyra "И ты дала варенье всем троим?"
    show aurelia_dormitory_sprite warm_smile
    day_02_aurelia "Всем четырём. Та, которая удержалась на ногах, тоже заслужила. Пойдёшь со мной за травой? Ты разберёшь следы, а я знаю, где её искать."
    nyra "Пойду. Куда сначала?"
    day_02_aurelia "В гильдию. Я помогу оформить пропуск. В прошлый раз Лириэль вернула мой бланк за то, что я вместо своей фамилии написала благословение."

    $ world_state["current_location"] = "academy_guild"
    scene guild_hall_bg
    show expression guild_passer() as guild_hall_passer
    show day01_nyra_sprite listening at nyra_courtyard_position
    show aurelia_dormitory_sprite talking at guild_companion_position
    show guild_liriel_sprite greeting at day01_partner_position
    liriel "Аурелия! Если это опять просьба добавить в бланк строку для молитвы, строка «Примечания» всё ещё в твоём распоряжении."
    day_02_aurelia "Сегодня я привела Найру. Хочу записаться с ней на сбор серебролиста."
    show guild_liriel_sprite explaining
    liriel "Тогда начнём с фамилии. У кого только имя, можно написать имя. У кого восемь фамилий, прошу выбрать любимую."
    "Лириэль подвинула бланк. Аурелия показала, куда вписать имя, и расписалась в графе сопровождающей."
    show guild_liriel_sprite serious
    liriel "Держи жетон F. С ним можно брать поручения для новичков. Буква на жетоне — твой допуск. Буква в энциклопедии — опасность зверя. У встретившегося тебе зверя может быть буква повыше."
    show day01_nyra_sprite thinking
    nyra "И что делать, когда у зверя буква повыше?"
    liriel "Прийти сюда и рассказать, откуда вы на него наткнулись. Я изменю карту. Вторая группа хотя бы не повторит ваш маршрут вслепую."

    show guild_liriel_sprite presenting_contract
    liriel "Вот первое поручение. Три пучка серебролиста. Листья растут парами, а снизу они светлее. Отчёт и травы принесёшь мне."
    $ guild_registered = True
    $ guild_issue_exit_permit()
    $ quest_begin_story(guild_herb_order)
    $ calendar_set_hour(18)
    liriel "Уже шесть вечера. На сегодня всё, к воротам не спеши. Завтра после уроков покажешь дежурному пропуск. За калиткой будет автобусная остановка."

    scene expression day01_background("dormitory_05_corridor", _("Общежитие № 5"))
    show day01_nyra_sprite relieved at nyra_courtyard_position
    show aurelia_dormitory_sprite farewell at day01_partner_position
    day_02_aurelia "Завтра после уроков пойдём к воротам вместе. А сегодня нам надо хорошенько отдохнуть."
    hide aurelia_dormitory_sprite
    show day01_momo_sprite presenting at day01_partner_position, sprite_happy
    $ inventory_add("energy_drink", allow_overflow=True)
    $ inventory_add("bread_with_jam", allow_overflow=True)
    day01_momo "Держи энергетик на завтра и хлеб с вареньем на завтрак. Бонусные ячейки энергии трать в тот же день: утром они сгорают."
    $ world_state["current_location"] = "dormitory_5"
    return

label guild_liriel_visit:
    show day01_nyra_sprite neutral at nyra_courtyard_position
    show guild_liriel_sprite greeting at day01_partner_position
    window auto
    if quest_status(guild_herb_order) == "ready":
        show aurelia_dormitory_sprite listening at guild_companion_position
        show guild_liriel_sprite checking_herbs
        liriel "Три пучка. Сухие листья и ни одной выдранной луковицы. Вы точно первый раз ходили по контракту?"
        liriel "Теперь отчёт. Одно предложение о встрече у ручья."
        if beginner_forest_stream_fought:
            menu:
                "Одолели слизня на сухом берегу.":
                    nyra "Одолели слизня на сухом берегу."
                    $ guild_herb_report = "fight_plain"
                    liriel "Запишу, что тропу пока можно открыть."
                "Слизень отказался освободить берег добровольно.":
                    nyra "Слизень отказался освободить берег добровольно."
                    $ guild_herb_report = "fight_joke"
                    liriel "Запишу. Жалобу от слизня рассмотрю в порядке очереди."
        else:
            menu:
                "Обошли слизня по верхней тропе.":
                    nyra "Обошли слизня по верхней тропе."
                    $ guild_herb_report = "bypass_plain"
                    liriel "Отмечу верхнюю тропу основной."
                "Разошлись по взаимному согласию.":
                    nyra "Разошлись по взаимному согласию."
                    $ guild_herb_report = "bypass_joke"
                    liriel "Хорошо. В следующий раз возьми подпись второй стороны."
        nyra "И ещё. За поляной паутина. Я отметила место."
        day_02_aurelia "Я обещала прикрывать её. В итоге она первой заметила, где мы обе могли вляпаться."
        show guild_liriel_sprite warm_smile
        liriel "Первое поручение закрыто. За травы держи плату. После четырёх поручений сможешь подать на ранг E."
        $ quest_claim(guild_herb_order)
        show aurelia_dormitory_sprite warm_smile
        day_02_aurelia "Отнесу их в приют. Дети, конечно, будут жаловаться, что промывать ссадины холодно. Постараюсь пережить этот суд."
        liriel "На доске появится задание у сторожки. Там кто-то сгрыз подпорку. Хороший повод проверить, что ты помнишь о жуках."
    elif quest_status(guild_beetle_order) == "ready":
        liriel "Жука записала. Сторожку подопрут до вечера. Хорошо, что ты сначала осмотрела балки."
        $ quest_claim(guild_beetle_order)
        liriel "Пока рабочие ходили к сторожке, у дальней тропы пропали указатели. Повешу заказ. Если возьмёшься, начни с поляны, где видела паутину."
    elif quest_status(guild_spider_order) == "ready":
        if beginner_spider_signs_outcome == "rerouted":
            liriel "Значит, старые таблички у паука. Хорошо. На новую тропу отправлю плотника, а твою пометку оставлю на карте."
        else:
            liriel "Все указатели на месте. Отнесу их плотнику. Может, на этот раз он нарисует стрелки с обеих сторон."
        $ quest_claim(guild_spider_order)
    elif any(quest_status(key) == "ready" for key, definition in quest_definitions.items()
            if definition.get("guild_rank") and not definition.get("story_turn_in")):
        show screen academy_quests(board="guild_board", claim_at="academy_guild")
        jump academy_location_hud
    else:
        $ rank = guild_rank()
        liriel "Твой допуск сейчас [rank]. Заказы и маршруты лежат на своих местах. Если на карте встретишь карандашную кляксу, это, скорее всего, предупреждение. Я стараюсь писать разборчивее."
    jump academy_location

label guild_board_visit:
    show screen academy_quests(board="guild_board")
    jump academy_location_hud

label guild_routes_visit:
    show day01_nyra_sprite neutral at nyra_courtyard_position
    show guild_liriel_sprite explaining at day01_partner_position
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
    show day01_nyra_sprite curious at nyra_courtyard_position
    window hide
    $ day01_play_sound("audio/sfx/phone_notification.ogg")
    $ guild_phone_headline = (_("Местная ассасинка обезвредила слизня. Слизень от комментариев отказался.") if beginner_forest_stream_fought
                             else _("Местная ассасинка завершила переговоры с липкой стороной."))
    $ guild_phone_messages = ((False, guild_phone_headline),)
    call screen story_phone_chat(_("Момо"), character_profile_portrait("momo"), guild_phone_messages, guild_evening_replies)
    $ guild_evening_answer = _return
    $ guild_phone_messages += ((True, dict(guild_evening_replies)[guild_evening_answer]),
                               (False, guild_evening_reactions[guild_evening_answer]))
    call screen story_phone_chat(_("Момо"), character_profile_portrait("momo"), guild_phone_messages, finished=True)
    hide day01_nyra_sprite
    return

define guild_evening_replies = (
    ("A", _("Срочно: три пучка серебролиста доставлены целыми.")),
    ("B", _("Гильдия просит не печатать моё имя. На жетоне всё равно только буква.")),
)

define guild_evening_reactions = {
    "A": _("Отлично. Ставлю на первую полосу. Про носки напишу в следующем выпуске."),
    "B": _("Договорились. Подпишу «ассасинка, пожелавшая остаться буквой»."),
}
