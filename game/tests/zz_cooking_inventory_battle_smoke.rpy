label cib_kitchen_start:
    $ generated_equipment_save = True
    $ market_refresh_all()
    $ day_01_completed = True
    $ day_02_breakfast_cooked = True
    $ world_state["current_location"] = "dormitory_5_kitchen"
    $ hud_collapsed = True
    $ calendar_set_hour(12)
    $ inventory["gold"] = 100
    $ inventory_add("jam", 3)
    jump dormitory_5_cook

testcase cib_kitchen_progress:
    run Language("english")
    run Start("cib_kitchen_start")
    assert screen "kitchen_workspace"
    assert not screen "kitchen_timing"
    assert eval not exploration_ui_active() and hud_collapsed and game_calendar["hour"] == 12
    click id "kitchen_buy_bread"
    assert eval inventory["gold"] == 100 and not inventory_has("bread")
    click id "kitchen_confirm_purchase"
    assert eval inventory_count("bread") == 1 and inventory["gold"] == 100 - shop_retail_price(academy_shop_base_prices["bread"])
    click id "breakfast_cook"
    keysym "K_ESCAPE"
    assert screen "kitchen_timing"
    run Function(food_smoke_center_marker, kitchen_timing_session)
    click id "kitchen_timing_hit"
    pause until id "breakfast_cook"
    assert eval kitchen_mastery("bread_with_jam") == 1 and inventory_count("bread_with_jam") == 1
    run Function(kitchen_preparation.finish, 100)
    assert eval kitchen_recipe_successes["bread_with_jam"] == 1 and inventory_count("bread_with_jam") == 1
    run SetDict(kitchen_recipe_successes, "bread_with_jam", 4)
    run Function(inventory_add, "bread", 3)
    click id "breakfast_cook"
    run Function(food_smoke_center_marker, kitchen_timing_session)
    click id "kitchen_timing_hit"
    pause until id "breakfast_cook"
    assert eval kitchen_mastery("bread_with_jam") == 2 and kitchen_mastery("baked_apple") == 0
    run SetDict(kitchen_recipe_successes, "bread_with_jam", 19)
    click id "breakfast_cook"
    run Function(food_smoke_center_marker, kitchen_timing_session)
    click id "kitchen_timing_hit"
    pause until id "breakfast_cook"
    assert eval kitchen_mastery("bread_with_jam") == 5
    assert id "breakfast_cook"
    click id "kitchen_auto"
    assert not screen "kitchen_timing"
    assert eval inventory_count("bread_with_jam") == 4 and not inventory_has("bread")
    run Function(renpy.save, "cib-kitchen")
    run SetDict(kitchen_recipe_successes, "bread_with_jam", 0)
    run Function(renpy.load, "cib-kitchen")
    pause until id "kitchen_auto"
    assert eval kitchen_recipe_successes["bread_with_jam"] == 21
    assert eval achievement_rank("ACH-07") == 2 and achievement_rank("ACH-08") == 1
    click id "kitchen_close"
    assert eval not kitchen_open and hud_collapsed and game_calendar["hour"] == 12

testcase cib_atomic_purchase:
    run Language(None)
    run Start("cib_kitchen_start")
    run SetDict(inventory, "gold", 0)
    click id "kitchen_buy_bread"
    assert id "kitchen_confirm_purchase"
    click id "shop_quote_back"
    assert eval inventory["gold"] == 0 and not inventory_has("bread")
    run SetDict(inventory, "gold", 100)
    run SetDict(world_state, "unlocked_locations", [])
    assert not id "kitchen_buy_bread"
    run SetDict(world_state, "unlocked_locations", ["academy_hall"])
    run Function(inventory_add, "bread", 560)
    click id "kitchen_recipes"
    click id "kitchen_recipe_baked_apple"
    click id "kitchen_purchase_missing"
    click id "kitchen_confirm_purchase"
    assert eval inventory["gold"] == 100 and not inventory_has("apple") and not inventory_has("cinnamon")

