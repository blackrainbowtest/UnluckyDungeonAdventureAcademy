default lirissa_letter_stage = 0
default lirissa_partner = False
default lirissa_retort = False
default lirissa_signature = False

label lirissa_letter:
    if lirissa_letter_stage == 0:
        show lirissa thinking
        "Из классного журнала торчит синий конверт. На нём семь сургучных печатей и крошечный отпечаток лапы." id lirissa_mail_1
        nyra "Это чья лапка?" id lirissa_mail_2
        show lirissa neutral
        lirissa "Моя. Мне было девять. И да, я уже тогда писала разборчивее тебя." id lirissa_mail_3
        nyra "Вы видели мой почерк один раз!" id lirissa_mail_4
        show lirissa laughing
        lirissa "Я до сих пор не знаю, что ты сдала. Конспект или заклинание для вызова курицы." id lirissa_mail_5
        if magic_type("nyra") == "ice":
            show lirissa smile
            lirissa "Впрочем, ты маг льда. У тебя хотя бы есть шанс заморозить чернила, пока они не разбежались." id lirissa_mail_6
        else:
            show lirissa neutral
            lirissa "Я ненавижу всех магов, кроме ледяных. Тебе полагается знать это до того, как ты попросишь рекомендацию." id lirissa_mail_7
        menu:
            "А вы уверены, что это не рецепт курицы?":
                $ lirissa_retort = True
                show lirissa thinking
                lirissa "Тогда я зря поставила тебе два. Курица получилась." id lirissa_mail_8
                nyra "Вы всё-таки прочитали!" id lirissa_mail_9
                show lirissa embarrassed
                lirissa "Она три дня жила в шкафу. Закроем тему." id lirissa_mail_10
            "Почему на конверте семь печатей?":
                show lirissa worried
                lirissa "Потому что восьмую мне так и не дали поставить." id lirissa_mail_11
        show lirissa worried
        lirissa "Мама принесла это письмо с переправы. Утром я попросила её бросить работу. Вечером она велела мне научиться читать печати." id lirissa_mail_12
        lirissa "Подержишь завтра… Нет. Когда будет минутка, зайди ещё. Мне нужны две свободные руки. И желательно твои глаза." id lirissa_mail_13
        $ lirissa_letter_stage = 1
    elif lirissa_letter_stage == 1:
        show lirissa ice
        "Лирисса зажала конверт между двумя пластинками льда. Внутри проступили тонкие чёрные линии." id lirissa_mail_14
        lirissa "Вот наша река. Вот почтовая тропа. А эти семь красавцев — маги, принимавшие зимнюю переправу." id lirissa_mail_15
        nyra "Почему все печати на одном берегу?" id lirissa_mail_16
        show lirissa angry
        lirissa "Потому что ни один из семерых не перешёл реку! Каждый проверил своё заклинание с крыльца. А потом отправили маму с мешком писем." id lirissa_mail_17
        show lirissa worried
        lirissa "Лёд выдержал. Подвёл свет. Фонари отражались в полынье, и в метель казалось, что дорога идёт прямо." id lirissa_mail_18
        lirissa "Мама вернулась босиком. Сапоги остались подо льдом. Я всю ночь грела ей пальцы под мышками." id lirissa_mail_19
        nyra "А кто проверял лёд?" id lirissa_mail_20
        show lirissa neutral
        lirissa "Мой учитель. Он единственный дошёл до другого берега." id lirissa_mail_21
        menu:
            "Значит, он видел фонари. Где его подпись?":
                $ lirissa_signature = True
                show lirissa angry
                lirissa "Он вытащил мою мать из воды. Осторожнее, Найра." id lirissa_mail_22
                nyra "Я спросила, где он расписался." id lirissa_mail_23
            "Давайте посветим сбоку. Как вы учили.":
                show lirissa light
                lirissa "Ниже. Ещё ниже. Вот так. Видишь вмятину под моей лапой?" id lirissa_mail_24
        show lirissa thinking
        "Под детским отпечатком проступает восьмая печать. Рядом нацарапано одно слово." id lirissa_mail_25
        nyra "«Временно»." id lirissa_mail_26
        show lirissa worried
        lirissa "Оставь письмо мне. Я хочу кое-что сверить с журналом." id lirissa_mail_27
        $ lirissa_letter_stage = 2
    elif lirissa_letter_stage == 2:
        show lirissa thinking
        lirissa "Временную переправу разрешалось открыть на один час. Учитель расписался в полдень. Мама вышла в четыре." id lirissa_mail_28
        if lirissa_signature:
            show lirissa embarrassed
            lirissa "Ты задала правильный вопрос. А я на тебя рявкнула. Прости." id lirissa_mail_29
        else:
            show lirissa smile
            lirissa "Я сорок раз смотрела сквозь этот лёд. Ты первая додумалась посветить сбоку." id lirissa_mail_30
        nyra "Что он написал в журнале?" id lirissa_mail_31
        show lirissa worried
        lirissa "«Забыл снять фонари». Три слова. Я столько лет придумывала ему оправдания, а он даже не пытался." id lirissa_mail_32
        show lirissa light
        lirissa "С тех пор как я стала хранительницей, каждое полнолуние хожу вдоль защитного круга. Туда и обратно. В темноте и с огнём." id lirissa_mail_33
        nyra "А кто проверяет за вами?" id lirissa_mail_34
        show lirissa thinking
        "Лирисса молча разворачивает журнал к Найре. В графе «Второй обход» пусто." id lirissa_mail_35
        menu:
            "Вписать своё имя и пройти круг вместе":
                $ lirissa_partner = True
                show lirissa smile
                lirissa "Завтра начнём с северного окна. Надень тёплые носки. Я серьёзно, у меня есть запасные." id lirissa_mail_36
            "Предложить дежурство для всех восьми школ":
                show lirissa angry
                lirissa "Семь магов у меня под окнами каждый месяц?! Найра, я тебе что сделала?" id lirissa_mail_37
                nyra "Вы научили меня проверять каждую печать." id lirissa_mail_38
                show lirissa smile
                lirissa "Ладно. Ты составляешь график. Первым поставь мага огня. Я хочу видеть его лицо в пять утра." id lirissa_mail_39
        show lirissa neutral
        lirissa "И да, остальных магов я по-прежнему ненавижу. Просто теперь я буду проверять ещё и своих." id lirissa_mail_40
        if lirissa_retort:
            show lirissa laughing
            lirissa "А курицу можешь забрать. Она опять в шкафу." id lirissa_mail_41
        $ lirissa_letter_stage = 3
    else:
        if lirissa_partner:
            show lirissa embarrassed
            lirissa "Забери носки со стола. Снежинки я вышивала сама. Увижу их на Момо — заморожу обеих." id lirissa_mail_42
        else:
            show lirissa laughing
            lirissa "Маг огня явился в пять утра с чайником. Кажется, он готовился к допросу. Я взяла две чашки." id lirissa_mail_43
    return
