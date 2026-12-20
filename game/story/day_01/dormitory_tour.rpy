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
    day01_momo "Здесь наши комнаты. Большинство пока пустует."
    show day01_nyra_sprite looking_left
    nyra "Здесь действительно очень тихо."
    nyra "Значит, здесь можно спокойно спать?"
    show day01_momo_sprite thinking
    day01_momo "Обычно да. Иногда я пою."
    nyra "Хорошо поёшь?"
    show day01_momo_sprite proud
    day01_momo "Мне нравится!"
    show day01_nyra_sprite deadpan
    nyra "Это не ответ."
    show day01_momo_sprite pointing
    day01_momo "А здесь моя комната!"
    day01_momo "Если тебе что-нибудь понадобится, можешь постучать."
    show day01_nyra_sprite smile
    nyra "Даже если это будет поздно вечером?"
    day01_momo "Конечно. Твоя дверь дальше по коридору. Зайдём туда после кухни и прачечной."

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
    day01_momo "А здесь отдыхаем после занятий. Книги у окна, игры под телевизором."
    show day01_nyra_sprite curious
    nyra "А настольные игры есть?"
    show day01_momo_sprite confident
    day01_momo "Но предупреждаю: я очень сильный противник."
    show day01_momo_sprite proud
    day01_momo "В прошлый раз я победила три раза подряд!"
    nyra "Во что играли?"
    day01_momo "В камень, ножницы, бумагу."
    show day01_nyra_sprite deadpan
    nyra "Грозный противник."
    show day01_nyra_sprite curious
    nyra "А диван удобный?"
    day01_momo "Однажды я уснула на нём вечером и проснулась только утром."
    day01_momo "Меня накрыли одеялом."
    show day01_nyra_sprite smile
    nyra "Как мило."
    show day01_momo_sprite curious
    day01_momo "А чем ты обычно занимаешься в свободное время?"

    menu (keep_question=True):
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
    day01_momo "Пойдём на кухню. Я там кое-что приберегла."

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
    show day01_momo_sprite explaining
    day01_momo "Плита и холодильник общие. Можно готовить самой."
    show day01_nyra_sprite curious
    nyra "А ты умеешь готовить?"
    show day01_momo_sprite proud
    day01_momo "Лучше всего у меня получается чай. Иногда даже с сахаром."
    show day01_nyra_sprite deadpan
    nyra "Впечатляющее кулинарное мастерство."
    day01_momo "А ты умеешь готовить?"

    menu (keep_question=True):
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
    day01_momo "Чужие коробки в холодильнике подписаны. Даже если торт внутри очень убедительный, его оставляем хозяину."
    show day01_momo_sprite offering_cookie
    day01_momo "А это печенье моё. Угощайся."
    show day01_nyra_sprite grateful
    nyra "Спасибо!"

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
    day01_momo "Только не смешивай белые вещи с цветными."
    show day01_nyra_sprite curious
    nyra "Говоришь по собственному опыту?"
    show day01_momo_sprite smile
    day01_momo "Скажем так, у меня теперь есть розовое полотенце, хотя я ни разу не покупала розовое."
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
    show day01_nyra_sprite grateful
    nyra "Спасибо, Момо. Я думала, в первый вечер буду знать здесь только номер своей комнаты."
    show day01_momo_sprite affectionate
    day01_momo "Теперь ещё мой номер будешь знать."
    show day01_momo_sprite holding_phone
    "Момо достаёт телефон, и они обмениваются контактами."
    $ day01_add_momo_contact()
    $ renpy.notify("Новый контакт: Момо")
    show day01_momo_sprite happy
    day01_momo "Всё. Если соскучишься, я в двух дверях отсюда. А если не соскучишься, я всё равно напишу."
    show day01_nyra_sprite teasing
    nyra "Это угроза?"
    show day01_momo_sprite confident
    day01_momo "Это обещание!"
    show day01_nyra_sprite happy
    nyra "Тогда договорились."

    jump day_01_nyra_room
