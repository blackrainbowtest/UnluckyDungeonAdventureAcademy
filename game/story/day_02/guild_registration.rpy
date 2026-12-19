define liriel = Character(_("Лириэль"), image="liriel")
default guild_herb_evening_seen = False

init 1 python hide:
    art = renpy.list_files()
    for pose, fallback in {
        "neutral": "neutral", "greeting": "neutral", "explaining": "neutral",
        "serious": "neutral", "warm_smile": "greeting",
        "presenting_contract": "explaining", "checking_herbs": "explaining",
    }.items():
        path = "images/characters/liriel/sprites/liriel_" + pose + ".png"
        renpy.image(("guild_liriel_sprite", pose),
                    day01_sprite("liriel", pose if path in art else fallback, _("Лириэль"), art))

transform guild_companion_position:
    xcenter 1255
    yalign 1.0

image guild_hall_bg = day01_background("academy_guild", _("Гильдия экспедиций"), fallback="academy_main_hall")

screen guild_tour_focus(title, description):
    frame:
        xalign 0.5
        ypos 100
        padding (30, 20)
        background Solid("#241732F0")
        vbox:
            spacing 6
            text title size 36 color "#FFD891"
            text description size 28 color "#FFF1DA"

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

    show screen guild_tour_focus(_("Доска гильдии"), _("Здесь можно принять контракт."))
    show guild_liriel_sprite explaining
    liriel "На доске есть три вещи, которые стоит прочитать: что принести, куда идти и сколько тебе должны. Один мой знакомый прочитал только последнее. Принёс лопату вместо лопуха."
    show aurelia_dormitory_sprite confused
    day_02_aurelia "Это была хорошая лопата."
    liriel "Очень. Поэтому она теперь стоит у меня за шкафом."
    show screen guild_tour_focus(_("Карта вылазок"), _("На карте отмечены входы и допуски."))
    liriel "Здесь входы. Ранг D открывает среднюю сложность, C — сложную. Пока ищи зелёную отметку у ворот. Лес новичков начинается там, где кончается ограда."
    show screen guild_tour_focus(_("Лоток Лириэль"), _("Сюда сдают собранные материалы."))
    liriel "А сюда клади добычу. По одной вещи, пожалуйста. Если снизу живой слизень, он сожрёт всё остальное, пока я считаю."
    hide screen guild_tour_focus
    show guild_liriel_sprite presenting_contract
    liriel "Вот ваше поручение. Три пучка серебролиста. Его часто путают с круглолистом. У серебролиста листья растут парами, а снизу они светлее."
    show aurelia_dormitory_sprite explaining
    day_02_aurelia "Нам нужны листья. Корень оставим. Я пообещала детям, что как-нибудь покажу им эту поляну."
    show day01_nyra_sprite smile
    nyra "Хорошо. Беру поручение. А варенья мне, если вернусь без разбитой коленки, полагается?"
    show aurelia_dormitory_sprite warm_smile
    day_02_aurelia "Если вернёшься со всеми тремя пучками, я отдам свою порцию."
    $ guild_registered = True
    $ guild_issue_exit_permit()
    liriel "И пропуск через ворота. Покажешь дежурному, а за воротами свернёшь к автобусной остановке. Оттуда начинается дорога к лесу."
    $ quest_begin_story(guild_herb_order)

    "Лириэль уже потянулась за печатью, когда под дверью прошуршала записка. На бумаге расплылись две строчки, но последние слова ещё можно было разобрать: «Мост закрыт. Нижнюю тропу залило»."
    show guild_liriel_sprite serious
    liriel "Это ваша переправа. Наконец-то отметили. Вчера по этой карте ещё водили первокурсников."
    show aurelia_dormitory_sprite thinking
    day_02_aurelia "Там есть верхняя тропа. Мы с воспитательницей ходили по ней до ручья. Вход за старым корнем, от дороги его не видно."
    show day01_nyra_sprite thinking
    nyra "Если просто провести новую линию, кто-нибудь всё равно пойдёт по старой памяти. Можно взять наш лист и заменить тот, что висит у ворот?"
    show guild_liriel_sprite explaining
    liriel "Можно, когда дозор подтвердит верхнюю тропу. А пока снимем старый лист. Найра, оставайся у карты. Аурелия, покажи ей, где тропа поворачивает от воды."
    "Аурелия рисовала обход по памяти. Найра предложила подписать старые зарубки на дереве, чтобы поворот можно было найти с обеих сторон. Пока Лириэль отзывала старые пропуска, зал опустел."
    show aurelia_dormitory_sprite worried
    day_02_aurelia "Из-за меня ты тут весь вечер. Я просила минутку."
    show day01_nyra_sprite smile
    nyra "Если бы мы ушли после первой минуты, завтра я бы пришла к мосту, которого нет. Покажи лучше, где поставить ноги, если верхняя тропа тоже размыта."
    "Дозорный вернулся к самому закрытию. Верхняя тропа оказалась проходимой. Лириэль сверила его записку с рисунком Аурелии и вывесила новый лист. Часы над стойкой пробили десять."
    $ calendar_set_hour(22)
    show guild_liriel_sprite warm_smile
    liriel "Ворота уже закрыли. Утром сходите на уроки, после боевой подготовки встретитесь у ворот. Подземелье никуда не денется. Трава, надеюсь, тоже."
    day_02_aurelia "Найра, пойдём в пятое общежитие вместе. На дорожке гаснет третий фонарь. Нужно помнить, где начинается лестница."
    scene expression day01_background("academy_courtyard", _("Площадь академии"), period="night")
    show day01_nyra_sprite curious at nyra_courtyard_position
    show aurelia_dormitory_sprite talking at day01_partner_position
    nyra "Ты каждый вечер считаешь фонари?"
    day_02_aurelia "С тех пор, как уверенно помолилась Свету и уверенно споткнулась о третью ступеньку."
    show aurelia_dormitory_sprite warm_smile
    day_02_aurelia "Сегодня держусь за перила. На всякий случай."
    scene expression day01_background("dormitory_05_corridor", _("Общежитие № 5"))
    show aurelia_dormitory_sprite farewell at day01_partner_position
    "Аурелия достала ключ от своей комнаты."
    day_02_aurelia "Завтра после второго урока у ворот. Я возьму сумку и бинты. Спокойной ночи, Найра."
    hide aurelia_dormitory_sprite
    "Щёлкнул замок. В соседней двери показалась Момо."
    show day01_momo_sprite curious at day01_partner_position
    day01_momo "Нашла тебя! Ну, как выглядит первый гильдейский жетон?"
    show day01_nyra_sprite deadpan at nyra_courtyard_position
    nyra "Как медная буква F. Я уже проверила. Если приложить его к домашнему заданию, оно не исчезает."
    show day01_momo_sprite happy
    day01_momo "Жаль. Покажешь утром? А теперь я уйду, пока кто-нибудь не выяснил, как выглядит мой жетон за разговоры после отбоя."
    $ world_state["current_location"] = "dormitory_5"
    return

label guild_liriel_visit:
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
        liriel "Снимаю отметку F, ставлю E. За травы держи плату. За пометку про паутину тебе скажет спасибо тот, кто пойдёт следом."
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
    else:
        $ rank = guild_rank()
        liriel "Твой допуск сейчас [rank]. Заказы и маршруты лежат на своих местах. Если на карте встретишь карандашную кляксу, это, скорее всего, предупреждение. Я стараюсь писать разборчивее."
    jump academy_location

label guild_board_visit:
    window auto
    if quest_can_accept(guild_beetle_order, story=True):
        "На доске висит новый контракт. Кто-то сгрыз подпорку лесной сторожки."
        menu:
            "Взять контракт «Шорох под сторожкой»":
                $ quest_begin_story(guild_beetle_order)
            "Оставить листок на доске":
                pass
    elif quest_can_accept(guild_spider_order, story=True):
        "На доске висит заказ на пропавшие указатели у Паучьей ложбины."
        menu:
            "Взять контракт «Кто ворует таблички?»":
                $ quest_begin_story(guild_spider_order)
            "Оставить листок на доске":
                pass
    else:
        call screen academy_quests(journal=True)
    jump academy_location

label guild_routes_visit:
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
