screen kitchen_workspace(initial_dish):
    modal True
    zorder 155
    default dish = initial_dish
    default purchase = None
    $ item = item_database[dish]
    $ ingredients = kitchen_recipe_amounts(dish)
    $ available, unavailable, cost = kitchen_missing_purchase(dish)
    $ ready = kitchen_has_ingredients(kitchen_recipes[dish])
    $ cancel = SetScreenVariable("purchase", None) if purchase else Return(("close", dish))
    key "game_menu" action cancel
    add "gui/overlay/confirm.png"

    fixed:
        align (0.5, 0.5)
        xysize (2020, 1210)
        add Frame(inventory_art + "inventory_panel.webp", 85, 85)
        text _("Готовка") xalign 0.5 ypos 57 size 54 color "#FFF1C1"
        textbutton _("Закрыть"):
            id "kitchen_close"
            style "cooking_button"
            pos (1700, 58)
            action Return(("close", dish))

        if not purchase:
            textbutton _("Эксперимент"):
                id "kitchen_experiment"
                style "cooking_button"
                pos (88, 58)
                action Return(("experiment", dish))
            fixed:
                pos (92, 169)
                xysize (705, 805)
                add Solid("#211429")
                if renpy.loadable("images/ui/kitchen/station.webp"):
                    add Transform("images/ui/kitchen/station.webp", xysize=(705, 805), fit="contain")
                if renpy.loadable("images/ui/kitchen/pot.webp"):
                    add Transform("images/ui/kitchen/pot.webp", xysize=(455, 410), fit="contain") align (0.5, 0.44)
                else:
                    use kitchen_item_picture(dish, 370, (0.5, 0.44))
                text (_("Можно приготовить") if ready else _("Нужны ингредиенты")):
                    align (0.5, 0.88)
                    size 36
                    color ("#B9E6AC" if ready else "#FFC3AE")

            viewport:
                pos (846, 165)
                xysize (1070, 810)
                mousewheel True
                draggable True
                scrollbars "vertical"
                vbox:
                    spacing 14
                    hbox:
                        spacing 25
                        use kitchen_item_picture(dish, 164)
                        vbox:
                            xsize 805
                            spacing 9
                            text renpy.translate_string(item["name"]) size 49 color "#FFF1C1"
                            use kitchen_mastery_stars(dish)
                            text renpy.translate_string(item.get("description", _("Блюдо можно приготовить на общей кухне."))) size 29 color "#E5CBEA"
                    if food_bonus_text(dish):
                        text food_bonus_text(dish) size 29 color "#C7E9B9" xmaximum 1010
                    for ingredient, required in ingredients.items():
                        $ count = inventory_ingredient_portions(ingredient)
                        hbox:
                            yminimum 95
                            spacing 18
                            use kitchen_item_picture(ingredient, 82)
                            text renpy.translate_string(item_database[ingredient]["name"]) xsize 480 yalign 0.5 size 33
                            text "{} / {}".format(count, required) xsize 135 yalign 0.5 size 35:
                                id ("kitchen_amount_" + ingredient)
                                color ("#B9E6AC" if count >= required else "#FF918F")
                            if ingredient in available:
                                textbutton _("Купить"):
                                    id ("kitchen_buy_" + ingredient)
                                    style "inventory_action_button"
                                    xysize (204, 70)
                                    yalign 0.5
                                    action SetScreenVariable("purchase", (ingredient, kitchen_missing_purchase(dish, ingredient)))
                            elif ingredient in unavailable:
                                text _("Нет у продавца") size 26 color "#FFC3AE" yalign 0.5 xmaximum 220

            hbox:
                align (0.5, 0.94)
                spacing 18
                use kitchen_action("kitchen_recipes", _("Книга рецептов"), "recipes", Show("kitchen_recipe_picker", selected=dish))
                use kitchen_action("kitchen_purchase_missing", _("Купить недостающее"), "buy",
                    SetScreenVariable("purchase", (None, (available, unavailable, cost))), bool(available) and not unavailable)
                use kitchen_action("breakfast_cook", _("Приготовить"), None, Return(("cook", dish)), ready)
                if kitchen_mastery(dish) == 3:
                    use kitchen_action("kitchen_auto", _("Автоготовка"), None, Return(("auto", dish)), ready)
        else:
            $ ingredient, (units, rejected, total) = purchase
            vbox:
                align (0.5, 0.5)
                spacing 25
                text _("Подтвердить покупку") size 48 color "#FFF1C1"
                for key, quantity in units.items():
                    $ price = shop_retail_price(academy_shop_base_prices[key])
                    text renpy.translate_string(_("{item} · {quantity} шт. × {price} золота = {subtotal}")).format(
                        item=renpy.translate_string(item_database[key]["name"]), quantity=quantity, price=price, subtotal=price * quantity) size 37
                text renpy.translate_string(_("Итого: {total} золота")).format(total=total) size 42 color "#FFF1C1"
                hbox:
                    spacing 20
                    textbutton _("Купить"):
                        id "kitchen_confirm_purchase"
                        style "cooking_button"
                        action [Function(kitchen_purchase_missing, dish, ingredient, (units, total)), SetScreenVariable("purchase", None)]
                    textbutton _("Назад") style "cooking_button" action SetScreenVariable("purchase", None)

