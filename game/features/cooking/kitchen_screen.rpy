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
        add opaque_panel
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
                add Transform(game_art("images/ui/kitchen/station.webp"), xysize=(705, 805)) align (0.5, 0.5)
                add Transform(game_art("images/ui/kitchen/pot.webp"), xysize=(455, 410), fit="contain") align (0.5, 0.44)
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
                if craft_auto(dish):
                    use kitchen_action("kitchen_auto", _("Авто · [craft_auto_fee] зол."), None, Return(("auto", dish)), ready and craft_auto_ready(dish))
        else:
            $ ingredient, (units, rejected, total) = purchase
            $ prices = {item_id: market_stock["academy"]["rows"][item_id]["price"] for item_id in units}
            use shop_purchase_summary(units, prices, total, "kitchen_confirm_purchase",
                [Function(kitchen_purchase_missing, dish, ingredient, (units, total)), cancel], cancel)

style kitchen_recipe_card is button:
    xysize (424, 380)
    padding (0, 0)
    background Frame("images/ui/inventory/slot_idle.webp", 54, 54)
    hover_background Frame("images/ui/inventory/slot_hover.webp", 54, 54)
    selected_background Frame("images/ui/inventory/slot_hover.webp", 54, 54)

transform kitchen_recipe_caption:
    xysize (364, 86)
    fit "scale-down"

screen kitchen_recipe_picker(selected):
    modal True
    zorder 160
    key "game_menu" action Hide("kitchen_recipe_picker")
    add "gui/overlay/confirm.png"
    fixed:
        align (0.5, 0.5)
        xysize (2020, 1210)
        add opaque_panel
        text _("Книга рецептов") xalign 0.5 ypos 65 size 54 color "#FFF1C1"
        $ recipes = [key for key in kitchen_recipes if kitchen_knows_recipe(key)]
        $ book_height = 380 if len(recipes) <= 4 else 780
        vpgrid:
            id "kitchen_recipe_grid"
            cols 4
            pos (132, 185 + (780 - book_height) // 2)
            xysize (1756, book_height)
            spacing 20
            mousewheel True
            draggable True
            for recipe in recipes:
                $ dish_name = renpy.translate_string(item_database[recipe]["name"])
                button:
                    id ("kitchen_recipe_" + recipe)
                    style "kitchen_recipe_card"
                    selected recipe == selected
                    action [Function(renpy.set_screen_variable, "dish", recipe, screen="kitchen_workspace"), Hide("kitchen_recipe_picker")]
                    fixed:
                        add Transform(kitchen_item_art(recipe), xysize=(186, 186), fit="contain") xalign 0.5 ypos 20
                        if recipe == selected:
                            add Transform("images/ui/combat/radial/confirm.svg", xysize=(48, 48)) pos (336, 40)
                        text dish_name at kitchen_recipe_caption:
                            xcenter 212
                            ycenter 255
                            xsize 364
                            text_align 0.5
                            layout "subtitle"
                            size 33
                            color ("#FFDA88" if recipe == selected else "#FFF1DA")
                        fixed:
                            ypos 305
                            ysize 48
                            use kitchen_mastery_stars(recipe, compact=True)
        if len(recipes) > 8:
            vbar:
                style "nyra_inventory_scrollbar"
                pos (1912, 185)
                xysize (32, 780)
                value YScrollValue("kitchen_recipe_grid")
        textbutton _("Назад") xalign 0.5 ycenter 1072 style "cooking_button" action Hide("kitchen_recipe_picker")


define kitchen_recipe_art = {
    "salt": "ingredients/salt.webp",
    "tomato": "ingredients/tomato.webp",
    "rosemary": "ingredients/herbs.webp",
    "dried_mushrooms": "ingredients/mushroom.webp",
    "vegetable_soup": "dishes/vegetable_soup.webp",
    "roasted_vegetables": "dishes/roasted_vegetables.webp",
}

init python:
    def kitchen_item_art(item_id):
        recipe_art = kitchen_recipe_art.get(item_id)
        return "images/ui/kitchen/" + recipe_art if recipe_art else equipment_icon(item_id)

screen kitchen_item_picture(item_id, edge, alignment=(0.0, 0.5)):
    $ art = kitchen_item_art(item_id)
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

screen kitchen_mastery_stars(dish, compact=False):
    $ rank = kitchen_mastery(dish)
    $ edge = 36 if compact else 42
    $ mastery = renpy.translate_string(_("Мастерство {rank}/5")).format(rank=rank)
    hbox:
        spacing 8
        if compact:
            align (0.5, 0.5)
            alt mastery
        for index in range(5):
            add Transform("images/ui/encyclopedia/star_" + ("filled" if index < rank else "empty") + ".webp", xysize=(edge, edge))
        text ("{}/5".format(rank) if compact else mastery) size 28 yalign 0.5 color "#FFF1C1"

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
            if path:
                add Transform(game_art(path), xysize=(42, 42)) yalign 0.5
            text title yalign 0.5 text_align 0.5 xmaximum (375 if path else 410) size (40 if renpy.variant("touch") else 33) color ("#FFF1C1" if enabled else "#B6A5BF")
