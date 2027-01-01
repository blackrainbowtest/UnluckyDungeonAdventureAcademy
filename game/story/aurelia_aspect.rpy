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

label aurelia_day_talk:
    if not day_02_aurelia_met:
        aurelia "Ты Найра, верно? Я Аурелия Фоксблейд. Просто Аурелия, если мы не на уроке." id aurelia_lounge_intro
        nyra "Приятно познакомиться. Ты часто здесь бываешь?" id aurelia_lounge_intro_nyra
        $ character_change_friendship("aurelia", "talk", 15)
        $ day_02_aurelia_met = True
        aurelia "По будням я прихожу сюда после занятий. Здесь тихо, и можно перечитать записи, пока они ещё понятны." id aurelia_lounge_schedule
        nyra "Хорошее место. Я тоже буду заглядывать." id aurelia_lounge_reply
        return

    $ character_change_friendship("aurelia", "talk", 5)
    if aurelia_night_seen and not aurelia_day_followup_seen:
        nyra "Когда мы виделись в темноте, ты говорила совсем иначе."
        aurelia "Академия даёт мне возможность понять, что со мной происходит. Дома от меня ждали, что я просто возьму себя в руки." id aurelia_day_talk_1edf34ed
        aurelia "Если я перестану справляться с собой, люди могут перестать доверять мне и в том, в чём я действительно умею им помочь. Вот чего я боюсь." id aurelia_day_talk_031895c5
        nyra "Если захочешь рассказать больше, я выслушаю."
        $ aurelia_day_followup_seen = True
    else:
        call aurelia_holy_topics from aurelia_after_holy_topics
        $ aurelia_day_talk_count += 1
    return

label aurelia_night_talk:
    if not day_02_aurelia_met:
        $ character_change_friendship("aurelia", "night_talk", 15)
        $ day_02_aurelia_met = True
        aurelia "Аурелия Фоксблейд. Если кто-нибудь прибавит «Святая», приходи переспросить утром. Я сейчас не в настроении носить титулы." id aurelia_night_talk_321f10f0
    else:
        $ character_change_friendship("aurelia", "night_talk", 5)

    if not aurelia_night_seen:
        "Аурелия расстегнула ворот белого плаща и посмотрела на Найру с откровенным любопытством."
        aurelia "Подойди. Хочу услышать, чего ты хочешь, когда тебе не нужно отвечать правильно." id aurelia_night_talk_427d06df
        nyra "Ты и со всеми после заката так разговариваешь?"
        aurelia "Кто-то краснеет, кто-то злится. А ты задала вопрос. Мне уже интересно, каким будет следующий." id aurelia_night_talk_f688298d
        $ aurelia_night_seen = True
    else:
        if aurelia_night_talk_count % 2:
            $ aurelia_line = after_cycle("aurelia_night", aurelia_night_lines)
            aurelia "[aurelia_line!t]"
        else:
            $ evening_exchange = after_cycle("aurelia_evening", aurelia_evening_exchanges)
            aurelia "[evening_exchange[0]!t]"
            nyra "[evening_exchange[1]!t]"
            aurelia "[evening_exchange[2]!t]"
        $ aurelia_night_talk_count += 1
    return
