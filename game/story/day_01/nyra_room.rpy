# Комната Найры
label day_01_nyra_room:
    $ calendar_set_period("evening")
    show day01_momo_sprite pointing
    day01_momo "А вот и твоя комната!"
    show day01_nyra_sprite excited
    nyra "Наконец-то!"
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
    show day01_nyra_sprite excited
    nyra "Даже телевизор!"
    nyra "И всё это только моё?"
    day01_momo "Конечно!"
    show day01_nyra_sprite happy
    day01_momo "А если захочешь компании, ты знаешь, где меня искать."
    show day01_nyra_sprite grateful
    nyra "Спасибо за сегодняшний день."
    day01_momo "Мне тоже было очень весело."
    show day01_momo_sprite presenting
    day01_momo "Когда останешься одна, посмотри на значки посередине. По ним сразу поймёшь, чем здесь можно воспользоваться. Кровать для отдыха, а компьютер, если захочешь посидеть ещё немного."
    day01_momo "Когда начнёшь клевать носом, выбери кровать, а потом «Спать». Проснёшься уже утром."
    nyra "Договорились. Только гляну, что там по телевизору."
    show day01_momo_sprite waving
    day01_momo "Отдыхай! Завтра тебя ждёт много нового."
    nyra "Спокойной ночи, Момо!"
    day01_momo "Спокойной ночи!"
    hide day01_momo_sprite
    with dissolve
    show day01_nyra_sprite neutral
    show day01_nyra_sprite exhausted
    nyra "Ноги отваливаются..."

    jump day_01_watch_tv

# Просмотр телевизора
label day_01_watch_tv:
    show day01_nyra_sprite yawning
    nyra "Нужно бы разобрать вещи."
    show day01_nyra_sprite curious
    nyra "Завтра. Сейчас посмотрим, что по телевизору."
    hide screen hud
    show screen story_television("report")
    with dissolve
    "Найра включает телевизор."
    day01_tv_presenter "Добрый вечер! Сегодня в нашей программе мы расскажем о самых распространённых ошибках начинающих искателей приключений."
    day01_tv_presenter "Ошибка номер один: отправляться в путешествие без карты."
    day01_tv_presenter "Согласно последним исследованиям, многие начинающие искатели приключений умудряются заблудиться даже на территории собственной академии."
    show day01_nyra_sprite shocked
    nyra "ДА ОТКУДА ВЫ ЗНАЕТЕ?!"
    show screen story_television("ad")
    "Найра переключает канал."
    day01_commercial "Устали постоянно теряться? Попробуйте наш новый магический компас!"
    show screen story_television("weather")
    "Найра снова переключает канал."
    day01_tv_presenter "А теперь прогноз погоды."
    show day01_nyra_sprite relieved
    nyra "Наконец-то что-то нормальное."
    day01_tv_presenter "Завтра ожидается прекрасная погода для прогулок и путешествий."
    hide screen story_television
    with dissolve
    call day_01_momo_phone_chat from day_01_after_momo_phone_chat
    show screen hud(story_mode=True, location_title=_("Комната Найры"))
    window auto
    show day01_nyra_sprite smile
    nyra "Хорошо, что Момо живёт рядом."
    show day01_nyra_sprite yawning
    nyra "Пожалуй, пора спать."
    "Найра выключает телевизор."

    window hide
    hide screen hud
    while True:
        call screen day_01_room_bed
        call screen nyra_bed_menu(first_night=True)
        if _return == "sleep":
            jump day_01_sleep

screen day_01_room_bed():
    vbox:
        align (0.5, 0.5)
        spacing 12
        use travel_button("room_bed", _("Кровать"), Return("bed"), 500)
        use travel_button("room_computer", _("Компьютер"), Show("nyra_computer_desktop"), 500)

label day_01_momo_phone_chat:
    window hide
    $ day01_play_sound("audio/sfx/phone_notification.ogg")
    $ phone_contact = _("Момо")
    $ phone_avatar = character_profile_portrait("momo")
    $ phone_messages = ((False, _("Привееет!")),)
    call screen story_phone_chat(phone_contact, phone_avatar, phone_messages)
    $ phone_messages += ((False, _("Ты уже освоилась в комнате?")), (False, _("Надеюсь, тебе всё нравится!")))
    call screen story_phone_chat(phone_contact, phone_avatar, phone_messages, day01_phone_replies)
    $ phone_choice = _return
    $ phone_reply, phone_points = day01_phone_responses[phone_choice]
    $ register_story_choice("day01_momo_first_message", phone_choice, **phone_points)
    $ phone_messages += ((True, dict(day01_phone_replies)[phone_choice]), (False, phone_reply))
    call screen story_phone_chat(phone_contact, phone_avatar, phone_messages)
    $ phone_messages += ((False, _("Спокойной ночи, подружка!")), (True, _("Спокойной ночи, Момо!")))
    call screen story_phone_chat(phone_contact, phone_avatar, phone_messages, finished=True)
    return

define day01_phone_replies = (
    ("A", _("Да! Здесь очень уютно. Спасибо за всё")),
    ("B", _("Уже отдыхаю. Сегодня был длинный день.")),
    ("C", _("Я официально объявляю свою кровать сокровищем академии.")),
)

define day01_phone_responses = {
    "A": (_("Ура! Я очень рада!"), {"kindness": 2, "sociability": 1}),
    "B": (_("Тогда хорошенько отдохни!"), {"sincerity": 2}),
    "C": (_("Хи-хи! Только не проспи завтра занятия!"), {"humor": 2, "laziness": 1}),
}

# Завершение первого дня
label day_01_sleep:
    window auto
    $ calendar_set_period("night")
    $ exit_scene_sprites()
    scene day01_bg_nyra_room_night
    with dissolve
    show day01_nyra_sprite neutral at nyra_enter_courtyard
    $ renpy.pause(1.25, hard=True)
    show day01_nyra_sprite thinking
    show day01_nyra_sprite smile
    nyra "А ведь утром я переживала, что здесь мне будет одиноко."
    hide day01_nyra_sprite
    with dissolve
    "Найра ложится в кровать."
    nyra "Возможно, завтра и начнётся моя великая история!"
    nyra "Только после завтрака..."

    jump day_01_end
