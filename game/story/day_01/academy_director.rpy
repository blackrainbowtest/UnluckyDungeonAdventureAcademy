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
    show day01_nyra_sprite thinking
    nyra "Как правильно представляться директору?"
    show day01_nyra_sprite confident
    nyra "Добрый день! Я будущая легенда мира приключений!"
    show day01_nyra_sprite confused
    nyra "Нет, слишком самоуверенно."
    show day01_nyra_sprite smile
    nyra "Здравствуйте! Я ваша новая любимая студентка!"
    show day01_nyra_sprite facepalm
    nyra "Ещё хуже."
    show day01_nyra_sprite neutral
    nyra "Просто поздороваюсь."
    $ day01_play_sound("audio/sfx/door_knock.ogg")
    "Найра стучит в дверь."
    day01_director "Войдите."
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
    day01_director "Доброе утро. Проходи."
    show day01_nyra_sprite smile
    nyra "Доброе утро!"
    day01_director "Ты наша новая студентка?"
    nyra "Да, всё верно."
    day01_director "Присаживайся. Я как раз ожидала твоего прибытия."
    show day01_director_sprite reading
    day01_director "Посмотрим..."
    day01_director "Имя: [player['name']!q]."
    day01_director "Возраст: [player['age']]."
    day01_director "Специализация: ассасин."
    show day01_nyra_sprite proud
    nyra "Именно!"
    day01_director "Хорошо. Твои документы в порядке."
    show day01_nyra_sprite relieved
    nyra "Фух..."
    show day01_director_sprite curious
    day01_director "Ты волновалась?"
    show day01_nyra_sprite awkward
    nyra "Немного. Последний раз, когда меня вызвали к директору, всё закончилось не очень хорошо."
    day01_director "И что же произошло?"
    show day01_nyra_sprite nervous
    nyra "Это... долгая история."
    day01_director "Насколько долгая?"
    nyra "Примерно на три объяснительные."
    show day01_director_sprite deadpan
    day01_director "Понятно."
    show day01_nyra_sprite embarrassed
    nyra "Но я обещаю, что здесь всё будет иначе!"
    day01_director "Надеюсь."
    day01_director "Итак, почему ты решила поступить именно в нашу академию?"

    menu:
        "Хочу стать лучшей ассасинкой.":
            $ register_story_choice("day01_academy_motivation", "A", ambition=2, confidence=1)
            nyra "Хочу стать лучшей ассасинкой."
            day01_director "Амбициозная цель. Но одного таланта недостаточно. Надеюсь, ты готова усердно работать."
        "Хочу найти друзей и начать новую жизнь.":
            $ register_story_choice("day01_academy_motivation", "B", sociability=2, sincerity=1)
            nyra "Хочу найти друзей и начать новую жизнь."
            day01_director "Прекрасная причина. Иногда хорошие друзья оказываются ценнее любых сокровищ."
        "Хочу путешествовать и исследовать подземелья.":
            $ register_story_choice("day01_academy_motivation", "C", curiosity=2, ambition=1)
            nyra "Хочу путешествовать и исследовать подземелья."
            day01_director "Тогда ты выбрала правильное место. Однако сначала придётся освоить основы."
        "Мне сказали, что здесь хорошие общежития.":
            $ register_story_choice("day01_academy_motivation", "D", laziness=2, humor=1)
            nyra "Мне сказали, что здесь хорошие общежития."
            day01_director "Впервые слышу, чтобы кто-то выбирал академию по качеству общежитий."
            nyra "Сон — важная часть профессиональной подготовки!"
    show day01_director_sprite explaining
    day01_director "Наша академия готовит специалистов самых разных направлений."
    day01_director "Здесь обучаются маги, воины, целители, лучники, ассасины и многие другие."
    day01_director "Ты будешь посещать занятия, сдавать экзамены и выполнять практические задания."
    show day01_nyra_sprite excited
    nyra "Практические задания? Настоящие приключения?"
    day01_director "Со временем."
    nyra "Подземелья?"
    day01_director "Со временем."
    nyra "Сокровища?"
    day01_director "Со временем."
    show day01_nyra_sprite curious
    nyra "А когда наступит это загадочное «со временем»?"
    day01_director "После того, как ты научишься приходить на занятия вовремя."
    show day01_nyra_sprite deadpan
    nyra "Вот оно как..."
    show day01_director_sprite serious
    day01_director "Кроме того, у нас существуют правила."
    show day01_nyra_sprite listening
    nyra "Я внимательно слушаю."
    day01_director "Не опаздывать на занятия."
    day01_director "Уважать преподавателей и других студентов."
    day01_director "Не использовать опасные способности в жилых помещениях."
    day01_director "Не проникать в закрытые зоны без разрешения."
    show day01_nyra_sprite thinking
    nyra "А если случайно?"
    show day01_director_sprite strict
    day01_director "Особенно если случайно."
    nyra "Понятно..."
    day01_director "И последнее. Не пытайся проверять навыки скрытности в преподавательской."
    show day01_nyra_sprite shocked
    nyra "Но я даже не успела об этом подумать!"
    day01_director "У меня большой опыт общения с ассасинами."
    show day01_nyra_sprite awkward
    nyra "Это многое объясняет."
    show day01_director_sprite reading
    day01_director "Теперь поговорим о твоём проживании."
    day01_director "Ты будешь жить в общежитии номер пять."
    show day01_nyra_sprite curious
    nyra "Номер пять?"
    day01_director "Да. Оно находится немного в стороне от остальных общежитий."
    nyra "А почему именно там?"
    day01_director "В данный момент там проживает сравнительно мало студентов. Поэтому есть свободные комнаты."
    nyra "И сколько у меня будет соседок?"
    day01_director "Ни одной."
    show day01_nyra_sprite surprised
    nyra "Что?"
    day01_director "Ты получишь отдельную комнату."
    show day01_nyra_sprite shocked
    nyra "Целую комнату?!"
    day01_director "Да."
    show day01_nyra_sprite excited
    nyra "С собственной кроватью?!"
    day01_director "Разумеется."
    nyra "И мне не придётся делиться одеялом?!"
    show day01_director_sprite deadpan
    day01_director "...Нет."
    show day01_nyra_sprite victory
    nyra "Это лучший день в моей жизни!"
    show day01_director_sprite amused
    day01_director "Ты довольно легко радуешься."
    show day01_nyra_sprite happy
    nyra "Вы просто не знаете, какие у меня раньше были соседки."
    show day01_director_sprite giving_key
    day01_director "Вот ключ от твоей комнаты."
    day01_director "Сегодня у тебя свободный день. Осмотрись, познакомься с другими студентами и отдохни после дороги."
    show day01_nyra_sprite grateful
    nyra "Большое спасибо!"
    day01_director "Завтра начнётся твоя студенческая жизнь."
    show day01_nyra_sprite confident
    nyra "Обещаю, вы не пожалеете, что приняли меня!"
    day01_director "Надеюсь, что так."
    nyra "До свидания!"
    "Найра направляется к выходу."
    day01_director "И, [player['name']!q]..."
    show day01_nyra_sprite looking_left
    nyra "Да?"
    show day01_director_sprite warm_smile
    day01_director "Добро пожаловать в академию."
    show day01_nyra_sprite smile
    nyra "Спасибо!"
    $ player["academy_registered"] = True
    $ player["dormitory"] = 5
    if not inventory_has("academy_key"):
        $ inventory_add("academy_key")
    if "dormitory_5" not in world_state["unlocked_locations"]:
        $ world_state["unlocked_locations"].append("dormitory_5")
    $ renpy.notify("Получен ключ от комнаты. Следующая цель — найти общежитие №5.")

    jump day_01_dormitory_path