screen kitchen_recipe_picker(selected):
    modal True
    zorder 160
    key "game_menu" action Hide("kitchen_recipe_picker")
    add "gui/overlay/confirm.png"
    fixed:
        align (0.5, 0.5)
        xysize (2020, 1210)
        add Frame(inventory_art + "inventory_panel.webp", 85, 85)
        text _("Книга рецептов") xpos 100 ypos 168 size 43 color "#E9B2FF"
        $ recipes = [key for key in kitchen_recipes if kitchen_knows_recipe(key)]
        vpgrid:
            cols 4
            pos (100, 250)
            xysize (1820, 806)
            spacing 18
            mousewheel True
            draggable True
            scrollbars "vertical"
            for recipe in recipes:
                button:
                    id ("kitchen_recipe_" + recipe)
                    style "inventory_action_button"
                    xysize (424, 358)
                    selected_background Frame(inventory_art + "slot_hover.webp", 22, 22)
                    selected recipe == selected
                    action [Function(renpy.set_screen_variable, "dish", recipe, screen="kitchen_workspace"), Hide("kitchen_recipe_picker")]
                    vbox:
                        align (0.5, 0.5)
                        spacing 6
                        use kitchen_item_picture(recipe, 180, (0.5, 0.5))
                        text renpy.translate_string(item_database[recipe]["name"]) xsize 380 textalign 0.5 size 32
                        use kitchen_mastery_stars(recipe)
        textbutton _("Назад") align (0.5, 0.95) style "cooking_button" action Hide("kitchen_recipe_picker")


screen kitchen_item_picture(item_id, edge, alignment=(0.0, 0.5)):
    $ art = next((path for path in item_database[item_id].get("icons", {}).values() if renpy.loadable(path)), None)
    fixed:
        align alignment
        xysize (edge, edge)
        add Frame(inventory_art + "slot_idle.webp", 22, 22)
        if art:
            add Transform(art, xysize=(edge - 12, edge - 12), fit="contain") align (0.5, 0.5)
        else:
            text "◇" align (0.5, 0.5) size (edge // 2) color "#BB91C0"

screen kitchen_mastery_stars(dish):
    $ rank = kitchen_mastery(dish)
    hbox:
        spacing 8
        for index in range(3):
            add Transform("images/ui/encyclopedia/star_" + ("filled" if index < rank else "empty") + ".webp", xysize=(42, 42))
        text renpy.translate_string(_("Мастерство {rank}/3")).format(rank=rank) size 28 yalign 0.5

screen kitchen_action(button_id, title, icon, action, enabled=True):
    $ path = "images/ui/kitchen/" + icon + ".webp" if icon else None
    button:
        id button_id
        style "cooking_button"
        sensitive enabled
        action action
        hbox:
            align (0.5, 0.5)
            spacing 12
            if path and renpy.loadable(path):
                add Transform(path, xysize=(42, 42)) yalign 0.5
            text title yalign 0.5 text_align 0.5 size 29 color ("#FFF1C1" if enabled else "#B6A5BF")
