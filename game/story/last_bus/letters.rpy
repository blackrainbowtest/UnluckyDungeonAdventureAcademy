label field_patrol:
    if web_stage!="done" or world_state["current_location"]!="academy_guild":
        jump academy_location
    window hide
    call screen patrol_board
    $ patrol_npc = _return
    window auto
    if patrol_npc=="letter" and len(patrol_letters)>=3 and not patrol_reunion:
        jump patrol_letter
    if patrol_npc not in field_routes:
        jump academy_location
    if not 6<=game_calendar["hour"]<22:
        liriel "После десяти я могу выпустить только чайник из рук. Приходи с шести утра."
        jump academy_location
    if not energy_spend(1):
        nyra "На вылазку нужна хотя бы одна единица энергии."
        jump academy_location
    $ patrol_enemies = patrol_pack(patrol_npc)
    $ squad_begin_expedition()
    $ exit_scene_sprites()
    call dungeon_combat(patrol_enemies[0],difficulty=2,support=patrol_enemies[1:],background_kind=field_routes[patrol_npc][4],roster=bus_party())
    $ patrol_success = _return=="victory"
    $ calendar_advance_hour()
    $ outings_since_shower += 1
    scene expression location_backdrop("images/locations/academy_guild.webp",_("Гильдия"))
    if not patrol_success:
        if player["hp"]<1:
            $ change_player_hp(1-player["hp"])
        liriel "Зачёркиваю время выхода. Имена оставлю. Место за вами."
        jump academy_location
    $ patrol_result = patrol_award(patrol_npc,patrol_enemies)
    "[patrol_result]"
    if patrol_wins[patrol_npc]==1:
        $ nyra_meet_character(patrol_npc)
        call expression "patrol_first_"+patrol_npc
        $ patrol_choices[patrol_npc] = _return
        $ character_change_friendship(patrol_npc,"first_letter",2)
    elif patrol_wins[patrol_npc]==2:
        "Под дверью гильдии лежит записка."
        if patrol_npc=="momo":
            "«Сегодня за столом было семеро. Одного пришлось кормить прямо на полу. И у него, оказывается, аллергия на ключи»."
        elif patrol_npc=="aurelia":
            "«Утром нашла ответ. Велели передать тебе спасибо». Ниже, другими чернилами, приписано «Я и сама могу передать. Спасибо»."
        elif patrol_npc=="ironclad":
            "К бумаге прибит клочок старой афиши. «Первая выставка молодых мастеров. Временно перенесена под открытое небо»."
        elif patrol_npc=="morvel":
            "«Опыт № 17. Проклятие работает безукоризненно. Срочно требуется новая подушка»."
        else:
            "«В архиве по-прежнему темно. Если услышишь, как кто-то ругается на пятом стеллаже, подай ему очки. Л.»"
    elif patrol_wins[patrol_npc]==3:
        call expression "patrol_last_"+patrol_npc
        $ patrol_letters[patrol_npc] = True
        $ character_change_friendship(patrol_npc,"last_letter",4)
        if len(patrol_letters)==3:
            nyra "У всех трёх билетов одинаково надорван угол. Пора вскрыть большой конверт в «Личных делах»."
    jump academy_location

label patrol_first_momo:
    show momo worried at partner_position
    momo "Если мимик опять спросит, кто съел второй бутерброд, скажи, что я. Он уже третий день хранит его для меня."
    nyra "А кто съел первый?"
    momo "Тоже я. Умеешь хранить страшные тайны?"
    "Момо снимает синюю заколку. На внутренней стороне иголкой нацарапаны две короткие палочки."
    momo "Мы с сестрой так стучали. Два раза — это я. Один — взрослые. А тут я в первый вечер накрыла на шестерых и целый час слушала, как соседки ходят мимо."
    menu:
        "Дважды стукнуть по столу":
            momo "Да! Так и надо. Только подожди, я сперва открою."
            return "knock"
        "А ты сама к ним стучала?":
            momo "Нет. Я думала, что если меня не позовут, всегда можно сказать, что я и не собиралась."
            return "ask"

