init python:
    def food_smoke_center_marker(timing):
        timing.center = 50
        timing.radius = 50

    def food_smoke_place_at_half(timing):
        timing.center, timing.radius, timing.step = 50, 7, 18
        timing.step_size = 0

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
        $ kitchen_timing_session = KitchenTiming(tutorial=True)
        call screen kitchen_timing(kitchen_timing_session)
        $ day_02_cook_breakfast(tutorial=True, quality=_return)
    jump academy_location

testcase food_tutorial_portions_smoke:
    run Language(None)
    run Start("food_tutorial_portions_smoke_start")
    click id "breakfast_slot_0"
    click id "breakfast_ingredient_bread"
    click id "breakfast_slot_1"
    click id "breakfast_ingredient_jam"
    click id "breakfast_cook"
    run Function(food_smoke_center_marker, kitchen_timing_session)
    click id "kitchen_timing_hit"
    pause until not screen "kitchen_timing"
    assert eval inventory_count("bread_with_jam") == 1 and inventory_count("bread") == 1 and inventory_ingredient_portions("jam") == 3
    exit

testcase cooking_and_trade_smoke:
    run Language(None)
    run Start("food_trade_smoke_start")
    run Function(quest_accept, "test_cooking")
    click id "kitchen_recipes"
    click id "kitchen_recipe_bread_with_jam"
    click id "breakfast_cook"
    run Function(food_smoke_center_marker, kitchen_timing_session)
    click id "kitchen_timing_hit"
    pause until id "breakfast_cook"
    assert eval inventory_count("bread_with_jam") == 1 and inventory_ingredient_portions("jam") == 3
    assert eval quest_status("test_cooking") == "ready"
    click id "kitchen_recipes"
    click id "kitchen_recipe_honey_oatmeal"
    click id "breakfast_cook"
    run Function(food_smoke_center_marker, kitchen_timing_session)
    click id "kitchen_timing_hit"
    pause until id "breakfast_cook"
    assert eval inventory_count("honey_oatmeal") == 1 and inventory_ingredient_portions("honey") == 4 and inventory_ingredient_portions("milk") == 2
    click id "kitchen_recipes"
    click id "kitchen_recipe_bread_with_jam"
    click id "breakfast_cook"
    run SetField(kitchen_timing_session, "center", 75)
    run SetField(kitchen_timing_session, "step_size", 0)
    run SetField(kitchen_timing_session, "step", 0)
    click id "kitchen_timing_hit"
    pause until id "breakfast_cook"
    assert eval inventory_count("spoiled_food") == 1 and inventory_ingredient_portions("salt") == 8
    run Function(energy_spend, 3)
    run Function(inventory_consume_food, "honey_oatmeal")
    assert eval nyra_energy["regular"] == 6 and player_stat_value("vit") == 7
    run Function(inventory_consume_food, "jam")
    assert eval inventory_count("jam") == 1 and inventory_ingredient_portions("jam") == 1 and player["max_mp"] == 55
    run Function(inventory_consume_food, "salt")
    assert eval inventory_ingredient_portions("salt") == 8
    click id "kitchen_close"
    run Jump("expedition_trader")
    click id "academy_shop_category_equipment"
    assert id "academy_shop_buy_gear_azure_rapier"
    assert not id "academy_shop_buy_gear_leather_helm"
    click id "academy_shop_sell_tab"
    assert not id "academy_shop_sell_spoiled_food"
    assert not id "academy_shop_sell_bread"
    assert eval inventory["gold"] == 40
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

label kitchen_scroll_smoke_start:
    $ inventory["gold"] = 200
    $ inventory_add("recipe_scroll_apple_oat_crumble")
    $ inventory_add("apple")
    jump academy_location

