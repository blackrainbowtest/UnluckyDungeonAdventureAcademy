define web_quiz = {
    "monsters": (_("Что изменит паутина на ногах у разведчика?"), _("Он будет ходить реже."), _("Он потеряет ману."), _("Его броня станет слабее."), _("Нити сковывают движения и снижают скорость на три.")),
    "magic": (_("У союзника осталось мало здоровья, но тебе нужно атаковать. Как успеть оба действия?"), _("Исцелить навыком и ударить оружием."), _("Дважды ударить."), _("Поставить блок и ударить."), _("Исцеление тратит дополнительное действие, а удар — основное.")),
    "orientation": (_("На тропе натянута нить. Как предупредить следующий отряд?"), _("Нанести ловушку и обход на карту."), _("Сорвать все указатели."), _("Отметить только конец пути."), _("Путнику нужны и границы опасности, и безопасная дорога.")),
    "alchemy": (_("Что проверяют перед варкой, когда ингредиенты уже лежат на столе?"), _("Наличие инструментов."), _("Уровень меча."), _("Место в строю."), _("Для простого настоя нужны ступка и котелок.")),
    "combat": (_("Куда поставить бойца со щитом, чтобы увеличить защиту?"), _("В передний ряд."), _("В средний ряд."), _("В тыл."), _("Передняя линия даёт три единицы физической защиты.")),
    "history": (_("Зачем первые дозорные сохраняли отчёты о вылазках?"), _("Чтобы следующие отряды знали об опасностях."), _("Чтобы заменить карту."), _("Чтобы отменить разведку."), _("Вчерашний отчёт помогает подготовиться, хотя лес меняется.")),
}

label web_lesson(slot):
    show nyra thinking at nyra_courtyard_position
    $ web_subject = academy_weekly_schedule[calendar_weekday()][slot]
    $ web_start,web_end = academy_lesson_hours[slot]
    $ calendar_set_hour(web_start)
    $ web_topic = academy_subject_names[web_subject]
    "Урок [web_start]:00 · [web_topic!t]"
    $ web_question = web_quiz[web_subject]
    $ web_options = [(web_question[i],i) for i in (1,2,3)]
    $ renpy.random.shuffle(web_options)
    menu (lesson=True, question=renpy.translate_string(web_question[0])):
        "[web_options[0][0]!t]":
            $ web_answer = web_options[0][1]
        "[web_options[1][0]!t]":
            $ web_answer = web_options[1][1]
        "[web_options[2][0]!t]":
            $ web_answer = web_options[2][1]
    if web_answer == 1:
        "Верно! [web_question[4]!t]"
        $ notify_player_level(gain_player_exp(4)[1])
    else:
        "Разберём на примере. [web_question[4]!t]"
    $ academy_finish_lesson((web_start,web_end,web_subject))
    return

label web_morning:
    if not academy_weekly_schedule[calendar_weekday()]:
        nyra "Сегодня выходной. Встречаемся в первый учебный день."
        jump academy_location_hud
    if game_calendar["hour"]>=9:
        nyra "Мы пропустили утренний сбор. Договорюсь с девочками на следующее учебное утро."
        $ web_day = calendar_elapsed_days()
        jump academy_location_hud
    window auto
    show momo waving at partner_position
    momo "Вставай, гроза восьминогих! У нас горячая вода, пока соседи не проснулись."
    $ exit_scene_sprites()
    scene expression day01_background("dormitory_05_bathroom", _("Душевые и туалеты"))
    menu:
        "Принять душ вместе с Момо":
            call shower_interlude from momo_shower_return
            $ _energy_fill("regular",2)
            $ outings_since_shower = 0
            nyra "Вот теперь я проснулась. И почему от тебя пахнет орехами?"
    scene expression day01_background("dormitory_05_kitchen", _("Кухня"))
    show momo presenting at partner_position
    momo "Я их с ярмарки берегла. Горные орехи, масло, овёс… Бабушка такую кашу варила перед дальней дорогой." id momo_shower_return_e8053841
    momo "Сыпь по щепотке, я считаю. Нужно пять попаданий в зелёное. Видишь, полоска сужается? Промахнёшься — ещё разок." id momo_shower_return_335e7a49
    $ kitchen_learned_recipes["walnut_porridge"] = True
    python:
        for ingredient in kitchen_recipes["walnut_porridge"]:
            inventory_add(ingredient,allow_overflow=True)
    $ web_timing = GuildBreakfastTiming()
    call screen kitchen_timing(web_timing)
    $ kitchen_select_recipe("walnut_porridge")
    $ web_dish = day_02_cook_breakfast(quality=_return,story_meal=True)
    if web_dish == "walnut_porridge" and inventory_has(web_dish):
        window hide
        call screen nyra_inventory(tutorial_food="walnut_porridge")
        window auto
    $ satiety_change("momo",food_satiety_points("walnut_porridge"))
    show momo eating
    momo "Ты оставила мне самую хрустящую корочку!"
    nyra "Ты же её с краешка ложкой подкапывала. На всю кухню слышно было." id momo_shower_return_50056faf
    $ exit_scene_sprites()
    scene expression day01_background("academy_classroom", _("Класс"))
    $ world_state["current_location"] = "academy_classroom"
    $ quest_visit("academy_classroom")
    call web_lesson(0)
    call web_lesson(1)
    scene expression day01_background("dining_hall", _("Столовая"))
    $ world_state["current_location"] = "dining_hall"
    $ quest_visit("dining_hall")
    $ renpy.notify(academy_take_free_lunch(tutorial=True))
    show aurelia warm_smile at partner_position
    show momo smile at guild_companion_position
    aurelia "Я заняла стол у окна. Смотрите, воробей опять принёс своей подруге крошку."
    momo "Уже третью. Кажется, это серьёзно."
    nyra "А ты утром принесла мне орехи. Мне тоже пора вить гнездо?"
    show momo giggling
    momo "Только если в нём будет место для нас троих."
    aurelia "И полка. Без полки я никуда."
    $ exit_scene_sprites()
    scene expression day01_background("academy_classroom", _("Класс"))
    $ world_state["current_location"] = "academy_classroom"
    $ quest_visit("academy_classroom")
    call web_lesson(2)
    $ world_state["current_location"] = "academy_hall"
    scene expression day01_background("academy_main_hall", _("Главный холл академии"))
    show aurelia greeting at partner_position
    show momo confident at guild_companion_position
    $ web_invite()
    $ web_stage = "brief"
    aurelia "Мы в твоём отряде, Найра. Я прикрою вас обеих."
    momo "Сначала к Лириэль! Без её подписи нас и за ворота не пустят."
    jump academy_location
