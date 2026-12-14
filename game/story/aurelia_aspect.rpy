default aurelia_night_seen = False
default aurelia_day_followup_seen = False
default aurelia_night_talk_count = 0
default aurelia_day_talk_count = 0

define aurelia_day_lines = (
    _("Одна первокурсница вчера растерялась на тренировке. Я обещала прийти пораньше и ещё раз показать ей стойку. Хочешь присоединиться? Вдвоём проще заметить, когда она переносит вес."),
    _("У нас дома в роду Фоксблейд молитву Свету учили раньше, чем держать меч. Я до сих пор шепчу её, пока перевязываю чужие раны. Некоторым помогает просто слышать рядом чей-то голос."),
    _("Сегодня меня попросили благословить целый отряд. Я сначала спросила, взяли ли они перевязь и воду. Помочь можно многими способами, Найра."),
)

define aurelia_night_lines = (
    _("Угадаешь, сколько раз за день меня попросили быть примером? Не считай. Я лучше посмотрю, как ты пытаешься подобрать приличный ответ."),
    _("Скажи, Найра, если никто не узнает, ты всё равно сделаешь то, что от тебя ждут? Можешь не отвечать. Пауза мне уже нравится."),
    _("Мне предложили провести ещё одно торжественное благословение. Днём я наверняка соглашусь. Сейчас я бы взяла Foxblade и ушла встречать рассвет за воротами."),
)

init python:
    def aurelia_dark_aspect():
        hour = game_calendar["hour"]
        return hour >= calendar_period_start_hours["evening"] or hour < calendar_period_start_hours["morning"]

label aurelia_day_talk:
    if not day_02_aurelia_met:
        day_02_aurelia "Ты Найра, верно? Я Аурелия Фоксблейд. Просто Аурелия, если мы не на уроке." id aurelia_lounge_intro
        nyra "Приятно познакомиться. Ты часто здесь бываешь?" id aurelia_lounge_intro_nyra
        $ character_change_friendship("aurelia", "talk", 15)
        $ day_02_aurelia_met = True
        day_02_aurelia "По будням я прихожу сюда после занятий. Здесь тихо, и можно перечитать записи, пока они ещё понятны." id aurelia_lounge_schedule
        nyra "Хорошее место. Я тоже буду заглядывать." id aurelia_lounge_reply
        return

    $ character_change_friendship("aurelia", "talk", 5)
    if aurelia_night_seen and not aurelia_day_followup_seen:
        nyra "Когда мы виделись в темноте, ты говорила совсем иначе."
        day_02_aurelia "Академия даёт мне возможность понять, что со мной происходит. Дома от меня ждали, что я просто возьму себя в руки."
        day_02_aurelia "Если я перестану справляться с собой, люди могут перестать доверять мне и в том, в чём я действительно умею им помочь. Вот чего я боюсь."
        nyra "Если захочешь рассказать больше, я выслушаю."
        $ aurelia_day_followup_seen = True
    else:
        $ aurelia_line = aurelia_day_lines[aurelia_day_talk_count % len(aurelia_day_lines)]
        day_02_aurelia "[aurelia_line!t]"
        $ aurelia_day_talk_count += 1
    return

label aurelia_night_talk:
    if not day_02_aurelia_met:
        $ character_change_friendship("aurelia", "night_talk", 15)
        $ day_02_aurelia_met = True
        day_02_aurelia "Аурелия Фоксблейд. Если кто-нибудь прибавит «Святая», приходи переспросить утром. Я сейчас не в настроении носить титулы."
    else:
        $ character_change_friendship("aurelia", "night_talk", 5)

    if not aurelia_night_seen:
        "Аурелия расстегнула ворот белого плаща и посмотрела на Найру с откровенным любопытством."
        day_02_aurelia "Подойди. Хочу услышать, чего ты хочешь, когда тебе не нужно отвечать правильно."
        nyra "Ты и со всеми после заката так разговариваешь?"
        day_02_aurelia "Кто-то краснеет, кто-то злится. А ты задала вопрос. Мне уже интересно, каким будет следующий."
        $ aurelia_night_seen = True
    else:
        $ aurelia_line = aurelia_night_lines[aurelia_night_talk_count % len(aurelia_night_lines)]
        day_02_aurelia "[aurelia_line!t]"
        $ aurelia_night_talk_count += 1
    return
