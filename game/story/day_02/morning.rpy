define day_02_breakfast_ingredients = ("bread", "jam")

default day_02_breakfast_given = False
default day_02_breakfast_cooked = False
default day_02_breakfast_slots = (None, None, None, None)
default kitchen_active_recipe = None

init python:
    def day_02_give_breakfast_ingredients(amount=2):
        global day_02_breakfast_given
        if day_02_breakfast_given:
            return

        # Give enough for the lesson and one more recipe at the shared kitchen.
        inventory_add("bread", amount, allow_overflow=True)
        inventory_add("jam", allow_overflow=True)
        day_02_breakfast_given = True

    def day_02_breakfast_available_amount(index, item_id):
        reserved = day_02_breakfast_slots.count(item_id) - (day_02_breakfast_slots[index] == item_id)
        return max(0, inventory_ingredient_portions(item_id) - reserved)

    def day_02_set_breakfast_slot(index, item_id):
        global day_02_breakfast_slots
        if item_id is not None and not day_02_breakfast_available_amount(index, item_id):
            return
        day_02_breakfast_slots = day_02_breakfast_slots[:index] + (item_id,) + day_02_breakfast_slots[index + 1:]
        renpy.retain_after_load()

    def kitchen_has_ingredients(ingredients):
        return all(inventory_ingredient_portions(item_id) >= ingredients.count(item_id)
                   for item_id in set(ingredients))

    def kitchen_selected_dish(tutorial=False):
        ingredients = tuple(item_id for item_id in day_02_breakfast_slots if item_id)
        if not ingredients or not kitchen_has_ingredients(ingredients):
            return None
        if tutorial:
            return "bread_with_jam" if tuple(sorted(ingredients)) == day_02_breakfast_ingredients else None
        return next((dish for dish, recipe in kitchen_recipes.items() if sorted(ingredients) == sorted(recipe)),
                    "spoiled_food")

    def kitchen_select_recipe(dish, retain=True):
        global day_02_breakfast_slots, kitchen_active_recipe
        if not kitchen_knows_recipe(dish):
            return
        kitchen_active_recipe = dish
        ingredients = kitchen_recipes[dish]
        remaining = {item_id: inventory_ingredient_portions(item_id) for item_id in set(ingredients)}
        slots = []
        for item_id in ingredients:
            if remaining[item_id] > 0:
                slots.append(item_id)
                remaining[item_id] -= 1
            else:
                slots.append(None)
        day_02_breakfast_slots = tuple(slots) + (None,) * (4 - len(slots))
        if retain:
            renpy.retain_after_load()

    def day_02_cook_breakfast(tutorial=False, quality=100):
        global day_02_breakfast_slots
        dish = kitchen_selected_dish(tutorial)
        if not dish:
            return False

        if quality <= 30:
            if tutorial:
                return False
            dish = "spoiled_food"
        resource_slots = inventory["slots"]["resources"]
        previous_slots = resource_slots[:]
        for item_id in day_02_breakfast_slots:
            if item_id is not None:
                inventory_take_portion(item_id)
        if not inventory_add(dish, allow_overflow=tutorial, food_quality=quality):
            resource_slots[:] = previous_slots
            return False
        day_02_breakfast_slots = (None,) * len(day_02_breakfast_slots)
        if dish != "spoiled_food":
            if not kitchen_knows_recipe(dish):
                kitchen_learned_recipes[dish] = True
            craft_gain("cooking")
            kitchen_recipe_successes[dish] = kitchen_recipe_successes.get(dish, 0) + 1
            quest_event("cook", dish)
        return dish


label day_02_morning:
    $ world_state["current_location"] = "dormitory_5"
    scene day01_bg_nyra_room_day
    show screen hud(story_mode=True)
    show day01_nyra_sprite yawning at nyra_courtyard_position
    with dissolve
    window auto

    $ day01_play_sound("audio/sfx/door_knock.ogg")
    "Момо дважды постучала в дверь."
    show day01_momo_sprite curious at day01_partner_position
    day01_momo "Найра, подъём! Если поторопимся, ещё успеем позавтракать до занятий."
    nyra "Уже утро? Я только на минутку закрыла глаза."
    day01_momo "Это было вчера вечером."
    show day01_nyra_sprite surprised
    nyra "Я знала, что кровать слишком удобная. Так, где тут умыться?"
    day01_momo "Сначала выйди в коридор. Я отмечу дверь, а дальше покажу, куда свернуть."
    $ momo_morning_stage = "wash"
    $ momo_morning_mistakes = 0
    $ energy_spend(3)
    $ quest_begin_story("momo_morning_wash")
    hide screen hud
    jump academy_location


