define day_02_breakfast_ingredients = ("bread", "jam")

default day_02_breakfast_given = False
default day_02_breakfast_cooked = False
default day_02_breakfast_slots = (None, None, None, None)

init python:
    def day_02_give_breakfast_ingredients(amount=2):
        global day_02_breakfast_given
        if day_02_breakfast_given:
            return

        # Give enough for the lesson and one more recipe at the shared kitchen.
        for item_id in day_02_breakfast_ingredients:
            inventory_add(item_id, amount, allow_overflow=True)
        day_02_breakfast_given = True

    def day_02_breakfast_available_amount(index, item_id):
        reserved = day_02_breakfast_slots.count(item_id) - (day_02_breakfast_slots[index] == item_id)
        return max(0, inventory_count(item_id) - reserved)

    def day_02_set_breakfast_slot(index, item_id):
        global day_02_breakfast_slots
        if item_id is not None and not day_02_breakfast_available_amount(index, item_id):
            return
        day_02_breakfast_slots = day_02_breakfast_slots[:index] + (item_id,) + day_02_breakfast_slots[index + 1:]
        renpy.retain_after_load()

    def day_02_breakfast_recipe_ready():
        selected = sorted(item_id for item_id in day_02_breakfast_slots if item_id is not None)
        return tuple(selected) == day_02_breakfast_ingredients and all(
            inventory_has(item_id) for item_id in day_02_breakfast_ingredients
        )

    def day_02_cook_breakfast(tutorial=False):
        global day_02_breakfast_slots
        if not day_02_breakfast_recipe_ready():
            return False

        resource_slots = inventory["slots"]["resources"]
        previous_slots = resource_slots[:]
        for item_id in day_02_breakfast_ingredients:
            inventory_remove(item_id)
        if not inventory_add("bread_with_jam", allow_overflow=tutorial):
            resource_slots[:] = previous_slots
            return False
        day_02_breakfast_slots = (None,) * len(day_02_breakfast_slots)
        return True


label day_02_morning:
    $ world_state["current_location"] = "dormitory_5"
    scene day01_bg_nyra_room_day
    show screen hud(story_mode=True)
    show day01_nyra_sprite yawning at nyra_courtyard_position
    show day01_momo_sprite curious at day01_partner_position
    with dissolve
    window auto

    day01_momo "Найра, подъём! Если поторопимся, ещё успеем позавтракать до занятий."
    nyra "Уже утро? Я только на минутку закрыла глаза."
    day01_momo "Это было вчера вечером."
    show day01_nyra_sprite surprised
    nyra "Я знала, что кровать слишком удобная. Так, где тут умыться?"
    day01_momo "За мной. Я покажу короткий путь."

    $ world_state["current_location"] = "dormitory_5_bathroom"
    scene day01_bg_dormitory_05_bathroom
    with dissolve
    "Найра плеснула на лицо холодной водой и сразу перестала зевать."
    nyra "Вот теперь я проснулась. А теперь где тут завтрак?"
    day01_momo "На кухне. Пойдём, пока чайник ещё горячий."

    $ world_state["current_location"] = "dormitory_5_kitchen"
    scene day01_bg_dormitory_05_kitchen
    show day01_nyra_sprite thinking at nyra_courtyard_position
    show day01_momo_sprite curious at day01_partner_position
    with dissolve

    nyra "Стоп. Кажется, мой завтрак всё ещё в магазине."
    day01_momo "Возьми хлеб и варенье. Хватит на завтрак и ещё на одну порцию, когда захочешь приготовить сама."
    $ day_02_give_breakfast_ingredients()
    day01_momo "Нажми на слот столика, и откроется сумка. Выбери из неё хлеб для одного слота и варенье для другого. Остальные оставь пустыми и нажми «Приготовить»."

label day_02_breakfast_at_counter:
    menu:
        "Открыть кухонный столик":
            window hide
            call screen day_02_breakfast_cooking
            window auto

    if _return != "cook" or not day_02_cook_breakfast(tutorial=True):
        jump day_02_breakfast_at_counter
    $ day_02_breakfast_cooked = True

    show day01_nyra_sprite happy
    nyra "Готово! Варенье даже осталось на хлебе."
    day01_momo "Теперь открой инвентарь, нажми на хлеб с вареньем и выбери «Употребить»."

