label forge_smoke_start:
    $ world_state["current_location"] = "academy_hall"
    $ day_01_completed = True
    $ nyra_starting_strength = 16
    $ inventory["gold"] = 100
    $ inventory_add("worn_leather", 5)
    $ inventory_add("leather_strip", 3)
    $ inventory_add("rough_twine", 3)
    $ inventory_add("brushwood", 3)
    $ inventory_add("bronze_ingot", 2)
    $ inventory_add("iron_ore")
    $ inventory_add("wood", 2)
    jump academy_location

init python:
    def forge_smoke_hit_green(job):
        job.age = 16
        return job.hit()

    def forge_smoke_store_job(key, *args):
        renpy.session[key] = forge_begin(*args)

testcase forge_workshop_smoke:
    run Language(None)
    run Start("forge_smoke_start")
    click id "academy_to_academy_workshop_hall"
    click id "academy_to_academy_forge"
    click id "ironclad_visit"
    assert screen "character_relationship"
    click pos (1280, 650) until screen "choice" timeout 15
    assert not screen "character_relationship"
    assert eval character_friendship("ironclad") == 25 and not forge_known
    click "Спросить о рецепте"
    click id "forge_tip_gear_leather_helm"
    click pos (1280, 650) until screen "choice" timeout 15
    assert not screen "character_relationship"
    assert eval forge_known.get("gear_leather_helm") and not forge_completed
    click "Купить инструменты и материалы"
    click id "forge_buy_basic_hammer"
    click id "forge_buy_basic_tongs"
    assert eval set(forge_owned_tools) == {"basic_hammer", "basic_tongs"} and inventory["gold"] == 72
    click id "player_panel_close"
    click "Работать у наковальни"
    click id "forge_group_common"
    click id "forge_work_gear_leather_helm"
    assert id "forge_quick_fill"
    click id "forge_quick_fill"
    assert eval tuple(renpy.get_screen_variable("bench", "forge_workshop")["materials"]) == forge_recipes["gear_leather_helm"][1]
    assert eval renpy.get_screen_variable("bench", "forge_workshop")["fuel"] == 1 and inventory_count("brushwood") == 3
    click id "forge_slot_0"
    assert not id "forge_material_brushwood"
    assert not id "forge_material_leather_strip"
    click id "forge_material_worn_leather"
    click id "forge_slot_1"
    click id "forge_material_leather_strip"
    click id "forge_slot_2"
    click id "forge_material_rough_twine"
    click id "forge_fuel_slot"
    assert id "forge_fuel_brushwood"
    assert not id "forge_fuel_wood"
    assert not id "forge_material_worn_leather"
    click id "forge_fuel_brushwood"
    click id "forge_fuel_done"
    click id "forge_start"
    assert id "forge_strike"
    assert eval inventory_count("worn_leather") == 3 and inventory_count("brushwood") == 2
    run Function(forge_smoke_hit_green, forge_job)
    run Function(forge_smoke_hit_green, forge_job)
    run Function(forge_smoke_hit_green, forge_job)
    run Function(setattr, forge_job, "age", 14)
    click id "forge_strike"
    pause until id "forge_result_close"
    assert eval inventory_has("gear_leather_helm") and forge_completed["gear_leather_helm"] and craft_mastery["forge"] == 1
    click id "forge_result_close"
    click id "forge_group_common"
    click id "forge_work_gear_leather_helm"
    click id "forge_quick_fill"
    click id "forge_start"
    assert id "forge_strike"
    run Function(setattr, forge_job, "round", forge_job.rounds - 1)
    run Function(setattr, forge_job, "age", forge_job.beat_ticks - 1)
    pause until id "forge_result_close"
    assert eval inventory_count("gear_leather_helm") == 1 and craft_mastery["forge"] == 1
    click id "forge_result_close"
    click id "player_panel_close"
    click "Подарить материал"
    click id "ironclad_gift_iron_ore"
    click pos (1280, 650) until screen "choice" timeout 15
    assert eval character_friendship("ironclad") == 31 and not inventory_has("iron_ore")
    exit

label forge_rules_smoke_start:
    $ inventory_add("gear_azure_rapier")
    $ equipment_condition[1] = 2
    $ inventory_add("blue_steel_ingot", 2)
    $ inventory_add("wood", 2)
    $ inventory_add("slime_gel")
    $ inventory_add("peppermint")
    $ inventory_add("gear_iron_sword")
    $ inventory_add("bronze_ingot", 2)
    $ inventory_add("iron_ore")
    $ inventory_add("leather_strip")
    $ forge_owned_tools.update(basic_hammer=True, basic_tongs=True)
    $ forge_known["gear_bronze_sword"] = True
    jump academy_location

