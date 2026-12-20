label academy_guild_alchemy_lesson:
    $ guest_lesson = academy_classroom_lesson("alchemy")
    if not guest_lesson:
        jump academy_location
    scene academy_classroom_bg
    show expression academy_instructor_art["alchemy"] as lesson_instructor at day01_partner_position
    show day01_nyra_sprite thinking at nyra_courtyard_position
    window auto
    "На подносе лежат два гербарных стебля. К каждому привязана бирка с одной и той же надписью: «Проверить»."
    show expression academy_instructor_art["alchemy"] as lesson_instructor at guild_companion_slide
    show day01_momo_sprite awkward at day01_partner_enter
    day01_momo "Я бы выбрала левый. Мне кажется, лекарственная трава должна выглядеть… уверенно."
    nyra "А трава справа что сделала такого, чтобы потерять твоё доверие?"
    day01_momo "У неё листья круглые и лоснятся. Как будто она уже знает ответ и не хочет делиться."
    hide day01_momo_sprite
    show expression academy_instructor_art["alchemy"] as lesson_instructor at day01_partner_position
    academy_instructor "У одного образца листья идут попарно. Переверните их. Что нужно искать у серебролиста?"
    menu (keep_question=True):
        "Парные листья с серебристой нижней стороной":
            academy_instructor "Верно. И на растении отметьте, где вы срежете листья, чтобы оно отросло."
        "Круглые листья по одному вдоль стебля":
            academy_instructor "Переверни оба образца. У нужного листья сидят попарно, снизу видно серебристый ворс."
            show day01_nyra_sprite curious
            nyra "Теперь вижу. У второго и форма другая, и листья один за другим."
    hide lesson_instructor
    show day01_momo_sprite thinking at day01_partner_enter, sprite_happy
    day01_momo "Значит, листья срезаем, корень оставляем. А когда я завариваю траву, почему дома говорят: не трогай чайник?"
    nyra "Может, он тоже должен отрасти."
    $ academy_finish_lesson(guest_lesson)
    if guild_school_morning_seen and calendar_elapsed_days() == 2:
        show day01_momo_sprite happy at day01_partner_position, sprite_happy
        day01_momo "До боевой подготовки час. Заглянем в столовую? В это время Аурелия обычно сидит у окна."
    jump academy_location

label academy_guild_combat_lesson:
    $ guest_lesson = academy_classroom_lesson("combat")
    if not guest_lesson:
        jump academy_location
    scene academy_classroom_bg
    show expression academy_instructor_art["combat"] as lesson_instructor at guild_companion_position
    show aurelia_dormitory_sprite explaining at day01_partner_position
    show day01_nyra_sprite listening at nyra_courtyard_position
    window auto
    "Инструктор разложил на полу маты. Узкая полоса между ними изображала ручей, два деревянных кружка — мокрые камни."
    day_02_aurelia "Мне велели изобразить ученицу, которая осталась на скользких камнях. Я в этом упражнении очень убедительна. У меня был натурный опыт."
    nyra "Это связано с третьей ступенькой у фонаря?"
    show aurelia_dormitory_sprite confused
    day_02_aurelia "У меня больше одного натурного опыта, Найра."
    hide aurelia_dormitory_sprite
    show expression academy_instructor_art["combat"] as lesson_instructor at day01_partner_position
    academy_instructor "Союзнице нужно дать пройти обратно. Где встанешь?"
    menu (keep_question=True):
        "На сухом берегу, сбоку от пути отхода":
            academy_instructor "Хорошо. Она видит тебя и может отступить."
        "Рядом с союзницей на мокром камне":
            academy_instructor "С камня вам придётся слезать вдвоём. Встань сбоку на берегу и оставь ей проход."
    hide lesson_instructor
    show aurelia_dormitory_sprite warm_smile at day01_partner_enter
    day_02_aurelia "В лесу сделаем так же. Если придётся сражаться, я прикрою тебе отход и смогу тебя подлечить. Если можно просто уйти, уйдём."
    nyra "Мне нравится план, в котором часть плана — возможность его прекратить."
    $ academy_finish_lesson(guest_lesson)
    jump academy_location

label academy_guild_history_lesson:
    $ guest_lesson = academy_classroom_lesson("history")
    if not guest_lesson:
        jump academy_location
    scene academy_classroom_bg
    show expression academy_instructor_art["history"] as lesson_instructor at guild_companion_position
    show day01_momo_sprite thinking at day01_partner_position
    show day01_nyra_sprite curious at nyra_courtyard_position
    window auto
    "На старой карте у переправы виднелись две зарубки. Инструктор предложил отметить короткую дорогу к воротам."
    day01_momo "Я бы нарисовала стрелку прямо на воротах. Чтобы уж точно не перепутать."
    nyra "Когда уже видишь ворота, половину работы стрелка, считай, пропустила."
    hide day01_momo_sprite
    show expression academy_instructor_art["history"] as lesson_instructor at day01_partner_position
    if beginner_forest_stream_passed:
        nyra "В лесу я видела такие зарубки у ручья. Они заметны с воды, когда ищешь дорогу обратно."
        academy_instructor "Так и есть. Эти метки ставили со стороны возвращения. Передайте карту дальше."
    else:
        academy_instructor "Метки ставили на развилке со стороны возвращения. Запомните их расположение и поищите, если будете проходить мимо ручья."
    hide lesson_instructor
    show day01_momo_sprite proud at day01_partner_enter, sprite_happy
    day01_momo "Хорошо. Стрелку на нашей двери я всё равно нарисую. Если опоздаю к ужину, буду знать, кого будить."
    $ academy_finish_lesson(guest_lesson)
    if calendar_elapsed_days() == 2 and quest_current(guild_herb_order) and not quest_completed(guild_herb_order):
        hide day01_momo_sprite
        hide lesson_instructor
        show aurelia_dormitory_sprite greeting at day01_partner_enter
        day_02_aurelia "Найра, давай поторопимся, пока ходит автобус! Открой глобальную карту и нажми на главные ворота."
        $ guild_gate_tutorial = True
    jump academy_location
