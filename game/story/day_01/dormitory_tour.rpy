# Жилая зона
label day_01_dormitory_living_area:
    $ exit_scene_sprites()
    scene day01_bg_dormitory_05_corridor
    show screen hud(story_mode=True, location_title=location_database["dormitory_5_corridor"]["name"])
    with dissolve
    show day01_nyra_sprite neutral at nyra_enter_courtyard
    show day01_momo_sprite neutral at day01_partner_enter
    $ renpy.pause(1.25, hard=True)
    show day01_momo_sprite presenting
    day01_momo "Итак! Это наша жилая зона."
    day01_momo "Здесь находятся комнаты студентов."
    show day01_nyra_sprite looking_left
    nyra "Здесь действительно очень тихо."
    day01_momo "Ага. Многие комнаты пока пустуют."
    nyra "А сколько здесь вообще жильцов?"
    day01_momo "Немного. Некоторые часто пропадают на заданиях, другие почти всё время проводят в академии."
    nyra "Значит, здесь можно спокойно спать?"
    show day01_momo_sprite smile
    day01_momo "Конечно!"
    show day01_momo_sprite thinking
    day01_momo "Если не считать одного маленького исключения."
    show day01_nyra_sprite worried
    nyra "Какого?"
    show day01_momo_sprite happy
    day01_momo "Иногда я пою."
    nyra "Хорошо поёшь?"
    show day01_momo_sprite proud
    day01_momo "Мне нравится!"
    show day01_nyra_sprite deadpan
    nyra "Это не ответ."
    show day01_momo_sprite giggling
    day01_momo "Хи-хи!"
    show day01_momo_sprite pointing
    day01_momo "А здесь моя комната!"
    day01_momo "Если тебе что-нибудь понадобится, можешь постучать."
    show day01_nyra_sprite smile
    nyra "Даже если это будет поздно вечером?"
    day01_momo "Конечно!"
    day01_momo "Только если я сплю, придётся постучать громче."
    nyra "А если очень громко?"
    day01_momo "Тогда я испугаюсь, что началось вторжение монстров."
    nyra "Запомню."
    day01_momo "Твоя комната тоже здесь. Но её оставим напоследок!"
    show day01_nyra_sprite curious
    nyra "Почему?"
    show day01_momo_sprite happy
    day01_momo "Потому что самое интересное всегда оставляют на десерт!"

    jump day_01_dormitory_lounge

# Зона отдыха
label day_01_dormitory_lounge:
    $ exit_scene_sprites()
    scene day01_bg_dormitory_05_lounge
    show screen hud(story_mode=True, location_title=location_database["dormitory_5_lounge"]["name"])
    with dissolve
    show day01_nyra_sprite neutral at nyra_enter_courtyard
    show day01_momo_sprite neutral at day01_partner_enter
    $ renpy.pause(1.25, hard=True)
    show day01_momo_sprite presenting
    day01_momo "Та-да-а-ам!"
    day01_momo "Наша зона отдыха!"
    show day01_nyra_sprite surprised
    nyra "Ого! Здесь довольно уютно."
    day01_momo "Здесь мы можем отдыхать после занятий, смотреть телевизор, читать книги и играть в разные игры."
    show day01_nyra_sprite curious
    nyra "А настольные игры есть?"
    day01_momo "Конечно!"
    show day01_momo_sprite confident
    day01_momo "Но предупреждаю: я очень сильный противник."
    show day01_nyra_sprite confident
    nyra "Ха! Не недооценивай меня."
    show day01_momo_sprite proud
    day01_momo "В прошлый раз я победила три раза подряд!"
    nyra "Во что играли?"
    day01_momo "В камень, ножницы, бумагу."
    show day01_nyra_sprite deadpan
    nyra "Грозный противник."
    day01_momo "Именно!"
    show day01_nyra_sprite curious
    nyra "А диван удобный?"
    day01_momo "Очень!"
    day01_momo "Однажды я уснула на нём вечером и проснулась только утром."
    nyra "И никто тебя не разбудил?"
    day01_momo "Меня накрыли одеялом."
    show day01_nyra_sprite smile
    nyra "Как мило."
    day01_momo "Поэтому, если увидишь меня спящей на диване, знай: это не чрезвычайная ситуация."
    nyra "Хорошо."
    show day01_momo_sprite thinking
    day01_momo "Хотя если рядом лежит пустая тарелка из-под печенья..."
    nyra "Да?"
    show day01_momo_sprite happy
    day01_momo "Значит, вечер удался!"
    show day01_momo_sprite curious
    day01_momo "А чем ты обычно занимаешься в свободное время?"

    menu:
        "Смотреть фильмы и сериалы.":
            $ register_story_choice("day01_free_time_preference", "A", sociability=1, laziness=1)
            nyra "Смотреть фильмы и сериалы."
            day01_momo "Тогда обязательно устроим совместный вечер кино! Я принесу попкорн!"
        "Играть в игры.":
            $ register_story_choice("day01_free_time_preference", "B", sociability=1, confidence=1)
            nyra "Играть в игры."
            day01_momo "Отлично! Наконец-то у меня появился новый соперник!"
        "Читать книги.":
            $ register_story_choice("day01_free_time_preference", "C", curiosity=2)
            nyra "Читать книги."
            day01_momo "Тогда тебе здесь понравится! У нас есть несколько книжных полок."
        "Спать. Много спать.":
            $ register_story_choice("day01_free_time_preference", "D", laziness=2, humor=1)
            nyra "Спать. Много спать."
            day01_momo "О-о-о! Мы уже понимаем друг друга без слов!"
            nyra "Наконец-то родственная душа."
    day01_momo "Ладно! Следующая остановка — самое важное место во всём общежитии!"
    show day01_nyra_sprite curious
    nyra "Библиотека?"
    day01_momo "Нет!"
    nyra "Тренировочный зал?"
    day01_momo "Нет!"
    nyra "Секретное хранилище сокровищ?"
    day01_momo "Почти!"
    show day01_momo_sprite celebrating
    day01_momo "КУХНЯ!"

    jump day_01_dormitory_kitchen