testcase forge_rules_smoke:
    run Language(None)
    run Start("forge_rules_smoke_start")
    assert eval len(forge_recipes) == 45 and set(forge_recipes) == set(nyra_equipment_items)
    assert eval all(key in item_database and item_database[key].get("craft_material") for base, recipe in forge_recipes.values() for key, amount in recipe)
    assert eval all(base is None or (item_database[base]["slot"] == item_database[item]["slot"] and tuple(forge_tiers).index(item_database[item]["rarity"]) - tuple(forge_tiers).index(item_database[base].get("rarity", "common")) == 1) for item, (base, recipe) in forge_recipes.items())
    assert eval item_database["dragon_claw"]["value"] > item_database["brushwood"]["value"]
    assert eval {key for items in forge_chest_materials.values() for key in items} == {key for key, item in item_database.items() if item.get("craft_material")}
    assert eval "dragon_claw" in forge_chest_materials["legendary"] and "brushwood" in forge_chest_materials["common"]
    assert eval forge_repair_max(2, 36, 100) == 34 and forge_repair_max(2, 36, 0) == 18
    run Function(forge_smoke_store_job, "forge_repair", "gear_azure_rapier", 1, (("blue_steel_ingot", 1),), 1)
    run Function(forge_resolve, renpy.session["forge_repair"])
    assert eval equipment_durability(equipment_stack(1)) == 18 and equipment_max_durability(equipment_stack(1)) == 18 and not craft_mastery
    run Function(alchemy_brew, "health_potion")
    assert eval inventory_count("health_potion") == 1 and craft_mastery["alchemy"] == 1
    run Function(alchemy_brew, "health_potion")
    assert eval craft_mastery["alchemy"] == 1
    assert eval forge_start_problem("gear_bronze_sword", None, forge_recipes["gear_bronze_sword"][1], 1) is None
    run Function(forge_smoke_store_job, "forge_upgrade", "gear_bronze_sword", None, forge_recipes["gear_bronze_sword"][1], 1)
    assert eval renpy.session["forge_upgrade"].base_serial == 2 and inventory_has("gear_iron_sword")
    run Function(setattr, renpy.session["forge_upgrade"], "score", renpy.session["forge_upgrade"].target)
    run Function(forge_resolve, renpy.session["forge_upgrade"])
    assert eval not inventory_has("gear_iron_sword") and inventory_count("gear_bronze_sword") == 1 and craft_mastery["forge"] == 2
    run Function(cheat_grant_item, "gear_bronze_ring", 1)
    run Function(equipment_set, "ring_right", equipment_serial)
    run Function(cheat_grant_item, "lapis_lazuli", 1)
    run Function(cheat_grant_item, "silver_wire", 1)
    run Function(cheat_grant_item, "wood", 2)
    run SetDict(forge_known, "gear_sapphire_ring", True)
    assert eval forge_available_base("gear_bronze_ring") == nyra_equipped["ring_right"]
    assert eval forge_start_problem("gear_sapphire_ring", None, forge_recipes["gear_sapphire_ring"][1], 2) is None
    run Function(forge_smoke_store_job, "forge_ring_upgrade", "gear_sapphire_ring", None, forge_recipes["gear_sapphire_ring"][1], 2)
    run Function(setattr, renpy.session["forge_ring_upgrade"], "score", renpy.session["forge_ring_upgrade"].target)
    run Function(forge_resolve, renpy.session["forge_ring_upgrade"])
    assert eval equipment_stack(nyra_equipped["ring_right"])[0] == "gear_sapphire_ring" and not inventory_has("gear_bronze_ring")
    exit

label forge_quality_smoke_start:
    $ forge_known["gear_iron_sword"] = True
    $ forge_owned_tools.update(basic_hammer=True, basic_tongs=True)
    $ inventory_add("iron_ingot", 6)
    $ inventory_add("wood", 3)
    $ inventory_add("leather_strip", 3)
    $ inventory_add("brushwood", 3)
    jump academy_location

