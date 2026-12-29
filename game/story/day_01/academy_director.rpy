# Перед кабинетом директора
label day_01_director_door:
    $ exit_scene_sprites()
    scene day01_bg_academy_corridor
    show screen hud(story_mode=True, location_title=_("Коридор академии"))
    with dissolve
    show nyra neutral at nyra_enter_courtyard
    $ renpy.pause(1.25, hard=True)
    show nyra serious
    nyra "Так, спокойно. Нужно произвести хорошее первое впечатление."
    show nyra confident
    nyra "Добрый день! Я будущая легенда мира приключений!"
    show nyra facepalm
    nyra "Просто поздороваюсь."
    $ day01_play_sound("audio/sfx/door_knock.ogg")
    "Найра стучит в дверь."
    academy_director "Войдите."
    show nyra nervous
    nyra "Ну... с удачей меня."

    jump day_01_director_office

# Кабинет директора
label day_01_director_office:
    $ exit_scene_sprites()
    scene day01_bg_director_office
    show screen hud(story_mode=True, location_title=_("Кабинет директора"))
    with dissolve
    show nyra neutral at nyra_enter_courtyard
    show director reading at partner_enter
    $ renpy.pause(1.25, hard=True)
    "Директор изучает документы."
    show director neutral
    $ nyra_meet_character("director")
    academy_director "Дверь прикрой. В коридоре уже слышали, что ты будущая легенда." id day_01_director_office_8750ddc5
    show nyra smile
    nyra "А… вы тоже слышали?" id day_01_director_office_5907db9f
    academy_director "Садись. Проверим, как у тебя со скрытностью на бумаге." id day_01_director_office_c61a65e4
    show director reading
    academy_director "[player['name']!q], [player['age']]. Всё верно?" id day_01_director_office_4459cac4
    show nyra proud
    nyra "Так точно. Ассасинка." id day_01_director_office_d7662b2c
    academy_director "Зачислена. Можешь выдохнуть." id day_01_director_office_d831f0a3
    show nyra relieved
    "Найра разжимает пальцы. На краю стула остались царапины." id day_01_director_office_4ba22c01
    show director curious
    academy_director "Мне стоит спросить, что случилось с прошлым стулом?" id day_01_director_office_4a182592
    show nyra awkward
    nyra "Со стулом всё хорошо. Вот с окном в кабинете директора…" id day_01_director_office_b5c723f4
    show nyra nervous
    academy_director "Долго рассказывать?" id day_01_director_office_2059619e
    nyra "Примерно на три объяснительные."
    show director deadpan
    "Директор убирает чернильницу подальше от края." id day_01_director_office_fa415ef8
    show nyra embarrassed
    nyra "Здесь я буду ходить через дверь. Честно." id day_01_director_office_44649d1b
    academy_director "Тогда скажи, ради чего ты в неё постучала?" id day_01_director_office_e1ff8931

    menu (keep_question=True):
        "Хочу стать лучшей ассасинкой.":
            $ register_story_choice("day01_academy_motivation", "A", ambition=2, confidence=1)
            nyra "Я хочу, чтобы однажды меня послали туда, откуда никто другой не выберется." id day_01_director_office_81504501
            academy_director "А я хочу, чтобы ты ещё и вывела оттуда остальных. Договорились?" id day_01_director_office_badb6169
        "Хочу найти друзей и начать новую жизнь.":
            $ register_story_choice("day01_academy_motivation", "B", sociability=2, sincerity=1)
            nyra "Хочу, чтобы за обедом кто-нибудь помахал мне с другого конца зала. Хоть раз." id day_01_director_office_c6d98f8d
            academy_director "В пятом общежитии живёт Момо. Она тебе и со второго этажа помашет. Береги уши." id day_01_director_office_0a5a4768
        "Хочу путешествовать и исследовать подземелья.":
            $ register_story_choice("day01_academy_motivation", "C", curiosity=2, ambition=1)
            nyra "На моей карте за перевалом белое пятно. Хочу сама его заполнить." id day_01_director_office_e9640d69
            academy_director "Тогда начни с дороги назад. Особенно под землёй её полезно рисовать первой." id day_01_director_office_e4a10242
        "Мне сказали, что здесь хорошие общежития.":
            $ register_story_choice("day01_academy_motivation", "D", laziness=2, humor=1)
            nyra "А правда, что там у каждого своя кровать? И дверь на засове?" id day_01_director_office_d5b2c93b
            academy_director "Есть и засов, и будильник. По утрам я отдаю предпочтение второму." id day_01_director_office_b42156cc
            nyra "Сон — важная часть профессиональной подготовки!"
    show director explaining
    academy_director "Ты будешь посещать занятия, сдавать экзамены и выполнять практические задания."
    show nyra excited
    nyra "Практические задания? Настоящие приключения?"
    academy_director "Со временем."
    show nyra curious
    nyra "А когда наступит это загадочное «со временем»?"
    academy_director "После того, как ты научишься приходить на занятия вовремя."
    show director serious
    show nyra listening
    academy_director "Ещё два правила. Опасные способности держи при себе в жилых помещениях. В закрытые зоны вход только с разрешения."
    show nyra thinking
    nyra "А если случайно?"
    show director strict
    academy_director "Особенно если случайно."
    academy_director "И последнее. Не пытайся проверять навыки скрытности в преподавательской."
    show nyra shocked
    nyra "Но я даже не успела об этом подумать!"
    academy_director "У меня большой опыт общения с ассасинами."
    show director reading
    academy_director "Тебе выделили отдельную комнату в пятом общежитии. Оно немного в стороне от остальных."
    show nyra curious
    nyra "Отдельную? То есть мне даже одеялом делиться не придётся?"
    show director deadpan
    academy_director "...Нет."
    show director giving_key
    academy_director "Вот ключ от твоей комнаты."
    academy_director "Сегодня у тебя свободный день. Осмотрись, познакомься с другими студентами и отдохни после дороги."
    show nyra grateful
    nyra "Большое спасибо!"
    academy_director "Завтра начнётся твоя студенческая жизнь."
    show nyra confident
    nyra "Обещаю, вы не пожалеете, что приняли меня!"
    academy_director "Надеюсь, что так."
    nyra "До свидания!"
    "Найра направляется к выходу."
    academy_director "И, [player['name']!q]..."
    show nyra looking_left
    nyra "Да?"
    show director warm_smile
    academy_director "Добро пожаловать в академию."
    show nyra smile
    nyra "Спасибо!"
    $ day01_register_at_academy()
    $ renpy.notify(renpy.translate_string(_("Получен ключ от комнаты. Следующая цель — найти общежитие №5.")))

    jump day_01_dormitory_path