# Кухня
label day_01_dormitory_kitchen:
    $ exit_scene_sprites()
    scene day01_bg_dormitory_05_kitchen
    show screen hud(story_mode=True, location_title=location_database["dormitory_5_kitchen"]["name"])
    with dissolve
    show day01_nyra_sprite neutral at nyra_enter_courtyard
    show day01_momo_sprite neutral at day01_partner_enter
    $ renpy.pause(1.25, hard=True)
    show day01_momo_sprite presenting
    day01_momo "Добро пожаловать в сердце нашего общежития!"
    show day01_nyra_sprite happy
    nyra "О! Здесь даже пахнет чем-то вкусным."
    day01_momo "Это моя любимая локация."
    nyra "Почему я не удивлена?"
    show day01_momo_sprite explaining
    day01_momo "Здесь есть холодильник, плита, духовка, чайник и всё необходимое для приготовления еды."
    day01_momo "Каждый может готовить самостоятельно."
    show day01_nyra_sprite curious
    nyra "А ты умеешь готовить?"
    show day01_momo_sprite proud
    day01_momo "Конечно!"
    nyra "И что лучше всего?"
    day01_momo "Чай."
    nyra "Чай?"
    day01_momo "Да!"
    day01_momo "Иногда даже с сахаром!"
    show day01_nyra_sprite deadpan
    nyra "Впечатляющее кулинарное мастерство."
    day01_momo "Но я ещё умею делать бутерброды!"
    nyra "Тогда мы точно не умрём с голоду."
    day01_momo "А ты умеешь готовить?"

    menu:
        "Да, я довольно хорошо готовлю.":
            $ register_story_choice("day01_cooking_preference", "A", confidence=1, responsibility=1)
            nyra "Да, я довольно хорошо готовлю."
            day01_momo "Правда?! Всё, я официально хочу с тобой дружить ещё сильнее!"
        "Знаю несколько простых рецептов.":
            $ register_story_choice("day01_cooking_preference", "B", sincerity=1, responsibility=1)
            nyra "Знаю несколько простых рецептов."
            day01_momo "Отлично! Значит, сможем учиться готовить вместе."
        "Моя специализация — уничтожение еды, а не её приготовление.":
            $ register_story_choice("day01_cooking_preference", "C", humor=2, laziness=1)
            nyra "Моя специализация — уничтожение еды, а не её приготовление."
            day01_momo "У нас одинаковая специализация!"
            nyra "Опасный союз."
    show day01_momo_sprite pointing
    day01_momo "Здесь есть одно очень важное правило."
    show day01_nyra_sprite serious
    nyra "Какое?"
    day01_momo "Если на еде написано чужое имя, её нельзя брать."
    nyra "Логично."
    day01_momo "Даже если это очень вкусный торт."
    nyra "Хорошо."
    day01_momo "Даже если он смотрит на тебя."
    show day01_nyra_sprite confused
    nyra "Торт не может смотреть."
    day01_momo "Ты просто никогда не встречала действительно вкусный торт."
    show day01_nyra_sprite laughing
    nyra "Ха-ха-ха!"
    show day01_momo_sprite holding_cookie
    day01_momo "О! Кстати, хочешь печенье?"
    show day01_nyra_sprite surprised
    nyra "Сейчас?"
    show day01_momo_sprite offering_cookie
    day01_momo "Конечно!"
    show day01_nyra_sprite grateful
    nyra "Спасибо!"
    day01_momo "Это приветственный подарок!"
    show day01_nyra_sprite happy
    nyra "М-м-м... Вкусно!"
    day01_momo "Видишь? Уже не зря приехала в нашу академию!"
    nyra "Определённо."

    jump day_01_dormitory_bathroom