testcase forge_quality_smoke:
    run Language(None)
    run Start("forge_quality_smoke_start")
    run Function(forge_smoke_store_job, "forge_quality_job", "gear_iron_sword", None, forge_recipes["gear_iron_sword"][1], 1)
    run Function(setattr, renpy.session["forge_quality_job"], "target", 100)
    run Function(setattr, renpy.session["forge_quality_job"], "score", 30)
    run Function(forge_resolve, renpy.session["forge_quality_job"])
    assert eval not inventory_has("gear_iron_sword") and not craft_mastery and inventory_count("brushwood") == 2
    run Function(forge_smoke_store_job, "forge_quality_job", "gear_iron_sword", None, forge_recipes["gear_iron_sword"][1], 1)
    run Function(setattr, renpy.session["forge_quality_job"], "target", 100)
    run Function(setattr, renpy.session["forge_quality_job"], "score", 31)
    run Function(forge_resolve, renpy.session["forge_quality_job"])
    assert eval equipment_craft_quality(equipment_stack(1)) == 31 and equipment_item_stats(equipment_stack(1)) == {"atk": 1, "spd": -1}
    run Function(equipment_set, "main_hand", 1)
    assert eval player_stat_value("atk") == 6 and player_stat_value("spd") == 4
    run Function(forge_smoke_store_job, "forge_quality_job", "gear_iron_sword", None, forge_recipes["gear_iron_sword"][1], 1)
    run Function(setattr, renpy.session["forge_quality_job"], "score", renpy.session["forge_quality_job"].target)
    run Function(forge_resolve, renpy.session["forge_quality_job"])
    assert eval inventory_count("gear_iron_sword") == 2 and craft_mastery["forge"] == 2
    assert eval equipment_craft_quality(equipment_stack(2)) == 100 and equipment_item_stats(equipment_stack(2)) == {"atk": 5, "spd": -1}
    run SetDict(equipment_craft_qualities, 1, 74)
    assert eval player_stat_value("atk") == 7
    run SetDict(equipment_craft_qualities, 1, 75)
    assert eval player_stat_value("atk") == 9
    run SetDict(equipment_craft_qualities, 1, 79)
    assert eval player_stat_value("atk") == 9
    run SetDict(equipment_craft_qualities, 1, 80)
    assert eval player_stat_value("atk") == 10
    run Function(inventory_add, "gear_iron_sword")
    assert eval equipment_craft_quality(equipment_stack(3)) is None and equipment_item_stats(equipment_stack(3)) == {"atk": 4, "spd": -1}
    exit

label forge_purchase_smoke_start:
    $ forge_known.update(gear_leather_helm=True, gear_starblade=True)
    $ forge_owned_tools.update(basic_hammer=True, basic_tongs=True)
    $ inventory["gold"] = 100
    $ inventory_add("worn_leather")
    $ inventory_add("rough_twine")
    call ironclad_workshop from forge_purchase_smoke_return
    jump academy_location

testcase forge_purchase_smoke:
    run Language(None)
    run Start("forge_purchase_smoke_start")
    click id "forge_group_common"
    click id "forge_work_gear_leather_helm"
    assert eval forge_missing_purchase("gear_leather_helm", False, 0) == ({"worn_leather": 1, "leather_strip": 1, "brushwood": 1}, {}, 31)
    click id "forge_purchase_missing"
    click id "forge_confirm_purchase"
    assert eval inventory["gold"] == 69 and nyra_adventure_stats["gold_spent"] == 31
    assert eval inventory_count("worn_leather") == 2 and inventory_count("rough_twine") == 1 and inventory_count("brushwood") == 1
    assert eval renpy.get_screen_variable("bench", "forge_workshop")["fuel"] == 1 and forge_start_problem("gear_leather_helm", None, forge_recipes["gear_leather_helm"][1], 1) is None
    assert not id "forge_purchase_missing"
    click id "forge_group_legendary"
    click id "forge_work_gear_starblade"
    assert id "forge_unavailable_materials"
    assert eval forge_missing_purchase("gear_starblade", False, 0)[0] == {"fire_slime": 3}
    assert eval "dragon_claw" in forge_missing_purchase("gear_starblade", False, 0)[1]
    run Function(forge_purchase_missing, renpy.get_screen_variable("bench", "forge_workshop"))
    assert eval inventory["gold"] == 69 and not inventory_has("fire_slime")
    run SetDict(inventory, "gold", 2000)
    click id "forge_purchase_missing"
    click id "forge_confirm_purchase"
    assert eval inventory["gold"] == 419 and inventory_count("fire_slime") == 3 and not inventory_has("dragon_claw")
    assert eval shop_retail_price(item_database["dragon_claw"]["value"]) == 2970
    run Function(inventory_add, "bread", 640, True)
    run SetDict(forge_known, "gear_copper_ring", True)
    click id "forge_group_common"
    click id "forge_work_gear_copper_ring"
    click id "forge_purchase_missing"
    click id "forge_confirm_purchase"
    assert eval inventory["gold"] == 419 and not inventory_has("copper_ingot") and not inventory_has("stone")
    exit

label forge_supply_shop_smoke_start:
    $ inventory["gold"] = 100
    call screen forge_supply_shop
    return

testcase forge_supply_shop_smoke:
    run Language(None)
    run Start("forge_supply_shop_smoke_start")
    assert id "academy_shop_list"
    click id "forge_buy_basic_hammer"
    assert eval "basic_hammer" in forge_owned_tools and inventory["gold"] == 100 - shop_retail_price(forge_tools["basic_hammer"][1])
    click id "forge_supply_materials"
    click id "forge_buy_brushwood"
    assert eval inventory_count("brushwood") == 1
    click id "player_panel_close"
    exit