# Keep the original scene labels as return points for older saves.
label day_02_breakfast_at_counter:
    menu:
        "Открыть кухонный столик":
            window hide
            call screen day_02_breakfast_cooking
            window auto

    if _return != "cook":
        jump day_02_breakfast_at_counter
    $ kitchen_timing_session = KitchenTiming(tutorial=True)
    call screen kitchen_timing(kitchen_timing_session)
    if not day_02_cook_breakfast(tutorial=True, quality=_return):
        $ renpy.notify(_("Для завтрака нужно больше 30%. Попробуй ещё раз."))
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
    if momo_morning_stage == "cook":
        jump momo_morning_cook
    $ kitchen_open = True
    $ kitchen_dish = kitchen_active_recipe if kitchen_knows_recipe(kitchen_active_recipe) else kitchen_starter_recipes[0]
    while True:
        call screen kitchen_workspace(kitchen_dish)
        $ kitchen_command, kitchen_dish = _return
        if kitchen_command == "close":
            $ kitchen_open = False
            jump academy_location
        if kitchen_command == "experiment":
            $ day_02_breakfast_slots = (None,) * len(day_02_breakfast_slots)
            call screen day_02_breakfast_cooking(tutorial=False, freeform=True)
            if _return == "cook" and kitchen_selected_dish():
                call kitchen_finish_attempt(kitchen_selected_dish(), use_recipe=False) from kitchen_after_experiment
            $ day_02_breakfast_slots = (None,) * len(day_02_breakfast_slots)
        elif kitchen_knows_recipe(kitchen_dish) and kitchen_has_ingredients(kitchen_recipes[kitchen_dish]):
            call kitchen_finish_attempt(kitchen_dish, automatic=(kitchen_command == "auto")) from kitchen_after_recipe_attempt

label kitchen_finish_attempt(dish, automatic=False, use_recipe=True):
    $ kitchen_preparation = KitchenPreparation(dish, use_recipe)
    if dish == "spoiled_food":
        $ kitchen_result_quality = 0
    elif automatic and kitchen_mastery(dish) == 3:
        $ kitchen_result_quality = 100
    else:
        $ kitchen_timing_session = KitchenTiming()
        call screen kitchen_timing(kitchen_timing_session)
        $ kitchen_result_quality = _return
    $ prepared_dish = kitchen_preparation.finish(kitchen_result_quality)
    if prepared_dish == "spoiled_food":
        $ renpy.notify(_("Блюдо испортилось."))
    elif prepared_dish:
        $ prepared_name = renpy.translate_string(item_database[prepared_dish]["name"])
        $ renpy.notify(renpy.translate_string(_("Приготовлено: {dish} · {quality}%")).format(dish=prepared_name, quality=kitchen_result_quality))
    else:
        $ renpy.notify(_("В сумке нет места для готового блюда."))
    return


screen day_02_breakfast_cooking(tutorial=True, freeform=False):
    modal True
    zorder 150
    default wrong_recipe = False
    default ingredient_slot = None
    default recipe_book = False

    if recipe_book:
        key "game_menu" action SetScreenVariable("recipe_book", False)
        use kitchen_recipe_book
    elif ingredient_slot is None:
        key "game_menu" action Return("close")
        use day_02_breakfast_counter(wrong_recipe, tutorial, freeform)
    else:
        key "game_menu" action SetScreenVariable("ingredient_slot", None)
        use day_02_breakfast_ingredient_picker(ingredient_slot)


