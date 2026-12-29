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
    show momo waving at partner_position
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
    show momo celebrating at partner_position, sprite_happy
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
    "Момо прикрывает рот ладонями. Уши всё равно трясутся от смеха." id day_01_meet_momo_1c737f1a
    show nyra curious
    nyra "И часто ты тут караулишь новеньких?" id day_01_meet_momo_f99bca4a
    show momo proud
    momo "С обеда. Я три раза сбегала к воротам. А ты где была?" id day_01_meet_momo_7e847f89
    nyra "Знакомилась с местностью. Мы уже на «ты»." id day_01_meet_momo_88fcc823
    show momo presenting
    momo "Тогда веди меня в свою комнату!" id day_01_meet_momo_6f267c2b
    show nyra happy
    nyra "…Слушай, а можно я просто пойду за тобой?" id day_01_meet_momo_6e8e67e3
    show momo follow_me
    "Момо подхватывает Найру под руку." id day_01_meet_momo_2aaf7972
    momo "Теперь не потеряешься." id day_01_meet_momo_d7fec4f2
    show nyra nervous at nyra_courtyard_position, sprite_nervous
    nyra "А тебе кто сказал?!" id day_01_meet_momo_a997ec58

    jump day_01_dormitory_living_area