label day_02_breakfast_eating:
    menu:
        "Открыть инвентарь":
            window hide
            call screen nyra_inventory(tutorial_food="bread_with_jam")
            window auto

    if not _return:
        jump day_02_breakfast_eating

    nyra "М-м, вкусно. Теперь можно и на занятия."
    day01_momo "Пойдём. Если поторопимся, ещё успеем занять места."

    $ world_state["current_location"] = "academy_courtyard"
    scene day01_bg_academy_main_square
    show day01_nyra_sprite neutral at nyra_courtyard_position
    show day01_momo_sprite curious at day01_partner_position
    with dissolve
    "На площади уже собирались студенты. Момо махнула Найре, и они вместе пересекли двор."
    day01_momo "Вон главный корпус. Держись рядом, пока я не свернула за второй порцией варенья."

    $ world_state["current_location"] = "academy_hall"
    scene day01_bg_academy_main_hall
    show day01_nyra_sprite relieved at nyra_courtyard_position
    show day01_momo_sprite curious at day01_partner_position
    with dissolve
    nyra "Дошли. И даже раньше звонка."
    day01_momo "Класс в левом корпусе. Я займу нам места, увидимся на занятиях!"

    $ calendar_set_hour(academy_lesson_hours[0][0])
    hide screen hud
    jump academy_location


label dormitory_5_cook:
    $ day_02_breakfast_slots = (None,) * len(day_02_breakfast_slots)
    while True:
        call screen day_02_breakfast_cooking(tutorial=False)
        if _return != "cook":
            jump academy_location
        if day_02_cook_breakfast():
            $ renpy.notify(_("Приготовлено: хлеб с вареньем."))
        else:
            $ renpy.notify(_("В сумке нет места для готового блюда."))


screen day_02_breakfast_cooking(tutorial=True):
    modal True
    zorder 150
    default wrong_recipe = False
    default ingredient_slot = None

    if ingredient_slot is None:
        key "game_menu" action Return("close")
        use day_02_breakfast_counter(wrong_recipe, tutorial)
    else:
        key "game_menu" action SetScreenVariable("ingredient_slot", None)
        use day_02_breakfast_ingredient_picker(ingredient_slot)


screen day_02_breakfast_counter(wrong_recipe, tutorial):
    add "gui/overlay/confirm.png"

    frame:
        align (0.5, 0.5)
        xsize 1540
        padding (52, 40)
        background Frame(inventory_art + "inventory_panel.png", 85, 85)

        vbox:
            xalign 0.5
            spacing 26

            text _("Кухонный столик") xalign 0.5 size 56 color "#FFF1C1"
            text _("Выбери слот, чтобы взять ингредиент из сумки.\nНужны один хлеб, одно варенье и два пустых слота."):
                xalign 0.5
                text_align 0.5
                size 38
                color "#E9DCEF"

            hbox:
                xalign 0.5
                spacing 32

                for index, item_id in enumerate(day_02_breakfast_slots):
                    $ ingredient_name = renpy.translate_string(item_database[item_id]["name"] if item_id else _("Пусто"))
                    button:
                        id ("breakfast_slot_" + str(index))
                        xysize (inventory_slot_size, inventory_slot_size)
                        padding (0, 0)
                        background Transform(inventory_art + "slot_idle.png", xysize=(inventory_slot_size, inventory_slot_size))
                        hover_background Transform(inventory_art + "slot_hover.png", xysize=(inventory_slot_size, inventory_slot_size))
                        alt renpy.translate_string(_("Слот {index}: {ingredient}")).format(index=index + 1, ingredient=ingredient_name)
                        action SetScreenVariable("ingredient_slot", index)

                        if item_id:
                            fixed:
                                use inventory_slot((item_id, 1), show_drag_handle=False, show_amount=False)
                        else:
                            text _("Пусто") align (0.5, 0.5) size 34 color "#CBB3CF"

            fixed:
                xysize (1360, 60)
                if wrong_recipe:
                    text (_("Момо: Один хлеб, одно варенье. Два других слота оставь пустыми.") if tutorial else _("Для хлеба с вареньем нужны один хлеб, одно варенье и два пустых слота.")):
                        align (0.5, 0.5)
                        text_align 0.5
                        size 35
                        color "#FFC1CF"

            hbox:
                xalign 0.5
                spacing 18

                textbutton _("Приготовить"):
                    id "breakfast_cook"
                    style "cooking_button"
                    action If(day_02_breakfast_recipe_ready(), Return("cook"), SetScreenVariable("wrong_recipe", True))
                textbutton _("Закрыть"):
                    id "breakfast_close"
                    style "cooking_button"
                    action Return("close")