testcase cib_recipe_experiment:
    run Language(None)
    run Start("cib_kitchen_start")
    assert eval not kitchen_knows_recipe("honey_apple")
    run Function(inventory_add, "apple")
    run Function(inventory_add, "honey")
    run Function(inventory_add, "cinnamon")
    click id "kitchen_experiment"
    click id "breakfast_slot_0"
    click id "breakfast_ingredient_apple"
    click id "breakfast_slot_1"
    click id "breakfast_ingredient_honey"
    click id "breakfast_slot_2"
    click id "breakfast_ingredient_cinnamon"
    click id "breakfast_cook"
    run Function(food_smoke_center_marker, kitchen_timing_session)
    click id "kitchen_timing_hit"
    pause until id "breakfast_cook"
    assert eval kitchen_knows_recipe("honey_apple") and kitchen_mastery("honey_apple") == 1
    click id "kitchen_recipes"
    assert id "kitchen_recipe_honey_apple"

label cib_inventory_start:
    $ generated_equipment_save = True
    $ day_01_completed = True
    $ inventory_add("bread", 2)
    $ inventory_add("apple", 3)
    $ inventory_add("gear_canvas_bag")
    $ inventory_add("gear_prospectors_pack")
    $ inventory_add("academy_key")
    jump academy_location

testcase cib_inventory:
    run Language(None)
    run Start("cib_inventory_start")
    assert eval inventory_resource_capacity() == 32
    assert eval [32 + inventory_bag_bonuses[r] for r in power_ranks] == [38, 40, 44, 56, 68, 80]
    run Function(equipment_set, "bag", 1)
    assert eval inventory_resource_capacity() == 38
    run Function(equipment_set, "bag", 2)
    assert eval inventory_resource_capacity() == 44
    run Function(inventory_add, "bread", 840)
    run Function(equipment_set, "bag", 1)
    run Function(equipment_set, "bag", None)
    assert eval nyra_equipped["bag"] == 2 and inventory_occupied("resources") == 44
    run Function(inventory_remove, "bread", 840)
    run Function(equipment_set, "bag", None)
    assert eval inventory_resource_capacity() == 32
    run Function(inventory_add, "academy_key", 199)
    run Function(inventory_add, "academy_key")
    assert eval inventory_occupied("keys") == 200 and inventory_visible_slot_count("keys", 3) == 200
    click id "hud_inventory"
    assert id "inventory_new_resources_0"
    click id "inventory_select_resources_0"
    assert not id "inventory_new_resources_0"
    assert eval "bread" in inventory_seen_items
    assert id "inventory_new_resources_1"
    click id "inventory_detail_close"
    click id "inventory_sort_quantity"
    assert eval inventory["slots"]["resources"][0][0] == "bread"
    click id "inventory_sort_direction"
    assert eval inventory["slots"]["resources"][0][0] == "apple"
    click id "inventory_sort_name"
    click id "inventory_sort_price"
    if eval renpy.variant("touch"):
        drag pos (288, 430) to pos (932, 430)
    else:
        drag pos (318, 440) to pos (858, 440)
    assert eval inventory["slots"]["resources"][0] is None and inventory["slots"]["resources"][2] is not None
    click id "inventory_tab_equipment"
    assert not id "inventory_equipped_1"
    assert eval inventory_count("gear_canvas_bag") == 1
    click id "inventory_tab_quest"
    click id "inventory_tab_keys"
    assert id "inventory_capacity"

label cib_battle_background_start:
    $ dungeon_combat_taught = True
    $ player["stats"]["spd"] = 100
    scene training_dungeon_bg
    call dungeon_combat("slime", background_kind="cave") from cib_missing_backdrop_return
    call dungeon_combat("slime", background_kind="cave") from cib_present_backdrop_return
    pause
    return

