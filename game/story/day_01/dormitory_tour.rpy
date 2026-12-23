# Жилая зона
label day_01_dormitory_living_area:
    $ exit_scene_sprites()
    scene day01_bg_dormitory_05_corridor
    show screen hud(story_mode=True, location_title=location_database["dormitory_5_corridor"]["name"])
    with dissolve
    show nyra neutral at nyra_enter_courtyard
    show momo neutral at day01_partner_enter
    $ renpy.pause(1.25, hard=True)
    show momo presenting
    momo "Здесь наши комнаты. Большинство пока пустует."
    show nyra looking_left
    nyra "Здесь действительно очень тихо."
    nyra "Значит, здесь можно спокойно спать?"
    show momo thinking
    momo "Обычно да. Иногда я пою."
    nyra "Хорошо поёшь?"
    show momo proud
    momo "Мне нравится!"
    show nyra deadpan
    nyra "Это не ответ."
    show momo pointing
    momo "А здесь моя комната!"
    momo "Если тебе что-нибудь понадобится, можешь постучать."
    show nyra smile
    nyra "Даже если это будет поздно вечером?"
    momo "Конечно. Твоя дверь дальше по коридору. Зайдём туда после кухни и прачечной."

    jump day_01_dormitory_lounge

# Зона отдыха
label day_01_dormitory_lounge:
    $ exit_scene_sprites()
    scene day01_bg_dormitory_05_lounge
    show screen hud(story_mode=True, location_title=location_database["dormitory_5_lounge"]["name"])
    with dissolve
    show nyra neutral at nyra_enter_courtyard
    show momo neutral at day01_partner_enter
    $ renpy.pause(1.25, hard=True)
    show momo presenting
    momo "А здесь отдыхаем после занятий. Книги у окна, игры под телевизором."
    show nyra curious
    nyra "А настольные игры есть?"
    show momo confident
    momo "Но предупреждаю: я очень сильный противник."
    show momo proud
    momo "В прошлый раз я победила три раза подряд!"
    nyra "Во что играли?"
    momo "В камень, ножницы, бумагу."
    show nyra deadpan
    nyra "Грозный противник."
    show nyra curious
    nyra "А диван удобный?"
    momo "Однажды я уснула на нём вечером и проснулась только утром."
    momo "Меня накрыли одеялом."
    show nyra smile
    nyra "Как мило."
    show momo curious
    momo "А чем ты обычно занимаешься в свободное время?"

    menu (keep_question=True):
        "Смотреть фильмы и сериалы.":
            $ register_story_choice("day01_free_time_preference", "A", sociability=1, laziness=1)
            nyra "Смотреть фильмы и сериалы."
            momo "Тогда обязательно устроим совместный вечер кино! Я принесу попкорн!"
        "Играть в игры.":
            $ register_story_choice("day01_free_time_preference", "B", sociability=1, confidence=1)
            nyra "Играть в игры."
            momo "Отлично! Наконец-то у меня появился новый соперник!"
        "Читать книги.":
            $ register_story_choice("day01_free_time_preference", "C", curiosity=2)
            nyra "Читать книги."
            momo "Тогда тебе здесь понравится! У нас есть несколько книжных полок."
        "Спать. Много спать.":
            $ register_story_choice("day01_free_time_preference", "D", laziness=2, humor=1)
            nyra "Спать. Много спать."
            momo "О-о-о! Мы уже понимаем друг друга без слов!"
            nyra "Наконец-то родственная душа."
    momo "Пойдём на кухню. Я там кое-что приберегла."

    jump day_01_dormitory_kitchen

