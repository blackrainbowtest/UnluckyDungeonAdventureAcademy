screen day_02_breakfast_cooking(tutorial=True, freeform=False):
    modal True
    zorder 150
    default wrong_recipe = False
    default ingredient_slot = None
    default recipe_book = False

    $ guided = tutorial and (momo_morning_stage == "cook" or quest_status("momo_guild_breakfast") in ("accepted", "progress"))
    $ next_slot = next((index for index, ingredient in enumerate(day_02_breakfast_ingredients) if day_02_breakfast_slots[index] != ingredient), None)
    $ target = ("breakfast_ingredient_" + day_02_breakfast_ingredients[ingredient_slot] if ingredient_slot is not None
                else "breakfast_cook" if next_slot is None else "breakfast_slot_" + str(next_slot)) if guided else None

    if recipe_book:
        key "game_menu" action SetScreenVariable("recipe_book", False)
        use kitchen_recipe_book
    elif ingredient_slot is None:
        key "game_menu" action (Function(tutorial_focus_miss, "day_02_breakfast_cooking", target) if guided else Return("close"))
        use day_02_breakfast_counter(wrong_recipe, tutorial, freeform, target)
    else:
        key "game_menu" action SetScreenVariable("ingredient_slot", None)
        use day_02_breakfast_ingredient_picker(ingredient_slot, target)

    if guided:
        use tutorial_focus("day_02_breakfast_cooking", target)


screen day_02_breakfast_counter(wrong_recipe, tutorial, freeform=False, target=None):
    add "gui/overlay/confirm.png"

    frame:
        align (0.5, 0.5)
        xsize 1540
        padding (52, 40)
        background Frame(inventory_art + "inventory_panel.webp", 85, 85)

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
                        background Transform(inventory_art + "slot_idle.webp", xysize=(inventory_slot_size, inventory_slot_size))
                        hover_background Transform(inventory_art + "slot_hover.webp", xysize=(inventory_slot_size, inventory_slot_size))
                        alt renpy.translate_string(_("Слот {index}: {ingredient}")).format(index=index + 1, ingredient=ingredient_name)
                        sensitive (not target or target == "breakfast_slot_" + str(index))
                        action SetScreenVariable("ingredient_slot", index)

                        if item_id:
                            fixed:
                                use inventory_slot((item_id, 1), show_drag_handle=False, show_amount=False)
                        else:
                            text _("Пусто") align (0.5, 0.5) size 34 color "#CBB3CF"

                        if target == "breakfast_slot_" + str(index):
                            use tutorial_marker(inventory_slot_size // 2)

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
                        $ prices = {item_id: shop_retail_price(academy_shop_base_prices[item_id]) for item_id in purchasable}
                        textbutton price_text:
                            id "kitchen_purchase_missing"
                            style "cooking_button"
                            sensitive (inventory["gold"] >= cost)
                            action Show("shop_purchase_dialog", items=purchasable, prices=prices, total=cost,
                                confirm_id="kitchen_confirm_purchase", purchase=Function(kitchen_purchase_missing, kitchen_active_recipe, None, (purchasable, cost)))

            hbox:
                xalign 0.5
                spacing 18

                textbutton _("Приготовить"):
                    id "breakfast_cook"
                    style "cooking_button"
                    sensitive (not target or target == "breakfast_cook")
                    action If(dish, Return("cook"), SetScreenVariable("wrong_recipe", True))
                if target == "breakfast_cook":
                    use tutorial_marker(20, 40)
                if not tutorial and not freeform:
                    textbutton _("Рецепты"):
                        id "kitchen_recipes"
                        style "cooking_button"
                        action SetScreenVariable("recipe_book", True)
                textbutton _("Закрыть"):
                    id "breakfast_close"
                    style "cooking_button"
                    action (Function(tutorial_focus_miss, "day_02_breakfast_cooking", target) if target else Return("close"))


screen day_02_breakfast_ingredient_picker(slot_index, target=None):
    $ ingredients = [item_id for item_id, item in item_database.items() if item.get("cooking_ingredient") and inventory_has(item_id)]
    $ slot_number = slot_index + 1

    add "gui/overlay/confirm.png"

    fixed:
        align (0.5, 0.5)
        xysize inventory_panel_size
        add Transform(inventory_art + "inventory_panel.webp", xysize=inventory_panel_size)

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
                        background Transform(inventory_art + "slot_idle.webp", xysize=(inventory_slot_size, inventory_slot_size))
                        hover_background Transform(inventory_art + "slot_hover.webp", xysize=(inventory_slot_size, inventory_slot_size))
                        alt ingredient_name
                        sensitive (available > 0 and (not target or target == "breakfast_ingredient_" + item_id))
                        action [Function(day_02_set_breakfast_slot, slot_index, item_id), SetScreenVariable("wrong_recipe", False), SetScreenVariable("ingredient_slot", None)]
                        fixed:
                            use inventory_slot((item_id, 1), show_drag_handle=False, amount_label="×{}".format(available))
                            if target == "breakfast_ingredient_" + item_id:
                                use tutorial_marker(inventory_slot_size // 2)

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
        add Frame(inventory_art + "inventory_panel.webp", 85, 85)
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

style cooking_button is modal_action_button:
    xysize (344, 108)
    padding (12, 6)

style cooking_button:
    variant "touch"
    xysize (430, 136)

style cooking_button_text is modal_action_button_text:
    size 34

style cooking_button_text:
    variant "touch"
    size 40
