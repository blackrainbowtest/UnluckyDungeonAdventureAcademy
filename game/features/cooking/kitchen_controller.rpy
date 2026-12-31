label kitchen_open_workspace:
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
    elif automatic:
        if not craft_auto_ready(dish):
            return
        $ kitchen_result_quality = craft_predict(dish)
    else:
        $ kitchen_timing_session = KitchenTiming(dish=dish)
        call kitchen_manual(dish, kitchen_timing_session) from kitchen_after_preparation
        $ kitchen_result_quality = _return
    $ prepared_dish = kitchen_preparation.finish(kitchen_result_quality,automatic)
    if prepared_dish == "spoiled_food":
        $ renpy.notify(_("Блюдо испортилось."))
    elif prepared_dish:
        $ prepared_name = renpy.translate_string(item_database[prepared_dish]["name"])
        $ renpy.notify(renpy.translate_string(_("Приготовлено: {dish} · {quality}%")).format(dish=prepared_name, quality=kitchen_result_quality))
    else:
        $ renpy.notify(_("В сумке нет места для готового блюда."))
    return
