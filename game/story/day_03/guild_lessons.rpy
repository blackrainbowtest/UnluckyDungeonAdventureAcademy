label academy_guild_alchemy_lesson:
    $ guest_lesson = academy_classroom_lesson("alchemy")
    if not guest_lesson:
        jump academy_location
    scene academy_classroom_bg
    $ nyra_meet_character("morvel")
    show morvel neutral at partner_position
    show nyra thinking at nyra_courtyard_position
    window auto
    if "alchemy" in academy_completed_subjects:
        call practice_exchange("alchemy") from practice_alchemy
    else:
        "На подносе лежат два гербарных стебля. К каждому привязана бирка с одной и той же надписью: «Проверить»."
        show morvel teasing at guild_companion_slide
        show momo awkward at partner_enter
        momo "Я бы выбрала левый. Мне кажется, лекарственная трава должна выглядеть… уверенно."
        nyra "А трава справа что сделала такого, чтобы потерять твоё доверие?"
        momo "У неё листья круглые и лоснятся. Как будто она уже знает ответ и не хочет делиться."
        hide momo
        show morvel silverleaf at partner_position
        morvel "Момо, перестань уговаривать левый. Переверни лист. Найра, как узнаешь серебролист?" id academy_guild_alchemy_lesson_51e599f8
        $ lesson_flip = renpy.random.choice((False, True))
        menu (keep_question=True, lesson=True, reverse_answers=lesson_flip):
            "Парные листья с серебристой нижней стороной":
                show morvel smile
                morvel "Годится. А теперь срежь так, чтобы через месяц мне было на чём учить следующий класс." id academy_guild_alchemy_lesson_05f9b27e
            "Круглые листья по одному вдоль стебля":
                morvel "Проведи пальцем снизу. Чувствуешь серебристый пушок? А теперь посмотри, как растут листья. Парами." id academy_guild_alchemy_lesson_6342e976
                show nyra curious
                nyra "А я чуть не нарвала в приют вот этого…" id academy_guild_alchemy_lesson_8320e335
        hide morvel
        show momo thinking at partner_enter, sprite_happy
        momo "Корень оставляем. Запомнила. А тот, круглый, в чай можно?" id academy_guild_alchemy_lesson_d3e9d724
        nyra "Момо, я всё ещё собираюсь дожить до обеда." id academy_guild_alchemy_lesson_54109408
    $ academy_finish_lesson(guest_lesson)
    if not quest_current("practice_brew"):
        hide morvel
        call practice_brew_offer from alchemy_loan
    if guild_school_morning_seen and not guild_break_invite_seen and not beginner_forest_first_ride and quest_status(guild_herb_order) in ("accepted", "progress"):
        $ guild_break_invite_seen = True
        show momo happy at partner_position, sprite_happy
        momo "Заглянем в столовую до следующего урока? В это время Аурелия обычно сидит у окна."
    jump academy_location