testcase cib_battle_background:
    run Language(None)
    run Start("cib_battle_background_start")
    pause until id "squad_menu_attack"
    assert eval (config.screen_width, config.screen_height) == (2560, 1440)
    if eval not renpy.loadable(squad_battle_backgrounds["cave"]):
        assert not id "squad_battle_background"
    assert eval squad_battle_sprite(squad_battle, squad_battle.units["nyra"]) and squad_battle_sprite_size(squad_battle.units["nyra"]) == squad_battle_sprite_size(squad_battle.units["enemy_0"])
    run SetDict(squad_battle_backgrounds, "cave", "images/locations/training_dungeon.webp")
    assert id "squad_battle_background"
    click id "squad_menu_defense"
    click id "squad_action_retreat"
    click id "squad_confirm"
    pause until id "squad_menu_attack"
    assert id "squad_battle_background"
    click id "squad_menu_defense"
    click id "squad_action_retreat"
    click id "squad_confirm"
    pause until eval squad_battle is None
    assert not screen "squad_battle_scene"
    assert eval renpy.showing("training_dungeon_bg")

testcase cib_inventory_reload:
    run Language(None)
    run Start("cib_inventory_start")
    run Function(equipment_set, "bag", 1)
    run Function(renpy.retain_after_load)
    run Function(renpy.save, "cib-inventory")
    run Function(renpy.load, "cib-inventory")
    pause until id "hud_inventory"
    assert eval inventory_count("gear_canvas_bag") == 1 and not gear_instances[1]["durability_enabled"]
    assert eval nyra_equipped["bag"] == 1 and inventory_resource_capacity() == 38

label cib_rollback_start:
    $ inventory_add("bread", 2)
    $ inventory_add("jam")
    "Проверка состояния до готовки."
    $ cib_rollback_job = KitchenPreparation("bread_with_jam")
    $ cib_rollback_job.finish(100)
    "Проверка состояния после готовки."
    return

testcase cib_rollback:
    run Language(None)
    run Start("cib_rollback_start")
    advance until eval kitchen_recipe_successes.get("bread_with_jam") == 1
    assert eval inventory_count("bread_with_jam") == 1
    keysym "K_PAGEUP"
    pause until eval not kitchen_recipe_successes.get("bread_with_jam")
    assert eval not inventory_has("bread_with_jam") and inventory_count("bread") == 2

testcase cib_window_aspects:
    run Language(None)
    run Start("cib_kitchen_start")
    run Function(renpy.set_physical_size, (1280, 720))
    pause until eval renpy.get_physical_size() == (1280, 720)
    click id "kitchen_recipes"
    click id "kitchen_recipe_baked_apple"
    run Function(renpy.set_physical_size, (1440, 720))
    pause until eval renpy.get_physical_size() == (1440, 720)
    click id "kitchen_recipes"
    click id "kitchen_recipe_bread_with_jam"
    run Function(renpy.set_physical_size, (1600, 720))
    pause until eval renpy.get_physical_size() == (1600, 720)
    click id "kitchen_recipes"
    click id "kitchen_recipe_baked_apple"
    assert id "breakfast_cook"
    click id "kitchen_close"
    assert eval not kitchen_open

testcase bag_capacity_scale:
    python:
        for key, bonus in (("gear_canvas_bag",6),("gear_leather_pack",8),("gear_prospectors_pack",12),("gear_smuggler_pack",36)):
            source = "hideout" if key=="gear_smuggler_pack" else "grant"
            for quality in (0,100):
                bag = power_generate(key,source,level=1,quality=quality,seed=1)
                assert bag and bag["stats"]["slots"]==bonus, key
            assert inventory_add(key,instance=bag)
            stack = equipment_stack(renpy.store.equipment_serial)
            assert stack and stack[0]==key
            assert inventory_capacity_with_bag(stack)==32+bonus
        gear_data(stack)["stats"]["slots"]=12
        assert inventory_capacity_with_bag(stack)==68