# Кухня
label day_01_dormitory_kitchen:
    $ exit_scene_sprites()
    scene day01_bg_dormitory_05_kitchen
    show screen hud(story_mode=True, location_title=location_database["dormitory_5_kitchen"]["name"])
    with dissolve
    show nyra neutral at nyra_enter_courtyard
    show momo neutral at day01_partner_enter
    $ renpy.pause(1.25, hard=True)
    show momo presenting
    momo "Добро пожаловать в сердце нашего общежития!"
    show nyra happy
    nyra "О! Здесь даже пахнет чем-то вкусным."
    show momo explaining
    momo "Плита и холодильник общие. Можно готовить самой."
    show nyra curious
    nyra "А ты умеешь готовить?"
    show momo proud
    momo "Лучше всего у меня получается чай. Иногда даже с сахаром."
    show nyra deadpan
    nyra "Впечатляющее кулинарное мастерство."
    momo "А ты умеешь готовить?"

    menu (keep_question=True):
        "Да, я довольно хорошо готовлю.":
            $ register_story_choice("day01_cooking_preference", "A", confidence=1, responsibility=1)
            nyra "Да, я довольно хорошо готовлю."
            momo "Правда?! Всё, я официально хочу с тобой дружить ещё сильнее!"
        "Знаю несколько простых рецептов.":
            $ register_story_choice("day01_cooking_preference", "B", sincerity=1, responsibility=1)
            nyra "Знаю несколько простых рецептов."
            momo "Отлично! Значит, сможем учиться готовить вместе."
        "Моя специализация — уничтожение еды, а не её приготовление.":
            $ register_story_choice("day01_cooking_preference", "C", humor=2, laziness=1)
            nyra "Моя специализация — уничтожение еды, а не её приготовление."
            momo "У нас одинаковая специализация!"
            nyra "Опасный союз."
    show momo pointing
    momo "Чужие коробки в холодильнике подписаны. Даже если торт внутри очень убедительный, его оставляем хозяину."
    show momo offering_cookie
    momo "А это печенье моё. Угощайся."
    show nyra grateful
    nyra "Спасибо!"

    jump day_01_dormitory_bathroom

# Бытовая зона
label day_01_dormitory_bathroom:
    $ exit_scene_sprites()
    scene day01_bg_dormitory_05_bathroom
    show screen hud(story_mode=True, location_title=location_database["dormitory_5_bathroom"]["name"])
    with dissolve
    show nyra neutral at nyra_enter_courtyard
    show momo neutral at day01_partner_enter
    $ renpy.pause(1.25, hard=True)
    show momo explaining
    momo "Здесь находятся туалеты и душевые."
    show nyra relieved
    nyra "Отлично. После сегодняшней дороги мне точно понадобится душ."
    momo "Горячая вода есть круглосуточно."
    show nyra happy
    nyra "С каждым твоим словом это общежитие нравится мне всё больше."
    $ exit_scene_sprites()
    scene day01_bg_dormitory_05_laundry
    show screen hud(story_mode=True, location_title=location_database["dormitory_5_laundry"]["name"])
    with dissolve
    show nyra neutral at nyra_enter_courtyard
    show momo neutral at day01_partner_enter
    $ renpy.pause(1.25, hard=True)
    show momo pointing
    momo "А чуть дальше находится прачечная."
    momo "Только не смешивай белые вещи с цветными."
    show nyra curious
    nyra "Говоришь по собственному опыту?"
    show momo smile
    momo "Скажем так, у меня теперь есть розовое полотенце, хотя я ни разу не покупала розовое."
    show nyra smile
    nyra "Мне нравится твой подход."

    jump day_01_momo_friendship

# Первая подруга
label day_01_momo_friendship:
    $ exit_scene_sprites()
    scene day01_bg_dormitory_05_corridor
    show screen hud(story_mode=True, location_title=location_database["dormitory_5_corridor"]["name"])
    with dissolve
    show nyra neutral at nyra_enter_courtyard
    show momo neutral at day01_partner_enter
    $ renpy.pause(1.25, hard=True)
    show nyra grateful
    nyra "Спасибо, Момо. Я думала, в первый вечер буду знать здесь только номер своей комнаты."
    show momo affectionate
    momo "Теперь ещё мой номер будешь знать."
    show momo holding_phone
    "Момо достаёт телефон, и они обмениваются контактами."
    $ day01_add_momo_contact()
    $ renpy.notify("Новый контакт: Момо")
    show momo happy
    momo "Всё. Если соскучишься, я в двух дверях отсюда. А если не соскучишься, я всё равно напишу."
    show nyra teasing
    nyra "Это угроза?"
    show momo confident
    momo "Это обещание!"
    show nyra happy
    nyra "Тогда договорились."

    jump day_01_nyra_room
