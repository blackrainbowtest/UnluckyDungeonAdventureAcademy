label equipment_smoke_start:
    $ generated_equipment_save = True
    # Изолируем бонусы экипировки от прибавки к атаке за сытость.
    $ character_satiety["nyra"] = satiety_start
    $ day_01_completed = True
    $ player["name"] = "Найра"
    $ add_momo_contact()
    $ inventory_add("gear_iron_sword", 2)
    $ inventory_add("gear_light_rapier")
    $ inventory_add("gear_canvas_bag")
    $ inventory_add("gear_copper_ring", 2)
    jump academy_location

testcase equipment_smoke:
    run Language(None)
    run Start("equipment_smoke_start")
    click id "hud_inventory"
    assert id "inventory_grid_resources"
    click id "nyra_sheet_tab_equipment"
    click id "equipment_slot_main_hand"
    assert id "equipment_candidate_1"
    assert not id "equipment_candidate_4"
    click id "equipment_candidate_1"
    click id "equipment_apply"
    assert eval inventory_count("gear_iron_sword") == 2 and nyra_equipped["main_hand"] == 1 and equipment_bonus("atk") == gear_instances[1]["stats"]["atk"]
    click id "equipment_candidate_3"
    assert id "equipment_delta_atk"
    click id "equipment_apply"
    assert eval nyra_equipped["main_hand"] == 3 and equipment_bonus("atk") == gear_instances[3]["stats"]["atk"]
    click id "equipment_slot_bag"
    click id "equipment_candidate_4"
    click id "equipment_apply"
    assert eval inventory_resource_capacity() == 38
    click id "equipment_slot_ring_left"
    click id "equipment_candidate_5"
    click id "equipment_apply"
    click id "equipment_slot_ring_right"
    click id "equipment_candidate_6"
    click id "equipment_apply"
    assert eval nyra_equipped["ring_left"] == 5 and nyra_equipped["ring_right"] == 6 and player["max_mp"] == player_start_max_mp + 4*(player_stat_value("mana")-5)
    click id "nyra_sheet_tab_inventory"
    click id "inventory_tab_equipment"
    assert id "inventory_equipped_3"
    assert not id "inventory_equipped_1"
    run Function(inventory_move, "equipment", 2, 0)
    assert id "inventory_equipped_3"
    run Function(equipment_wear, 5)
    assert eval equipment_durability(equipment_stack(3)) == equipment_max_durability(equipment_stack(3))-5 and equipment_durability(equipment_stack(1)) == equipment_max_durability(equipment_stack(1))
    run Function(equipment_wear, 1)
    assert eval inventory_has("gear_canvas_bag") and inventory_resource_capacity() == 38 and not gear_instances[4]["durability_enabled"] and equipment_durability(equipment_stack(4)) > 0
    click id "nyra_sheet_tab_contacts"
    assert id "nyra_contact_momo"
    click id "player_panel_close"
    run Function(renpy.save, "equipment-smoke")
    run SetDict(gear_instances[3], "durability_current", 0)
    run SetDict(nyra_equipped, "main_hand", 1)
    run Function(renpy.load, "equipment-smoke")
    pause until id "hud_skills"
    assert eval nyra_equipped["main_hand"] == 3 and equipment_durability(equipment_stack(3)) == equipment_max_durability(equipment_stack(3))-6 and inventory_has("gear_light_rapier")
    run Function(renpy.unlink_save, "equipment-smoke")
    click id "hud_skills"
    assert id "skills_free_points"
    assert not id "nyra_sheet_tab_talents"
label equipment_shop_smoke_start:
    $ inventory["gold"] = 1000
    $ market_refresh_all()
    $ shop_test_helm = power_generate("gear_leather_helm","shop",seed=23)
    $ shop_test_price = market_price(shop_test_helm["reference_vp"])
    $ market_stock["academy"]["rows"]["gear_leather_helm"] = dict(left=1,instance=shop_test_helm,price=shop_test_price,until=quest_now()//24+1)
    # Keep the tested button inside the viewport regardless of random gear offers.
    $ market_stock["academy"]["rows"] = {"gear_leather_helm": market_stock["academy"]["rows"]["gear_leather_helm"], **market_stock["academy"]["rows"]}
    call screen academy_shop
    jump academy_location

testcase equipment_shop_smoke:
    run Language(None)
    run Start("equipment_shop_smoke_start")
    click id "academy_shop_category_tool"
    assert id "academy_shop_uses_pickaxe"
    assert id "academy_shop_owned_pickaxe"
    click id "academy_shop_buy_pickaxe"
    assert eval inventory_count("pickaxe") == 1 and inventory_tool_uses(inventory["slots"]["resources"][0]) == 8
    click id "academy_shop_category_consumable"
    assert id "academy_shop_buy_lockpick"
    click id "academy_shop_category_equipment"
    assert not id "academy_shop_buy_bread"
    click id "academy_shop_buy_gear_leather_helm"
    assert eval inventory["gold"] == 1000-market_price(resource_vp("pickaxe"))-shop_test_price
    assert eval gear_instances[1]["generation_seed"] == 23 and inventory_count("gear_leather_helm")==1
    assert not id "academy_shop_buy_gear_leather_helm"
    click id "academy_shop_close"
    run Show("nyra_character_sheet")
    assert id "profile_stat_met"
    assert id "profile_stat_gold"
    assert eval renpy.get_widget("nyra_character_sheet", "profile_stat_met").text == ["0/"+str(len(character_profiles))]
    run Function(nyra_meet_character, "unknown_student")
    assert eval renpy.get_widget("nyra_character_sheet", "profile_stat_met").text == ["1/"+str(len(character_profiles))]
    run Function(inventory_add, "pickaxe")
    run Function(inventory_use_tool, "pickaxe")
    assert eval inventory_count("pickaxe") == 2 and inventory_tool_uses(inventory["slots"]["resources"][0]) == 7
    run Function(inventory_use_tool, "pickaxe")
    run Function(inventory_use_tool, "pickaxe")
    run Function(inventory_use_tool, "pickaxe")
    run Function(inventory_use_tool, "pickaxe")
    run Function(inventory_use_tool, "pickaxe")
    run Function(inventory_use_tool, "pickaxe")
    run Function(inventory_use_tool, "pickaxe", "copper_ore", 2)
    assert eval inventory_count("pickaxe") == 1 and inventory_count("copper_ore") == 2 and inventory_tool_uses(inventory["slots"]["resources"][1]) == 8
