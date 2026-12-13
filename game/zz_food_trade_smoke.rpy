label food_trade_smoke_start:
    $ calendar_set_hour(12)
    $ inventory["gold"] = 40
    $ inventory_add("bread", 2)
    $ inventory_add("jam")
    $ inventory_add("oats")
    $ inventory_add("milk")
    $ inventory_add("honey")
    $ inventory_add("apple")
    $ inventory_add("salt")
    jump dormitory_5_cook

label food_tutorial_portions_smoke_start:
    $ day_02_give_breakfast_ingredients()
    call screen day_02_breakfast_cooking
    if _return == "cook":
        $ day_02_cook_breakfast(tutorial=True)
    jump academy_location

testcase food_tutorial_portions_smoke:
    run Language(None)
    run Start("food_tutorial_portions_smoke_start")
    click id "breakfast_slot_0"
    click id "breakfast_ingredient_bread"
    click id "breakfast_slot_1"
    click id "breakfast_ingredient_jam"
    click id "breakfast_cook"
    assert eval inventory_count("bread_with_jam") == 1 and inventory_count("bread") == 1 and inventory_ingredient_portions("jam") == 3
    exit

testcase cooking_and_trade_smoke:
    run Language(None)
    run Start("food_trade_smoke_start")
    click id "kitchen_recipes"
    click id "kitchen_recipe_bread_with_jam"
    click id "breakfast_cook"
    assert eval inventory_count("bread_with_jam") == 1 and inventory_ingredient_portions("jam") == 3
    click id "kitchen_recipes"
    click id "kitchen_recipe_honey_oatmeal"
    click id "breakfast_cook"
    assert eval inventory_count("honey_oatmeal") == 1 and inventory_ingredient_portions("honey") == 4 and inventory_ingredient_portions("milk") == 2
    run Function(day_02_set_breakfast_slot, 0, "salt")
    click id "breakfast_cook"
    assert eval inventory_count("spoiled_food") == 1 and inventory_ingredient_portions("salt") == 7
    run Function(energy_spend, 3)
    run Function(inventory_consume_food, "honey_oatmeal")
    assert eval nyra_energy["regular"] == 6 and player_stat_value("vit") == 7
    run Function(inventory_consume_food, "jam")
    assert eval inventory_count("jam") == 1 and inventory_ingredient_portions("jam") == 2 and player["max_mp"] == 55
    run Function(inventory_consume_food, "salt")
    assert eval inventory_ingredient_portions("salt") == 7
    click id "breakfast_close"
    run Jump("expedition_trader")
    click id "academy_shop_category_equipment"
    assert id "academy_shop_buy_gear_azure_rapier"
    assert not id "academy_shop_buy_gear_leather_helm"
    click id "academy_shop_sell_tab"
    assert id "academy_shop_sell_bread"
    assert not id "academy_shop_sell_spoiled_food"
    click id "academy_shop_sell_bread"
    assert not id "academy_shop_sell_bread"
    assert eval inventory["gold"] == 41
    click id "academy_shop_close"
    run Function(inventory_add, "gear_iron_sword")
    run Function(equipment_set, "main_hand", equipment_serial)
    assert eval academy_shop_sale_offer("gear_iron_sword") is None
    run Function(equipment_set, "main_hand", None)
    assert eval academy_shop_sale_offer("gear_iron_sword")[1] == 89
    run Function(inventory_add, "strawberries")
    run Function(inventory_consume_food, "strawberries")
    run Function(day01_add_momo_contact)
    run Function(character_change_friendship, "momo", "gift", 2)
    assert eval character_friendship("momo") == 43
    run Function(calendar_advance_hour)
    assert eval player_stat_value("vit") == 7
    run Function(calendar_start_day, 2, 1)
    assert eval player_stat_value("vit") == 5 and not daily_food_bonuses
    exit

init python:
    from random import Random as food_trade_test_rng

testcase equipment_drop_ranks_smoke:
    run Language(None)
    run Start("equipment_smoke_start")
    run SetDict(renpy.session, "easy_equipment", {item_id for seed in range(400) for item_id in dungeon_roll_equipment(1, 15, True, rng=food_trade_test_rng(seed))})
    run SetDict(renpy.session, "hard_equipment", {item_id for seed in range(600) for item_id in dungeon_roll_equipment(3, 15, True, rng=food_trade_test_rng(seed))})
    assert eval {item_database[item_id]["rarity"] for item_id in renpy.session["easy_equipment"]} == {"uncommon"}
    assert eval {item_database[item_id]["rarity"] for item_id in renpy.session["hard_equipment"]} == {"uncommon", "rare", "epic", "legendary"}
    assert eval all(item_id not in academy_shop_base_prices for item_id in renpy.session["hard_equipment"])
    exit
