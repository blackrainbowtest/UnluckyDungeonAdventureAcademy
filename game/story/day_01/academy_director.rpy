# Перед кабинетом директора
label day_01_director_door:
    $ exit_scene_sprites()
    scene day01_bg_academy_corridor
    show screen hud(story_mode=True, location_title=_("Коридор академии"))
    with dissolve
    show day01_nyra_sprite neutral at nyra_enter_courtyard
    $ renpy.pause(1.25, hard=True)
    show day01_nyra_sprite serious
    nyra "Так, спокойно. Нужно произвести хорошее первое впечатление."
    show day01_nyra_sprite confident
    nyra "Добрый день! Я будущая легенда мира приключений!"
    show day01_nyra_sprite facepalm
    nyra "Просто поздороваюсь."
    $ day01_play_sound("audio/sfx/door_knock.ogg")
    "Найра стучит в дверь."
    academy_director "Войдите."
    show day01_nyra_sprite nervous
    nyra "Ну... с удачей меня."

    jump day_01_director_office

# Кабинет директора
label day_01_director_office:
    $ exit_scene_sprites()
    scene day01_bg_director_office
    show screen hud(story_mode=True, location_title=_("Кабинет директора"))
    with dissolve
    show day01_nyra_sprite neutral at nyra_enter_courtyard
    show day01_director_sprite reading at day01_partner_enter
    $ renpy.pause(1.25, hard=True)
    "Директор изучает документы."
    show day01_director_sprite neutral
    $ nyra_meet_character("director")
    academy_director "Доброе утро. Проходи."
    show day01_nyra_sprite smile
    nyra "Доброе утро!"
    academy_director "Ты наша новая студентка?"
    nyra "Да, всё верно."
    academy_director "Присаживайся. Я как раз ожидала твоего прибытия."
    show day01_director_sprite reading
    academy_director "Посмотрим..."
    academy_director "Имя: [player['name']!q]."
    academy_director "Возраст: [player['age']]."
    academy_director "Специализация: ассасин."
    show day01_nyra_sprite proud
    nyra "Именно!"
    academy_director "Хорошо. Твои документы в порядке."
    show day01_nyra_sprite relieved
    nyra "Фух..."
    show day01_director_sprite curious
    academy_director "Ты волновалась?"
    show day01_nyra_sprite awkward
    nyra "Немного. Последний раз, когда меня вызвали к директору, всё закончилось не очень хорошо."
    academy_director "И что же произошло?"
    show day01_nyra_sprite nervous
    nyra "Это... долгая история."
    academy_director "Насколько долгая?"
    nyra "Примерно на три объяснительные."
    show day01_director_sprite deadpan
    academy_director "Понятно."
    show day01_nyra_sprite embarrassed
    nyra "Но я обещаю, что здесь всё будет иначе!"
    academy_director "Надеюсь."
    academy_director "Итак, почему ты решила поступить именно в нашу академию?"

    menu (keep_question=True):
        "Хочу стать лучшей ассасинкой.":
            $ register_story_choice("day01_academy_motivation", "A", ambition=2, confidence=1)
            nyra "Хочу стать лучшей ассасинкой."
            academy_director "Амбициозная цель. Но одного таланта недостаточно. Надеюсь, ты готова усердно работать."
        "Хочу найти друзей и начать новую жизнь.":
            $ register_story_choice("day01_academy_motivation", "B", sociability=2, sincerity=1)
            nyra "Хочу найти друзей и начать новую жизнь."
            academy_director "Прекрасная причина. Иногда хорошие друзья оказываются ценнее любых сокровищ."
        "Хочу путешествовать и исследовать подземелья.":
            $ register_story_choice("day01_academy_motivation", "C", curiosity=2, ambition=1)
            nyra "Хочу путешествовать и исследовать подземелья."
            academy_director "Тогда ты выбрала правильное место. Однако сначала придётся освоить основы."
        "Мне сказали, что здесь хорошие общежития.":
            $ register_story_choice("day01_academy_motivation", "D", laziness=2, humor=1)
            nyra "Мне сказали, что здесь хорошие общежития."
            academy_director "Впервые слышу, чтобы кто-то выбирал академию по качеству общежитий."
            nyra "Сон — важная часть профессиональной подготовки!"
    show day01_director_sprite explaining
    academy_director "Ты будешь посещать занятия, сдавать экзамены и выполнять практические задания."
    show day01_nyra_sprite excited
    nyra "Практические задания? Настоящие приключения?"
    academy_director "Со временем."
    show day01_nyra_sprite curious
    nyra "А когда наступит это загадочное «со временем»?"
    academy_director "После того, как ты научишься приходить на занятия вовремя."
    show day01_director_sprite serious
    show day01_nyra_sprite listening
    academy_director "Ещё два правила. Опасные способности держи при себе в жилых помещениях. В закрытые зоны вход только с разрешения."
    show day01_nyra_sprite thinking
    nyra "А если случайно?"
    show day01_director_sprite strict
    academy_director "Особенно если случайно."
    academy_director "И последнее. Не пытайся проверять навыки скрытности в преподавательской."
    show day01_nyra_sprite shocked
    nyra "Но я даже не успела об этом подумать!"
    academy_director "У меня большой опыт общения с ассасинами."
    show day01_director_sprite reading
    academy_director "Тебе выделили отдельную комнату в пятом общежитии. Оно немного в стороне от остальных."
    show day01_nyra_sprite curious
    nyra "Отдельную? То есть мне даже одеялом делиться не придётся?"
    show day01_director_sprite deadpan
    academy_director "...Нет."
    show day01_director_sprite giving_key
    academy_director "Вот ключ от твоей комнаты."
    academy_director "Сегодня у тебя свободный день. Осмотрись, познакомься с другими студентами и отдохни после дороги."
    show day01_nyra_sprite grateful
    nyra "Большое спасибо!"
    academy_director "Завтра начнётся твоя студенческая жизнь."
    show day01_nyra_sprite confident
    nyra "Обещаю, вы не пожалеете, что приняли меня!"
    academy_director "Надеюсь, что так."
    nyra "До свидания!"
    "Найра направляется к выходу."
    academy_director "И, [player['name']!q]..."
    show day01_nyra_sprite looking_left
    nyra "Да?"
    show day01_director_sprite warm_smile
    academy_director "Добро пожаловать в академию."
    show day01_nyra_sprite smile
    nyra "Спасибо!"
    $ day01_register_at_academy()
    $ renpy.notify("Получен ключ от комнаты. Следующая цель — найти общежитие №5.")

    jump day_01_dormitory_path