label patrol_last_momo:
    show momo worried at partner_position
    if patrol_choices["momo"]=="knock":
        "Из кладовой доносится два стука. Найра отвечает. Мимик приоткрывает крышку ровно на ширину бутерброда."
        momo "Теперь он наш. Не спорь. Он знает пароль."
    else:
        momo "Я постучалась напротив. Представляешь, они решили, что у меня каждый вечер гости. Из-за шести чашек на сушилке!"
    momo "Сестра перед отъездом сунула мне в волосы эту заколку. Сказала, что я вечно прячу лицо, когда хочу с кем-то подружиться."
    nyra "А когда мы встретились?"
    momo "Тогда я заколола обе стороны. На всякий случай."
    "Вместе с заколкой Момо хранила уголок билета. На нём нарисованы две кружки."
    return

label patrol_first_aurelia:
    show aurelia listening at partner_position
    aurelia "В часовне остались мои старые прописи. Не смейся. Фоксблейд полагается уметь подписать приказ даже со сломанной рукой."
    nyra "Тут два почерка. Один просит прощения. Другой на полях пишет «За что?»"
    aurelia "Я уже три раза вырывала эту страницу. Утром она снова подшита. Криво."
    menu:
        "Ответить на полях":
            nyra "«Хороший вопрос». Вот. Теперь нас трое."
            return "ink"
        "Принести иголку и научить её шить":
            aurelia "У меня как раз есть лишний напёрсток. Никогда не думала, что понадобится второй."
            return "thread"

label patrol_last_aurelia:
    show aurelia warm_smile at partner_position
    if patrol_choices["aurelia"]=="ink":
        aurelia "Прочти ответ. «Спасибо, что хоть кто-то здесь умеет слушать». Нахалка. Я ей оставила полстраницы."
    else:
        "На корешке тетради два ровных шва. Один белый, другой чёрный."
        aurelia "Она переделала и мой. Сказала, что я слишком туго тяну нить. Вообще-то она права."
    aurelia "В детстве я расписалась за целую палату раненых. Чтобы меня пустили внутрь. За подделку пришлось неделю переписывать молитвы."
    nyra "А ты снова пошла бы?"
    aurelia "Мы обе пошли бы."
    "Вместо закладки в тетради билет. На нём две подписи одной фамилией."
    return

label patrol_first_ironclad:
    show ironclad neutral at partner_position
    ironclad "Возьми Roofbreaker. Только не за самый конец. Всё, хватит. Отдай."
    nyra "Я даже не замахнулась!"
    ironclad "Вот поэтому и отдай. Видишь вмятину на бойке? Отец в день моей первой выставки принёс табуретку и попросил забить гвоздь."
    nyra "И ты снесла табуретку?"
    ironclad "Мастерскую. Частично."
    menu:
        "А гвоздь?":
            ironclad "Согнулся. Жив до сих пор, зараза."
            return "nail"
        "Что сказал отец?":
            ironclad "Попросил подержать лестницу. Это было хуже всего."
            return "father"

label patrol_last_ironclad:
    show ironclad neutral at partner_position
    if patrol_choices["ironclad"]=="nail":
        "Айронклад вытаскивает из кармана кривой гвоздь. На конце поблёскивает крохотная золотая шляпка."
    else:
        ironclad "Я наконец спросила отца, почему он тогда промолчал. Оказывается, он смеялся. Боялся свалиться с лестницы."
    ironclad "Он на той табуретке потом лет десять сапоги надевал. А я всё ждала, когда про мой молот напишут в учебнике."
    nyra "А можно я тоже кое о чём попрошу?"
    ironclad "Дай угадаю. У книжной полки дверца провисла?"
    nyra "Откуда ты…"
    ironclad "Да я её уже починила. За петлёй вот что было."
    "Билет пробит согнутым гвоздём. Отверстие в форме полумесяца."
    return

