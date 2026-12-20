default momo_morning_stage = None
default momo_morning_mistakes = 0

define momo_morning_paths = {
    "wash": ("dormitory_5", "dormitory_5_corridor", "dormitory_5_bathroom"),
    "kitchen": ("dormitory_5_bathroom", "dormitory_5_corridor", "dormitory_5_kitchen"),
    "cafeteria": ("academy_classroom", "academy_left_wing", "dining_hall"),
    "monsters_route": ("dining_hall", "academy_left_wing", "academy_classroom"),
    "class": ("dormitory_5_kitchen", "dormitory_5_corridor", "academy_courtyard",
              "academy_hall", "academy_left_wing", "academy_classroom"),
}

define momo_morning_travel_reminders = {
    "drink": _("Прежде чем уйдём, открой сумку и выпей энергетик."),
    "cook": _("Сначала приготовь завтрак. Нажми на кухонный столик."),
    "eat": _("Перед выходом открой сумку и съешь хлеб с вареньем."),
    "first_lesson": _("Мы уже пришли. Нажми «Посетить урок», когда будешь готова."),
    "magic_lesson": _("Нажми «Посетить урок». Дальше по расписанию основы магии."),
    "cafeteria_lunch": _("Подойди к раздаче за бесплатным обедом."),
    "monsters_lesson": _("Осталось монстроведение. Нажми «Посетить урок»."),

}

init python:
    def momo_morning_arrival(location):
        return {
            ("wash", "dormitory_5_bathroom"): "momo_morning_bathroom",
            ("kitchen", "dormitory_5_kitchen"): "momo_morning_kitchen",
            ("class", "academy_classroom"): "momo_morning_classroom",
            ("cafeteria", "dining_hall"): "day_02_first_cafeteria",
            ("monsters_route", "academy_classroom"): "day_02_return_to_lesson",

        }.get((momo_morning_stage, location))

    def momo_morning_next_location():
        path = momo_morning_paths.get(momo_morning_stage, ())
        location = world_state["current_location"]
        if location in path and location != path[-1]:
            return path[path.index(location) + 1]
        return None

    def momo_morning_hud_target():
        fixed = {
            "first_drink": "hud_inventory", "drink": "hud_inventory", "eat": "hud_inventory",
            "cook": "kitchen_counter", "first_lesson": "academy_visit_lesson",
            "magic_lesson": "academy_visit_lesson", "monsters_lesson": "academy_visit_lesson",
            "cafeteria_lunch": "academy_lunch_buy",
        }.get(momo_morning_stage)
        if fixed:
            return fixed
        if momo_morning_stage:
            next_location = momo_morning_next_location()
            return next((key for key, _, destination, enabled, _ in academy_travel_options(world_state["current_location"])
                         if next_location and destination == next_location and enabled), None)
        if guild_quest_tutorial:
            return "hud_quests"
        if guild_gate_tutorial:
            return "hud_map"

label momo_morning_remind_before_leaving:
    show day01_momo_sprite curious at day01_partner_position
    window auto
    $ morning_travel_reminder = momo_morning_travel_reminders[momo_morning_stage]
    day01_momo "[morning_travel_reminder!t]"
    jump academy_location

label momo_morning_wrong_way:
    $ momo_morning_mistakes += 1
    show day01_momo_sprite worried at day01_partner_position
    window auto
    day01_momo "Найра, внимательнее! Я отметила нужный переход."
    jump academy_location

label momo_morning_bathroom:
    $ momo_morning_stage = "drink"
    $ inventory_add("energy_drink", allow_overflow=True)
    show day01_momo_sprite curious at day01_partner_position
    window auto
    "Найра умылась холодной водой, но всё ещё зевала."
    nyra "Я почти не спала. Всё никак не могла привыкнуть к новой комнате."
    day01_momo "Держи энергетик. Он заполняет одну пустую ячейку энергии. Открой сумку сверху, выбери банку и нажми «Выпить»."
    jump academy_location

label momo_morning_inventory:
    $ momo_morning_item = "energy_drink" if momo_morning_stage == "drink" else "bread_with_jam"
    window hide
    call screen nyra_inventory(tutorial_food=momo_morning_item)
    if not _return:
        jump academy_location
    if momo_morning_stage == "drink":
        $ quest_complete_story("momo_morning_wash")
        $ momo_morning_stage = "kitchen"
        $ momo_morning_mistakes = 0
        $ quest_begin_story("momo_morning_breakfast")
        show day01_momo_sprite curious at day01_partner_position
        window auto
        day01_momo "Взбодрилась? Тогда в общую кухню. Через коридор, я покажу."
    else:
        $ quest_complete_story("momo_morning_breakfast")
        $ momo_morning_stage = "class"
        $ momo_morning_mistakes = 0
        $ quest_begin_story("momo_morning_class")
        show day01_momo_sprite curious at day01_partner_position
        window auto
        day01_momo "На занятия! Выйди через коридор на площадь, зайди в главный корпус и сверни в левое крыло. Там будет класс."
    jump academy_location

label momo_morning_kitchen:
    $ momo_morning_stage = "cook"
    show day01_momo_sprite happy at day01_partner_position
    show day01_nyra_sprite thinking at nyra_courtyard_position
    window auto
    day01_momo "А сейчас я открою тебе великий секрет академической кухни!"
    nyra "У нас сколько минут до занятий?"
    day01_momo "Ладно, короткая версия. Вот хлеб и варенье. Открой кухонный столик, положи их в два разных слота и нажми «Приготовить»."
    $ day_02_give_breakfast_ingredients()
    jump academy_location

label momo_morning_cook:
    window hide
    call screen day_02_breakfast_cooking
    if _return != "cook":
        jump academy_location
    $ kitchen_timing_session = KitchenTiming(tutorial=True)
    call screen kitchen_timing(kitchen_timing_session)
    if not day_02_cook_breakfast(tutorial=True, quality=_return):
        $ renpy.notify(_("Для завтрака нужно больше 30%. Попробуй ещё раз."))
        jump academy_location
    $ day_02_breakfast_cooked = True
    $ calendar_advance_hour()
    $ momo_morning_stage = "eat"
    show day01_momo_sprite happy at day01_partner_position
    window auto
    day01_momo "Готово! Открой сумку, выбери хлеб с вареньем и нажми «Употребить»."
    jump academy_location

label momo_morning_classroom:
    $ keep_lesson_tracking = quest_tracked == "momo_morning_class"
    $ quest_complete_story("momo_morning_class")
    $ quest_begin_story("academy_story_orientation", track=keep_lesson_tracking)
    $ momo_morning_stage = "first_lesson"
    show day01_momo_sprite happy at day01_partner_position
    window auto
    day01_momo "Вот и класс. Успели! Выбирай «Посетить урок», когда будешь готова."
    jump academy_location