testcase kitchen_scroll_quality_smoke:
    run Language(None)
    run Start("kitchen_scroll_smoke_start")
    assert eval not kitchen_knows_recipe("apple_oat_crumble")
    click id "hud_inventory"
    click id "inventory_select_resources_0"
    click id "inventory_consume"
    assert eval kitchen_knows_recipe("apple_oat_crumble") and not inventory_has("recipe_scroll_apple_oat_crumble")
    click id "inventory_close"
    run Jump("dormitory_5_cook")
    click id "kitchen_recipes"
    click id "kitchen_recipe_apple_oat_crumble"
    assert id "kitchen_purchase_missing"
    click id "kitchen_purchase_missing"
    click id "kitchen_confirm_purchase"
    assert eval inventory_count("apple") == 1 and inventory_ingredient_portions("butter") == 5 and inventory_ingredient_portions("cinnamon") == 6
    assert eval inventory["gold"] == 184 and nyra_adventure_stats["gold_spent"] == 16
    click id "breakfast_cook"
    assert id "kitchen_timing_hit"
    run Function(food_smoke_place_at_half, kitchen_timing_session)
    click id "kitchen_timing_hit"
    pause until eval kitchen_timing_session.quality == 50
    assert eval not inventory_has("apple_oat_crumble") and kitchen_timing_session.hits == 0
    run SetDict(renpy.session, "kitchen_first_sector", kitchen_timing_session.center)
    run SetField(kitchen_timing_session, "step", kitchen_timing_session.center)
    click id "kitchen_timing_hit"
    pause until eval kitchen_timing_session.hits == 1
    assert eval kitchen_timing_session.center != renpy.session["kitchen_first_sector"] and not inventory_has("apple_oat_crumble")
    run SetField(kitchen_timing_session, "step", kitchen_timing_session.center)
    click id "kitchen_timing_hit"
    pause until id "breakfast_cook"
    assert eval inventory_count("apple_oat_crumble") == 1 and craft_mastery["cooking"] == 1
    run Function(inventory_add, "apple_oat_crumble")
    assert eval sorted(inventory_food_quality(stack) for stack in inventory["slots"]["resources"] if stack and stack[0] == "apple_oat_crumble") == [50, 100]
    run SetDict(renpy.session, "kitchen_hp_before_tasting", player["max_hp"])
    assert eval academy_shop_sale_offer("apple_oat_crumble")[1] == kitchen_dish_values["apple_oat_crumble"] * 2 // 5
    run Function(inventory_consume_food, "apple_oat_crumble", next(index for index, stack in enumerate(inventory["slots"]["resources"]) if stack and stack[0] == "apple_oat_crumble" and inventory_food_quality(stack) == 50))
    assert eval player["max_hp"] == renpy.session["kitchen_hp_before_tasting"] + 6 and daily_food_bonuses["vit"] == 1 and inventory_count("apple_oat_crumble") == 1
    assert eval len(kitchen_roll_scroll(100, rng=food_trade_test_rng(1))) == 1
    assert eval "recipe_scroll_apple_oat_crumble" not in kitchen_roll_scroll(100, {key: 1 for key in kitchen_scroll_items if key != "recipe_scroll_apple_oat_crumble"}, food_trade_test_rng(1))
    exit

testcase equipment_drop_ranks_smoke:
    run Language(None)
    run Start("equipment_smoke_start")
    run SetDict(renpy.session, "easy_equipment", {item_id for seed in range(400) for item_id in dungeon_roll_equipment(1, 15, True, rng=food_trade_test_rng(seed))})
    run SetDict(renpy.session, "hard_equipment", {item_id for seed in range(600) for item_id in dungeon_roll_equipment(3, 15, True, rng=food_trade_test_rng(seed))})
    assert eval {item_database[item_id]["rarity"] for item_id in renpy.session["easy_equipment"]} == {"uncommon"}
    assert eval {item_database[item_id]["rarity"] for item_id in renpy.session["hard_equipment"]} == {"uncommon", "rare", "epic", "legendary"}
    assert eval all(item_id not in academy_shop_base_prices for item_id in renpy.session["hard_equipment"])
    exit
