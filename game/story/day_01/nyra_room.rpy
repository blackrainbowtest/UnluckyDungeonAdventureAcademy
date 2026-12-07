# Комната Найры
label day_01_nyra_room:
    $ calendar_set_period("evening")
    show day01_momo_sprite pointing
    day01_momo "А вот и твоя комната!"
    show day01_nyra_sprite excited
    nyra "Наконец-то!"
    day01_momo "Открывай!"
    $ player["room_access"] = True
    "Найра открывает дверь ключом."
    $ exit_scene_sprites()
    scene day01_bg_nyra_room_evening
    show screen hud(story_mode=True, location_title=_("Комната Найры"))
    with dissolve
    show day01_nyra_sprite neutral at nyra_enter_courtyard
    show day01_momo_sprite neutral at day01_partner_enter
    $ renpy.pause(1.25, hard=True)
    show day01_nyra_sprite surprised
    nyra "Ого..."
    day01_momo "Ну как?"
    show day01_nyra_sprite looking_left
    nyra "Кровать..."
    show day01_nyra_sprite looking_right
    nyra "Стол..."
    show day01_nyra_sprite excited
    nyra "Даже телевизор!"
    day01_momo "Ага!"
    nyra "И всё это только моё?"
    day01_momo "Конечно!"
    show day01_nyra_sprite happy
    nyra "Кажется, я уже люблю это место."
    day01_momo "Здесь ты можешь хранить вещи, отдыхать, заниматься своими делами и готовиться к занятиям."
    day01_momo "А если захочешь компании, ты знаешь, где меня искать."
    show day01_nyra_sprite grateful
    nyra "Спасибо за сегодняшний день."
    day01_momo "Да ладно тебе!"
    day01_momo "Мне тоже было очень весело."
    show day01_momo_sprite waving
    day01_momo "Отдыхай! Завтра тебя ждёт много нового."
    nyra "Спокойной ночи, Момо!"
    day01_momo "Спокойной ночи!"
    hide day01_momo_sprite
    with dissolve
    show day01_nyra_sprite neutral
    nyra "Ну вот..."
    show day01_nyra_sprite smile
    nyra "Моя собственная комната."
    show day01_nyra_sprite relieved
    nyra "Наконец-то можно расслабиться."
    show day01_nyra_sprite exhausted
    nyra "Ноги отваливаются..."
    show day01_nyra_sprite thinking
    nyra "Сколько же я сегодня прошла?"
    show day01_nyra_sprite deadpan
    nyra "Возможно, мне следовало выбрать специализацию путешественницы."

    jump day_01_watch_tv

# Просмотр телевизора
label day_01_watch_tv:
    show day01_nyra_sprite yawning
    nyra "А-а-ах..."
    nyra "Нужно бы разобрать вещи."
    show day01_nyra_sprite thinking
    nyra "Или сделать это завтра?"
    show day01_nyra_sprite confident
    nyra "Завтра. Прекрасный план."
    show day01_nyra_sprite curious
    nyra "Интересно, что показывают по телевизору?"
    show day01_tv_presenter_sprite neutral at day01_partner_position
    with dissolve
    "Найра включает телевизор."
    day01_tv_presenter "Добрый вечер! Сегодня в нашей программе мы расскажем о самых распространённых ошибках начинающих искателей приключений."
    show day01_nyra_sprite curious
    nyra "О! Полезная передача."
    day01_tv_presenter "Ошибка номер один: отправляться в путешествие без карты."
    show day01_nyra_sprite deadpan
    nyra "Хм..."
    day01_tv_presenter "Ошибка номер два: переоценивать собственное чувство направления."
    show day01_nyra_sprite annoyed
    nyra "Так, это уже личное."
    day01_tv_presenter "Согласно последним исследованиям, многие начинающие искатели приключений умудряются заблудиться даже на территории собственной академии."
    show day01_nyra_sprite shocked
    nyra "ДА ОТКУДА ВЫ ЗНАЕТЕ?!"
    hide day01_tv_presenter_sprite
    "Найра переключает канал."
    day01_commercial "Устали постоянно теряться? Попробуйте наш новый магический компас!"
    show day01_nyra_sprite furious
    nyra "Да вы издеваетесь!"
    show day01_tv_presenter_sprite neutral at day01_partner_position
    "Найра снова переключает канал."
    day01_tv_presenter "А теперь прогноз погоды."
    show day01_nyra_sprite relieved
    nyra "Наконец-то что-то нормальное."
    day01_tv_presenter "Завтра ожидается прекрасная погода для прогулок и путешествий."
    nyra "Вот. Уже лучше."
    $ day01_play_sound("audio/sfx/phone_notification.ogg")
    day01_momo_message "Привееет!"
    day01_momo_message "Ты уже освоилась в комнате?"
    day01_momo_message "Надеюсь, тебе всё нравится!"

    menu:
        "Да! Здесь очень уютно. Спасибо за всё":
            $ register_story_choice("day01_momo_first_message", "A", kindness=2, sociability=1)
            nyra "Да! Здесь очень уютно. Спасибо за всё"
            day01_momo_message "Ура! Я очень рада!"
        "Уже отдыхаю. Сегодня был длинный день.":
            $ register_story_choice("day01_momo_first_message", "B", sincerity=2)
            nyra "Уже отдыхаю. Сегодня был длинный день."
            day01_momo_message "Тогда хорошенько отдохни!"
        "Я официально объявляю свою кровать сокровищем академии.":
            $ register_story_choice("day01_momo_first_message", "C", humor=2, laziness=1)
            nyra "Я официально объявляю свою кровать сокровищем академии."
            day01_momo_message "Хи-хи! Только не проспи завтра занятия!"
    day01_momo_message "Спокойной ночи, подружка!"
    nyra "Спокойной ночи, Момо!"
    show day01_nyra_sprite smile
    nyra "Какая же она милая."
    show day01_nyra_sprite happy
    nyra "Первый день, а у меня уже появилась подруга."
    show day01_nyra_sprite yawning
    nyra "Пожалуй, пора спать."
    hide day01_tv_presenter_sprite
    "Найра выключает телевизор."

    jump day_01_sleep

# Завершение первого дня
label day_01_sleep:
    $ calendar_set_period("night")
    $ exit_scene_sprites()
    scene day01_bg_nyra_room_night
    with dissolve
    show day01_nyra_sprite neutral at nyra_enter_courtyard
    $ renpy.pause(1.25, hard=True)
    show day01_nyra_sprite thinking
    nyra "Сегодня столько всего произошло..."
    nyra "Я приехала в новую академию."
    nyra "Познакомилась с директором."
    nyra "Получила собственную комнату."
    nyra "И даже нашла подругу."
    show day01_nyra_sprite smile
    nyra "А ведь утром я переживала, что здесь мне будет одиноко."
    show day01_nyra_sprite happy
    nyra "Кажется, всё будет хорошо."
    hide day01_nyra_sprite
    with dissolve
    "Найра ложится в кровать."
    nyra "Какая мягкая..."
    nyra "Вот оно... настоящее счастье."
    nyra "Интересно, каким будет завтрашний день?"
    nyra "Новые занятия... новые знакомства... приключения..."
    nyra "Возможно, завтра и начнётся моя великая история!"
    nyra "Только после завтрака..."

    jump day_01_end
