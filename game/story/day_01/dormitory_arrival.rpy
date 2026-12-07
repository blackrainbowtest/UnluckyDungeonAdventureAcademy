# Дорога к общежитию
label day_01_dormitory_path:
    $ calendar_set_period("day")
    $ exit_scene_sprites()
    scene day01_bg_dormitory_path
    show screen hud(story_mode=True, location_title=_("Дорога к общежитиям"))
    with dissolve
    show day01_nyra_sprite neutral at nyra_enter_courtyard
    $ renpy.pause(1.25, hard=True)
    show day01_nyra_sprite happy
    nyra "Ну вот! Всё прошло замечательно."
    show day01_nyra_sprite proud
    nyra "Ни одной объяснительной!"
    show day01_nyra_sprite excited
    nyra "И у меня теперь собственная комната!"
    show day01_nyra_sprite thinking
    nyra "Так... общежитие номер пять."
    show day01_nyra_sprite serious
    nyra "В этот раз я точно не заблужусь."
    show day01_nyra_sprite confused
    nyra "Общежитие номер один..."
    nyra "Номер два..."
    show day01_nyra_sprite looking_up
    nyra "Номер три..."
    show day01_nyra_sprite exhausted
    nyra "Номер четыре..."
    show day01_nyra_sprite annoyed
    nyra "Почему меня не поселили в первом?!"
    $ world_state["current_location"] = "dormitory_5"
    $ exit_scene_sprites()
    scene day01_bg_dormitory_05_exterior
    show screen hud(story_mode=True, location_title=location_database["dormitory_5"]["name"])
    with dissolve
    show day01_nyra_sprite neutral at nyra_enter_courtyard
    $ renpy.pause(1.25, hard=True)
    show day01_nyra_sprite happy
    nyra "Пятое! Наконец-то!"
    show day01_nyra_sprite relieved
    nyra "Ещё немного, и я бы поселилась под ближайшим деревом."

    jump day_01_meet_momo

# Знакомство с Момо
label day_01_meet_momo:
    $ exit_scene_sprites()
    scene day01_bg_dormitory_05_lobby
    show screen hud(story_mode=True, location_title=_("Холл общежития № 5"))
    with dissolve
    show day01_nyra_sprite neutral at nyra_enter_courtyard
    $ renpy.pause(1.25, hard=True)
    show day01_nyra_sprite curious
    nyra "Эй... Здесь есть кто-нибудь?"
    show day01_nyra_sprite looking_left at nyra_courtyard_position, sprite_look_left
    nyra "Ау?"
    show day01_nyra_sprite worried
    nyra "Только не говорите, что это заброшенное общежитие..."
    show day01_momo_sprite waving at day01_partner_position
    with dissolve
    day01_momo "ПРИВЕ-Е-ЕТ!"
    show day01_nyra_sprite terrified
    nyra "А-А-А!"
    show day01_momo_sprite surprised
    day01_momo "Ой!"
    show day01_nyra_sprite shocked
    nyra "Ой?!"
    show day01_momo_sprite worried
    day01_momo "Прости! Я тебя напугала?"
    show day01_nyra_sprite deadpan
    nyra "Нет. Я всегда так приветствую незнакомых людей."
    show day01_momo_sprite curious
    day01_momo "Правда?"
    nyra "Нет..."
    show day01_momo_sprite giggling
    day01_momo "Хи-хи! Извини!"
    show day01_momo_sprite curious
    day01_momo "Подожди... Я тебя раньше здесь не видела."
    show day01_momo_sprite excited
    day01_momo "Ты новенькая?!"
    show day01_nyra_sprite neutral
    nyra "Да, только сегодня приехала."
    show day01_momo_sprite celebrating at day01_partner_position, sprite_happy
    day01_momo "УРА-А-А!"
    show day01_nyra_sprite surprised at nyra_courtyard_position, sprite_surprised
    nyra "А?"
    show day01_momo_sprite very_happy
    day01_momo "Новая соседка!"
    day01_momo "Наконец-то!"
    show day01_nyra_sprite confused
    nyra "Ты всегда так радуешься новым жильцам?"
    day01_momo "Конечно! Здесь так мало людей, что я уже начала разговаривать с комнатными растениями."
    show day01_nyra_sprite curious
    nyra "И как они?"
    show day01_momo_sprite smile
    day01_momo "Очень хорошие слушатели."
    nyra "А отвечают?"
    show day01_momo_sprite thinking
    day01_momo "Пока нет."
    show day01_nyra_sprite deadpan
    nyra "Пока?"
    show day01_momo_sprite confident
    day01_momo "Нужно верить в лучшее!"
    show day01_nyra_sprite smile
    show day01_momo_sprite happy
    day01_momo "Кстати! Меня зовут Момо!"
    day01_momo "А тебя?"
    show day01_nyra_sprite smile
    nyra "[player['name']!q]. Приятно познакомиться."
    day01_momo "Какое красивое имя!"
    show day01_nyra_sprite blushing
    nyra "Спасибо..."
    show day01_momo_sprite curious
    day01_momo "А какая у тебя специализация?"
    show day01_nyra_sprite confident
    nyra "Ассасин."
    show day01_momo_sprite excited
    day01_momo "Ух ты! Настоящая ассасинка?!"
    nyra "Ну... будущая."
    day01_momo "Значит, ты умеешь незаметно подкрадываться к людям?"
    show day01_nyra_sprite proud
    nyra "Конечно!"
    show day01_momo_sprite teasing
    day01_momo "Но это я только что незаметно подкралась к тебе."
    show day01_nyra_sprite facepalm
    nyra "Давай не будем об этом."
    show day01_momo_sprite laughing
    day01_momo "Ха-ха-ха!"
    show day01_nyra_sprite curious
    nyra "Ты давно здесь живёшь?"
    show day01_momo_sprite proud
    day01_momo "Уже достаточно, чтобы знать каждый уголок этого общежития!"
    day01_momo "Хочешь, я тебе всё покажу?"
    nyra "Правда? Тебе не трудно?"
    show day01_momo_sprite happy
    day01_momo "Конечно нет!"
    show day01_momo_sprite presenting
    day01_momo "Я официально назначаю себя твоим персональным экскурсоводом!"
    show day01_nyra_sprite happy
    nyra "Тогда я в твоём распоряжении."
    show day01_momo_sprite follow_me
    day01_momo "Отлично! Следуй за мной!"
    day01_momo "И постарайся не потеряться!"
    show day01_nyra_sprite nervous at nyra_courtyard_position, sprite_nervous
    nyra "Почему сегодня все мне это говорят?.."

    jump day_01_dormitory_living_area