label academy_guild_combat_lesson:
    $ guest_lesson = academy_classroom_lesson("combat")
    if not guest_lesson:
        jump academy_location
    $ nyra_meet_character("tideborn")
    scene academy_classroom_bg
    show tideborn neutral at guild_companion_position
    show aurelia explaining at partner_position
    show nyra listening at nyra_courtyard_position
    window auto
    if "combat" in academy_completed_subjects:
        hide aurelia
        show tideborn neutral at partner_position
        call practice_exchange("combat") from practice_combat
    else:
        "Капитан Тайдборн разложил на полу маты. Узкая полоса между ними изображала ручей, два деревянных кружка — мокрые камни." id academy_guild_combat_lesson_efe30b4b
        aurelia "Мне велели изобразить ученицу, которая осталась на скользких камнях. Я в этом упражнении очень убедительна. У меня был натурный опыт."
        nyra "Это связано с третьей ступенькой у фонаря?"
        show aurelia confused
        aurelia "У меня больше одного натурного опыта, Найра."
        hide aurelia
        show tideborn neutral at partner_position
        tideborn "Найра, прикрой отход союзницы. Где встанешь?" id academy_guild_combat_lesson_5b9a42fd
        $ lesson_flip = renpy.random.choice((False, True))
        menu (keep_question=True, lesson=True, reverse_answers=lesson_flip):
            "На сухом берегу, сбоку от пути отхода":
                show tideborn approving
                tideborn "Верно. Она видит тебя, а путь к берегу свободен." id academy_guild_combat_lesson_aba7e2c6
            "Рядом с союзницей на мокром камне":
                show tideborn command
                tideborn "Стой! Теперь с камня придётся снимать обеих. На берег, шаг в сторону. Оставь ей проход." id academy_guild_combat_lesson_1c5ef87a
        hide tideborn
        show aurelia warm_smile at partner_enter
        aurelia "В лесу я держу берег. Если заденут, отступай ко мне, подлечу. Только не жди, пока я попрошу дважды." id academy_guild_combat_lesson_85bf6691
        nyra "Если я бегу к тебе с криком, считай, что я всё усвоила." id academy_guild_combat_lesson_64f0b139
    $ academy_finish_lesson(guest_lesson)
    jump academy_location

label academy_guild_history_lesson:
    $ guest_lesson = academy_classroom_lesson("history")
    if not guest_lesson:
        jump academy_location
    scene academy_classroom_bg
    $ nyra_meet_character("cael")
    show cael neutral at guild_companion_position
    show momo thinking at partner_position
    show nyra curious at nyra_courtyard_position
    window auto
    if "history" not in academy_completed_subjects:
        cael "Меня зовут Каэль. Когда я вступил в Орден Бездонного Света, мне первым делом вручили карту. Я держал её вверх ногами." id cael_intro
    elif cael_map_joke:
        show cael smile
        cael "Найра, сегодня карту держишь ты. Если выйдем к кухне, первую победу над голодом делим поровну." id cael_break_27
        $ cael_map_joke = False
    if "history" in academy_completed_subjects:
        hide momo
        show cael map at partner_position
        call practice_exchange("history") from practice_history
    else:
        show cael map
        "На старой карте у переправы виднелись две зарубки. Каэль попросил показать короткую дорогу к воротам." id academy_guild_history_lesson_44579931
        momo "Я бы нарисовала стрелку прямо на воротах. Чтобы уж точно не перепутать."
        nyra "Когда уже видишь ворота, половину работы стрелка, считай, пропустила."
        hide momo
        show cael map at partner_position
        if beginner_forest_stream_passed:
            nyra "В лесу я видела такие зарубки у ручья. Они заметны с воды, когда ищешь дорогу обратно."
            cael "Верно, Найра. Ты заметила то, что я в первый раз пропустил. С берега этих зарубок не видно." id academy_guild_history_lesson_0e434b44
        else:
            cael "Когда дойдёшь до ручья, обернись на развилке. С тропы зарубок не видно, а с воды они укажут путь домой." id academy_guild_history_lesson_f4b2ed91
        show cael smile
        cael "Первую зарубку сделал наш проводник. Вторую, пониже, его дочь. Ей было семь, и из лодки она папину метку не видела." id cael_marks
        cael "С тех пор я прошу самого маленького в отряде проверить дорогу. Момо, доверю тебе карту?" id cael_guide
        hide cael
        show momo proud at partner_enter, sprite_happy
        momo "Хорошо. Стрелку на нашей двери я всё равно нарисую. Если опоздаю к ужину, буду знать, кого будить."
    $ academy_finish_lesson(guest_lesson)
    if not guild_gate_hint_seen and not beginner_forest_first_ride and beginner_forest_can_leave() and quest_completed("academy_story_history"):
        $ guild_gate_hint_seen = True
        hide momo
        show aurelia greeting at partner_enter
        aurelia "Найра, давай поторопимся, пока ходит автобус! Открой глобальную карту и нажми на главные ворота."
        $ guild_gate_tutorial = True
    jump academy_location