screen day_02_breakfast_counter(wrong_recipe, tutorial, freeform=False):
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
            text (_("Выбери слот, чтобы взять ингредиент из сумки.\nНужны один хлеб, одно варенье и два пустых слота.") if tutorial else _("Выбери ингредиенты из сумки или заполни слоты по рецепту.")):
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

            $ dish = kitchen_selected_dish(tutorial)
            if wrong_recipe or (not tutorial and dish and dish != kitchen_active_recipe):
                fixed:
                    xysize (1360, 60)
                    $ preview = _("Момо: Один хлеб, одно варенье. Два других слота оставь пустыми.") if tutorial else item_database[dish]["name"] if dish else _("Добавь ингредиенты из сумки.")
                    text preview:
                        align (0.5, 0.5)
                        text_align 0.5
                        size 35
                        color "#FFC1CF"

            if not tutorial and not freeform and kitchen_active_recipe:
                $ active_dish = renpy.translate_string(item_database[kitchen_active_recipe]["name"])
                $ purchasable, unavailable, cost = kitchen_missing_purchase(kitchen_active_recipe)
                text _("Рецепт · [active_dish]") xalign 0.5 size 35 color "#FFD992"
                if unavailable:
                    $ missing_line = renpy.translate_string(_("Нет в продаже · {items}")).format(items=forge_ingredient_text(unavailable.items()))
                    text missing_line xalign 0.5 size 28 color "#FFC1CF"
                hbox:
                    xalign 0.5
                    spacing 18
                    textbutton _("Автозаполнение"):
                        id "kitchen_quick_fill"
                        style "cooking_button"
                        action Function(kitchen_select_recipe, kitchen_active_recipe)
                    if purchasable:
                        $ price_text = renpy.translate_string(_("Докупить за {cost} зол.")).format(cost=cost)
                        textbutton price_text:
                            id "kitchen_purchase_missing"
                            style "cooking_button"
                            sensitive (inventory["gold"] >= cost)
                            action Function(kitchen_purchase_missing, kitchen_active_recipe)

            hbox:
                xalign 0.5
                spacing 18

                textbutton _("Приготовить"):
                    id "breakfast_cook"
                    style "cooking_button"
                    action If(dish, Return("cook"), SetScreenVariable("wrong_recipe", True))
                if not tutorial and not freeform:
                    textbutton _("Рецепты"):
                        id "kitchen_recipes"
                        style "cooking_button"
                        action SetScreenVariable("recipe_book", True)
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
                        id ("breakfast_ingredient_" + item_id)
                        pos inventory_slot_position(index)
                        xysize (inventory_slot_size, inventory_slot_size)
                        padding (0, 0)
                        background Transform(inventory_art + "slot_idle.png", xysize=(inventory_slot_size, inventory_slot_size))
                        hover_background Transform(inventory_art + "slot_hover.png", xysize=(inventory_slot_size, inventory_slot_size))
                        alt ingredient_name
                        sensitive (available > 0)
                        action [Function(day_02_set_breakfast_slot, slot_index, item_id), SetScreenVariable("wrong_recipe", False), SetScreenVariable("ingredient_slot", None)]
                        fixed:
                            use inventory_slot((item_id, 1), show_drag_handle=False, amount_label="×{}".format(available))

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


screen kitchen_recipe_book():
    $ recipes = [(dish, ingredients, kitchen_has_ingredients(ingredients)) for dish, ingredients in kitchen_recipes.items() if kitchen_knows_recipe(dish)]
    add "gui/overlay/confirm.png"
    fixed:
        align (0.5, 0.5)
        xysize (1740, 1160)
        add Frame(inventory_art + "inventory_panel.png", 85, 85)
        text _("Рецепты") xalign 0.5 ypos 48 size 56 color "#FFF1C1"
        text _("Свитки из подземелий можно изучить в сумке.") xalign 0.5 ypos 111 size 26 color "#E0C9EB"
        viewport:
            pos (76, 150)
            xysize (1588, 800)
            mousewheel True
            draggable True
            scrollbars "vertical"
            vbox:
                spacing 14
                for dish, ingredients, available in sorted(recipes, key=lambda recipe: not recipe[2]):
                    $ ingredients_text = forge_ingredient_text(kitchen_recipe_amounts(dish).items())
                    frame:
                        xfill True
                        padding (18, 12)
                        background Solid("#302039")
                        hbox:
                            spacing 22
                            vbox:
                                xsize 1100
                                spacing 6
                                text item_database[dish]["name"] size 36 color "#FFF1C1"
                                text ingredients_text size 28 color "#E0C9EB"
                                text food_bonus_text(dish) size 26 color "#E9B2FF"
                            textbutton _("Выбрать"):
                                id ("kitchen_recipe_" + dish)
                                style "cooking_button"
                                yalign 0.5
                                action [Function(kitchen_select_recipe, dish), SetScreenVariable("recipe_book", False), SetScreenVariable("wrong_recipe", False)]
        textbutton _("Назад"):
            id "kitchen_recipes_back"
            align (0.5, 1.0)
            yoffset -50
            style "cooking_button"
            action SetScreenVariable("recipe_book", False)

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
