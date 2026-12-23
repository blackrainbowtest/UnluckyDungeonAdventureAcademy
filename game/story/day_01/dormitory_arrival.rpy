# Дорога к общежитию
label day_01_dormitory_path:
    $ calendar_set_period("day")
    $ exit_scene_sprites()
    scene day01_bg_dormitory_path
    show screen hud(story_mode=True, location_title=_("Дорога к общежитиям"))
    with dissolve
    show nyra neutral at nyra_enter_courtyard
    $ renpy.pause(1.25, hard=True)
    show nyra proud
    nyra "Ни одной объяснительной!"
    show nyra thinking
    nyra "Так... общежитие номер пять."
    "Найра проходит мимо четырёх корпусов, перехватывая сумку из руки в руку."
    $ world_state["current_location"] = "dormitory_5"
    $ exit_scene_sprites()
    scene day01_bg_dormitory_05_exterior
    show screen hud(story_mode=True, location_title=location_database["dormitory_5"]["name"])
    with dissolve
    show nyra neutral at nyra_enter_courtyard
    $ renpy.pause(1.25, hard=True)
    show nyra happy
    nyra "Пятое! Наконец-то!"
    show nyra relieved
    nyra "Ещё немного, и я бы поселилась под ближайшим деревом."

    jump day_01_meet_momo

# Знакомство с Момо
label day_01_meet_momo:
    $ exit_scene_sprites()
    scene day01_bg_dormitory_05_lobby
    show screen hud(story_mode=True, location_title=_("Холл общежития № 5"))
    with dissolve
    show nyra neutral at nyra_enter_courtyard
    $ renpy.pause(1.25, hard=True)
    show nyra curious
    nyra "Эй... Здесь есть кто-нибудь?"
    show momo waving at day01_partner_position
    with dissolve
    momo "ПРИВЕ-Е-ЕТ!"
    show nyra terrified
    nyra "А-А-А!"
    show momo worried
    momo "Прости! Я тебя напугала?"
    show nyra deadpan
    nyra "Нет. Я всегда так приветствую незнакомых людей."
    show momo excited
    momo "Ты новенькая?!"
    show nyra neutral
    nyra "Да, только сегодня приехала."
    show momo celebrating at day01_partner_position, sprite_happy
    momo "УРА-А-А!"
    momo "Новая соседка! Я уже начала разговаривать с комнатными растениями."
    show nyra curious
    nyra "А отвечают?"
    show momo thinking
    momo "Пока нет."
    show momo happy
    momo "Кстати! Меня зовут Момо!"
    momo "А тебя?"
    show nyra smile
    nyra "[player['name']!q]. Приятно познакомиться."
    show momo curious
    momo "А какая у тебя специализация?"
    show nyra confident
    nyra "Ассасин."
    show momo teasing
    momo "Ассасинка? А почему тогда я подкралась к тебе первой?"
    show nyra facepalm
    nyra "Давай не будем об этом."
    show momo laughing
    momo "Ха-ха-ха!"
    show nyra curious
    nyra "Ты давно здесь живёшь?"
    show momo proud
    momo "Уже достаточно, чтобы знать каждый уголок этого общежития!"
    momo "Хочешь, я тебе всё покажу?"
    nyra "Правда? Тебе не трудно?"
    show momo happy
    momo "Конечно нет!"
    show momo presenting
    momo "Я официально назначаю себя твоим персональным экскурсоводом!"
    show nyra happy
    nyra "Тогда я в твоём распоряжении."
    show momo follow_me
    momo "Отлично! Следуй за мной!"
    momo "И постарайся не потеряться!"
    show nyra nervous at nyra_courtyard_position, sprite_nervous
    nyra "Почему сегодня все мне это говорят?.."

    jump day_01_dormitory_living_area