label patrol_first_morvel:
    show morvel neutral at partner_position
    morvel "Не трогай печать. Сначала понюхай пробку."
    nyra "Мята. Дым. И… мокрая кошка?"
    morvel "Главный рецензент моих работ. Когда я начинала, в деревне от ведьмы принимали только яд для мышей. Лекарство от кашля приходилось продавать под чужим именем."
    nyra "А почему лапа на каждом флаконе?"
    menu:
        "Это подпись соавтора?":
            morvel "По договору ему принадлежит треть всей рыбы и половина подоконника."
            return "author"
        "Чтобы дети не боялись?":
            morvel "Дети никогда меня не боялись. Это их родителям приходилось придумывать сказки."
            return "kids"

label patrol_last_morvel:
    show morvel neutral at partner_position
    morvel "Однажды в саду я прокляла вора. Велела ему каждую ночь возвращать украденное мне на подушку."
    nyra "Сколько мышей?"
    morvel "Семнадцать. На восемнадцатую ночь он принёс девочку. За рукав. Она задыхалась."
    if patrol_choices["morvel"]=="author":
        morvel "Вот тогда я и взяла его в соавторы. Он первый понял, кому нужно лекарство."
    else:
        morvel "Её отец утром пришёл с вилами. Перекопал мне весь огород. Не знал, как ещё извиниться."
    "Морвель достаёт из бархатного мешочка билет со следом маленькой лапы."
    morvel "Он спал на этом клочке бумаги до самой старости. Не смей говорить, что это просто бумага."
    return

label patrol_first_liriel:
    show liriel greeting at partner_position
    liriel "Давай сыграем. Сколько человек в отряде, если на выходе в журнале пять подписей, на входе четыре?"
    nyra "Где пятый?"
    liriel "Правильный ответ. Мне понадобилось полгода, чтобы научиться задавать этот вопрос."
    "На стол ложится её первый журнал. Против пяти фамилий аккуратно выведено «Потери допустимы»."
    menu:
        "Кто это написал?":
            liriel "Я. Под диктовку. Почерк красивый, да?"
            return "name"
        "Перелистнуть страницу":
            "На обороте пять раз написано одно слово. «Проверить»."
            return "back"

label patrol_last_liriel:
    show liriel greeting at partner_position
    if patrol_choices["liriel"]=="name":
        liriel "Я до сих пор пишу медленно. Сначала читаю про себя, что мне диктуют."
    else:
        liriel "На шестой раз я взяла фонарь и пошла проверять сама."
    liriel "Он сидел на ступеньках архива. Сломал очки и не мог найти выход. А я уже приготовила письмо его матери."
    nyra "Тот самый архив, в котором я сегодня промочила сапоги?"
    liriel "Угу. Сейчас он там заведующий. И всё ещё отказывается тратиться на указатели."
    "Из конверта выпадает обрывок билета. На нём столбик имён. Под последним мелко приписано «А ты?»."
    return

label patrol_letter:
    $ patrol_reunion = True
    show liriel greeting at partner_position
    "У обрывков разные даты, пробитые одним и тем же полумесяцем. На обороте большого конверта — правила старого автобусного маршрута."
    liriel "Кондуктор всегда оставлял одно место пустым. Для того, кто вернётся за отставшим."
    nyra "А если все уже в салоне?"
    liriel "Тогда садился сам."
    if bus_day<=14:
        "Найра обводит пальцем последнюю строчку. В списке пассажиров имени кондуктора нет."
        nyra "Когда будем считать, напомни мне заглянуть за дверь."
    else:
        nyra "Так вот почему он не мог закончить перекличку…"
    if "momo" in patrol_letters:
        "Два коротких стука. Момо просовывает в дверь голову."
        momo "Там за столом одно место осталось. Я его для тебя берегу."
    $ bus_loot.extend(["mana_potion","health_potion"])
    $ bus_collect()
    "В конверте два талона на зелья. Лириэль сразу меняет их на зелья маны и здоровья."
    jump academy_location