# Бытовая зона
label day_01_dormitory_bathroom:
    $ exit_scene_sprites()
    scene day01_bg_dormitory_05_bathroom
    show screen hud(story_mode=True, location_title=location_database["dormitory_5_bathroom"]["name"])
    with dissolve
    show day01_nyra_sprite neutral at nyra_enter_courtyard
    show day01_momo_sprite neutral at day01_partner_enter
    $ renpy.pause(1.25, hard=True)
    show day01_momo_sprite explaining
    day01_momo "Здесь находятся туалеты и душевые."
    show day01_nyra_sprite relieved
    nyra "Отлично. После сегодняшней дороги мне точно понадобится душ."
    day01_momo "Горячая вода есть круглосуточно."
    show day01_nyra_sprite happy
    nyra "С каждым твоим словом это общежитие нравится мне всё больше."
    $ exit_scene_sprites()
    scene day01_bg_dormitory_05_laundry
    show screen hud(story_mode=True, location_title=location_database["dormitory_5_laundry"]["name"])
    with dissolve
    show day01_nyra_sprite neutral at nyra_enter_courtyard
    show day01_momo_sprite neutral at day01_partner_enter
    $ renpy.pause(1.25, hard=True)
    show day01_momo_sprite pointing
    day01_momo "А чуть дальше находится прачечная."
    day01_momo "Там можно стирать одежду."
    nyra "Удобно."
    day01_momo "Только не смешивай белые вещи с цветными."
    show day01_nyra_sprite curious
    nyra "Говоришь по собственному опыту?"
    show day01_momo_sprite awkward
    day01_momo "Возможно..."
    nyra "И что случилось?"
    day01_momo "У меня было красивое белое полотенце."
    nyra "Было?"
    show day01_momo_sprite smile
    day01_momo "Теперь у меня красивое розовое полотенце."
    show day01_nyra_sprite laughing
    nyra "Ха-ха-ха!"
    day01_momo "Я решила, что так даже лучше!"
    nyra "Умеешь находить положительные стороны."
    day01_momo "Конечно! Зачем расстраиваться из-за того, что уже случилось?"
    show day01_nyra_sprite smile
    nyra "Мне нравится твой подход."

    jump day_01_momo_friendship

# Первая подруга
label day_01_momo_friendship:
    $ exit_scene_sprites()
    scene day01_bg_dormitory_05_corridor
    show screen hud(story_mode=True, location_title=location_database["dormitory_5_corridor"]["name"])
    with dissolve
    show day01_nyra_sprite neutral at nyra_enter_courtyard
    show day01_momo_sprite neutral at day01_partner_enter
    $ renpy.pause(1.25, hard=True)
    show day01_momo_sprite happy
    day01_momo "Ну вот! Теперь ты знаешь практически всё наше общежитие."
    show day01_nyra_sprite grateful
    nyra "Спасибо тебе, Момо."
    nyra "Если бы не ты, я бы наверняка ещё долго здесь бродила."
    day01_momo "Не за что!"
    show day01_nyra_sprite smile
    nyra "Ты очень дружелюбная."
    show day01_momo_sprite curious
    day01_momo "Правда?"
    nyra "Да. Мы знакомы совсем недолго, а мне уже кажется, будто мы давно дружим."
    show day01_momo_sprite surprised
    day01_momo "О-о-о..."
    show day01_momo_sprite affectionate
    day01_momo "Как мило!"
    show day01_nyra_sprite blushing
    nyra "Ну... я просто сказала правду."
    day01_momo "Знаешь, я тоже так думаю!"
    day01_momo "Давай дружить?"
    show day01_nyra_sprite happy
    nyra "С удовольствием!"
    show day01_momo_sprite celebrating
    day01_momo "УРА! У меня новая подруга!"
    show day01_nyra_sprite laughing
    nyra "Ха-ха! Ты неисправима."
    show day01_momo_sprite holding_phone
    day01_momo "Подожди! Доставай телефон!"
    show day01_nyra_sprite confused
    nyra "Зачем?"
    show day01_momo_sprite showing_phone
    day01_momo "Обменяемся контактами!"
    day01_momo "Теперь, если тебе станет скучно, можешь написать мне."
    day01_momo "Или если захочешь поесть."
    day01_momo "Или если захочешь посмотреть фильм."
    day01_momo "Или если увидишь что-нибудь милое."
    day01_momo "Или если..."
    show day01_nyra_sprite smile
    nyra "Момо."
    day01_momo "Да?"
    nyra "Я поняла."
    show day01_momo_sprite giggling
    day01_momo "Хи-хи!"
    $ player_contacts["momo"] = {
        "name": "Момо",
        "residence": "Общежитие №5",
        "status": "подруга",
        "friendship": 40,
        "description": "Очень дружелюбная и общительная девушка. Первая подруга Найры в академии.",
        }
    $ renpy.notify("Новый контакт: Момо")
    show day01_momo_sprite happy
    day01_momo "Всё! Теперь ты от меня так просто не избавишься!"
    show day01_nyra_sprite teasing
    nyra "Это угроза?"
    show day01_momo_sprite confident
    day01_momo "Это обещание!"
    show day01_nyra_sprite happy
    nyra "Тогда договорились."

    jump day_01_nyra_room