screen day_02_breakfast_ingredient_picker(slot_index):
    $ ingredients = [item_id for item_id, item in item_database.items() if item.get("cooking_ingredient") and inventory_has(item_id)]
    $ slot_number = slot_index + 1

    add "gui/overlay/confirm.png"

    fixed:
        align (0.5, 0.5)
        xysize inventory_panel_size
        add Transform(inventory_art + "inventory_panel.png", xysize=inventory_panel_size)

        text _("Ингредиенты в сумке") xalign 0.5 ypos 56 size 48 color "#FFF1C1"
        text _("Слот [slot_number]") xalign 0.5 ypos 140 size 36 color "#E9DCEF"

        viewport:
            id "breakfast_ingredient_grid"
            pos inventory_grid_pos
            xysize inventory_grid_size
            child_size (inventory_grid_size[0], max(inventory_grid_size[1], ((len(ingredients) + 1) // 2) * inventory_slot_step[1]))
            mousewheel True
            draggable True

            fixed:
                for index, item_id in enumerate(ingredients):
                    $ available = day_02_breakfast_available_amount(slot_index, item_id)
                    $ ingredient_name = renpy.translate_string(item_database[item_id]["name"])
                    button:
                        pos inventory_slot_position(index)
                        xysize (inventory_slot_size, inventory_slot_size)
                        padding (0, 0)
                        background Transform(inventory_art + "slot_idle.png", xysize=(inventory_slot_size, inventory_slot_size))
                        hover_background Transform(inventory_art + "slot_hover.png", xysize=(inventory_slot_size, inventory_slot_size))
                        alt ingredient_name
                        sensitive (available > 0)
                        action [Function(day_02_set_breakfast_slot, slot_index, item_id), SetScreenVariable("wrong_recipe", False), SetScreenVariable("ingredient_slot", None)]
                        fixed:
                            use inventory_slot((item_id, available), show_drag_handle=False)

        if len(ingredients) > 6:
            vbar:
                style "nyra_inventory_scrollbar"
                pos (709, 210)
                xysize (36, 660)
                value YScrollValue("breakfast_ingredient_grid")

        if not ingredients:
            text _("В сумке нет ингредиентов.") xalign 0.5 ypos 400 size 36 color "#E9DCEF"

        hbox:
            xalign 0.5
            yalign 1.0
            yoffset -48
            spacing 16

            textbutton _("Очистить слот"):
                id "breakfast_clear_slot"
                style "cooking_button"
                sensitive (day_02_breakfast_slots[slot_index] is not None)
                action [Function(day_02_set_breakfast_slot, slot_index, None), SetScreenVariable("wrong_recipe", False), SetScreenVariable("ingredient_slot", None)]
            textbutton _("Назад"):
                id "breakfast_picker_back"
                style "cooking_button"
                action SetScreenVariable("ingredient_slot", None)


style cooking_button is button:
    xysize (344, 108)
    padding (40, 10)
    idle_background Transform("gui/confirm/button_idle.png", xysize=(344, 108))
    hover_background Transform("gui/confirm/button_hover.png", xysize=(344, 108))
    insensitive_background Transform("gui/confirm/button_idle.png", xysize=(344, 108), alpha=0.5)

style cooking_button_text is button_text:
    align (0.5, 0.5)
    size 30
    color "#FFF1C1"
    hover_color "#FFFFFF"
    insensitive_color "#B6A5BF"
    outlines [(2, "#21152B", 0, 0)]
