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
            xalign 1.0
            xoffset -88
            ypos 28
            action Return(("close", dish))

        if not purchase:
            textbutton _("Эксперимент"):
                id "kitchen_experiment"
                style "cooking_button"
                pos (88, 28)
                action Return(("experiment", dish))
            fixed:
                pos (92, 169)
                xysize (705, 805)
                clipping True
                add Solid("#211429")
                if renpy.loadable("images/ui/kitchen/station.webp"):
                    add Transform("images/ui/kitchen/station.webp", xysize=(705, 805), fit="cover") align (0.5, 0.5)
                if renpy.loadable("images/ui/kitchen/pot.webp"):
                    add Transform("images/ui/kitchen/pot.webp", xysize=(455, 410), fit="contain") align (0.5, 0.44)
                else:
                    use kitchen_item_picture(dish, 370, (0.5, 0.44))
                text (_("Можно приготовить") if ready else _("Нужны ингредиенты")):
                    align (0.5, 0.88)
                    size 36
                    color ("#B9E6AC" if ready else "#FFC3AE")

            add Solid("#211228", xysize=(1070, 805)) pos (846, 169)
            vbox:
                pos (872, 191)
                xsize 1018
                spacing 14
                hbox:
                    spacing 25
                    use kitchen_item_picture(dish, 164)
                    vbox:
                        xsize 805
                        spacing 9
                        text renpy.translate_string(item["name"]) size 49 color "#FFF1C1"
                        $ rank_label, rank_color = item_rarity(dish)
                        text rank_label size 29 color rank_color
                        use kitchen_mastery_stars(dish)
                        text renpy.translate_string(item.get("description", _("Блюдо можно приготовить на общей кухне."))) size 29 color "#E5CBEA"
                if food_bonus_text(dish):
                    text food_bonus_text(dish) size 29 color "#C7E9B9" xmaximum 1010
                for ingredient, required in ingredients.items():
                    $ count = inventory_ingredient_portions(ingredient)
                    fixed:
                        xysize (1018, 122 if renpy.variant("touch") else 95)
                        add Solid("#301A39")
                        fixed:
                            xysize (83, 122 if renpy.variant("touch") else 95)
                            xpos 9
                            use kitchen_item_picture(ingredient, 78)
                        text renpy.translate_string(item_database[ingredient]["name"]) xpos 105 yalign 0.5 xmaximum 510 size 33
                        text "{} / {}".format(count, required) xpos 644 yalign 0.5 size 35:
                            id ("kitchen_amount_" + ingredient)
                            color ("#B9E6AC" if count >= required else "#FF918F")
                        if ingredient in available:
                            textbutton _("Купить"):
                                id ("kitchen_buy_" + ingredient)
                                style "inventory_action_button"
                                xpos 808
                                xysize (194, 120 if renpy.variant("touch") else 70)
                                yalign 0.5
                                text_size 32
                                action SetScreenVariable("purchase", (ingredient, kitchen_missing_purchase(dish, ingredient)))
                        elif ingredient in unavailable:
                            text _("Нет у продавца") xpos 808 yalign 0.5 xmaximum 194 size 26 color "#FFC3AE"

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
            $ prices = {item_id: shop_retail_price(academy_shop_base_prices[item_id]) for item_id in units}
            use shop_purchase_summary(units, prices, total, "kitchen_confirm_purchase",
                [Function(kitchen_purchase_missing, dish, ingredient, (units, total)), cancel], cancel)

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
                    selected recipe == selected
                    action [Function(renpy.set_screen_variable, "dish", recipe, screen="kitchen_workspace"), Hide("kitchen_recipe_picker")]
                    vbox:
                        align (0.5, 0.5)
                        spacing 6
                        use kitchen_item_picture(recipe, 180, (0.5, 0.5))
                        text renpy.translate_string(item_database[recipe]["name"]) xsize 380 textalign 0.5 size 32
                        use kitchen_mastery_stars(recipe)
        textbutton _("Назад") align (0.5, 0.95) style "cooking_button" action Hide("kitchen_recipe_picker")


define kitchen_recipe_art = {
    "salt": "ingredients/salt.webp",
    "tomato": "ingredients/tomato.webp",
    "rosemary": "ingredients/herbs.webp",
    "dried_mushrooms": "ingredients/mushroom.webp",
    "vegetable_soup": "dishes/vegetable_soup.webp",
    "roasted_vegetables": "dishes/roasted_vegetables.webp",
}

screen kitchen_item_picture(item_id, edge, alignment=(0.0, 0.5)):
    $ recipe_art = kitchen_recipe_art.get(item_id)
    $ art = "images/ui/kitchen/" + recipe_art if recipe_art else next((path for path in item_database[item_id].get("icons", {}).values() if renpy.loadable(path)), None)
    fixed:
        align alignment
        xysize (edge, edge)
        add Frame(inventory_art + "slot_idle.webp", 22, 22)
        $ rank_label, rank_color = item_rarity(item_id)
        add Solid(rank_color + "40", xysize=(edge - 12, edge - 12)) align (0.5, 0.5)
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
        xsize (462 if renpy.variant("touch") else 410)
        sensitive enabled
        action action
        hbox:
            align (0.5, 0.5)
            spacing 12
            if path and renpy.loadable(path):
                add Transform(path, xysize=(42, 42)) yalign 0.5
            text title yalign 0.5 text_align 0.5 xmaximum (375 if path else 410) size (40 if renpy.variant("touch") else 33) color ("#FFF1C1" if enabled else "#B6A5BF")
