label equipment_smoke_start:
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
    assert eval inventory_count("gear_iron_sword") == 2 and player_stat_value("atk") == 9 and player_stat_value("spd") == 4
    click id "equipment_candidate_3"
    assert id "equipment_delta_atk"
    click id "equipment_apply"
    assert eval player_stat_value("atk") == 7 and player_stat_value("spd") == 7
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
    assert eval nyra_equipped["ring_left"] == 5 and nyra_equipped["ring_right"] == 6 and player["max_mp"] == 66
    click id "nyra_sheet_tab_inventory"
    click id "inventory_tab_equipment"
    assert id "inventory_equipped_3"
    assert not id "inventory_equipped_1"
    run Function(inventory_move, "equipment", 2, 0)
    assert id "inventory_equipped_3"
    run Function(equipment_wear, 5)
    assert eval equipment_condition[3] == 19 and equipment_condition[1] == 30
    run SetDict(equipment_condition, 4, 1)
    run Function(equipment_wear, 1)
    assert eval inventory_has("gear_canvas_bag") and inventory_resource_capacity() == 38 and equipment_condition[4] == 0
    click id "nyra_sheet_tab_contacts"
    assert id "nyra_contact_momo"
    click id "player_panel_close"
    run Function(renpy.save, "equipment-smoke")
    run SetDict(equipment_condition, 3, 0)
    run SetDict(nyra_equipped, "main_hand", 1)
    run Function(renpy.load, "equipment-smoke")
    pause until id "hud_skills"
    assert eval nyra_equipped["main_hand"] == 3 and equipment_condition[3] == 18 and inventory_has("gear_light_rapier")
    run Function(renpy.unlink_save, "equipment-smoke")
    click id "hud_skills"
    assert id "skills_free_points"
    click id "nyra_sheet_tab_talents"
    assert id "nyra_talents_list"
    assert not id "skills_free_points"
    click id "nyra_sheet_tab_skills"
    assert id "skills_free_points"
    exit

label equipment_speed_smoke_start:
    $ day_01_completed = True
    $ player["stats"]["spd"] = 5
    $ player["talents"]["stealth"] = None
    $ inventory_add("gear_iron_sword")
    $ inventory_add("gear_soft_boots")
    $ equipment_set("main_hand", equipment_choices("main_hand")[0][2])
    $ heavy_loadout_battle = SquadCombat("stone_guardian", None, 1, None, (), roster=())
    $ boots_serial = equipment_choices("feet")[0][2]
    $ equipment_set("feet", boots_serial)
    $ light_loadout_battle = SquadCombat("stone_guardian", None, 1, None, (), roster=())
    $ equipment_condition[boots_serial] = 0
    $ broken_boots_battle = SquadCombat("stone_guardian", None, 1, None, (), roster=())
    jump academy_location

testcase equipment_speed_smoke:
    run Language(None)
    run Start("equipment_speed_smoke_start")
    assert eval all("spd" in gear["stats"] for gear in nyra_equipment_items.values() if gear["slot"] in ("main_hand", "off_hand", "head", "shoulders", "hands", "body", "legs", "feet", "cloak"))
    assert eval heavy_loadout_battle.units["nyra"]["stats"]["spd"] == 4 and heavy_loadout_battle.preview()[0] == "enemy_0"
    assert eval light_loadout_battle.units["nyra"]["stats"]["spd"] == 6 and light_loadout_battle.preview()[0] == "nyra"
    assert eval light_loadout_battle.actor == "nyra" and heavy_loadout_battle.actor == "enemy_0"
    assert eval light_loadout_battle.gap(light_loadout_battle.units["nyra"]) < heavy_loadout_battle.gap(heavy_loadout_battle.units["nyra"])
    assert eval broken_boots_battle.units["nyra"]["stats"]["spd"] == 4 and broken_boots_battle.preview()[0] == "enemy_0"
    exit

label equipment_shop_smoke_start:
    $ inventory["gold"] = 85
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
    assert eval inventory["gold"] == 6 and equipment_durability(equipment_stack(1)) == 22
    click id "academy_shop_buy_gear_leather_helm"
    assert eval inventory["gold"] == 6 and nyra_adventure_stats["gold_spent"] == 79
    click id "academy_shop_close"
    run Show("nyra_character_sheet")
    assert id "profile_stat_met"
    assert id "profile_stat_gold"
    assert eval renpy.get_widget("nyra_character_sheet", "profile_stat_met").text == ["0/9"]
    run Function(nyra_meet_character, "unknown_student")
    assert eval renpy.get_widget("nyra_character_sheet", "profile_stat_met").text == ["1/9"]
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
    exit

label hard_enemy_magic_smoke_start:
    $ player["stats"].update(spd=6, mdef=18)
    $ dungeon_combat_taught = True
    $ inventory_add("gear_iron_sword")
    $ equipment_set("main_hand", 1)
    call dungeon_combat("mana_wisp", starting_hp=20, difficulty=3, route_risk=1) from hard_enemy_magic_smoke_done
    $ hard_enemy_magic_result = _return
    jump academy_location

testcase hard_enemy_magic_smoke:
    run Language(None)
    run Start("hard_enemy_magic_smoke_start")
    advance until id "squad_menu_attack"
    assert eval squad_battle.units["enemy_0"]["level"] > player["level"] and squad_battle.units["enemy_0"]["mp"] == 20
    click id "squad_menu_defense"
    click id "squad_action_guard"
    click id "squad_confirm"
    click id "squad_end_turn"
    advance until eval squad_battle.units["enemy_0"]["hp"] > 20
    advance until eval "shock" in squad_battle.units["nyra"]["effects"]
    advance until id "squad_menu_attack"
    assert eval squad_battle.units["enemy_0"]["mp"] == 6 and squad_battle.units["nyra"]["effects"]["shock"] == 2
    assert eval 98 <= squad_battle.units["nyra"]["hp"] < 100
    click id "squad_menu_defense"
    click id "squad_action_retreat"
    click id "squad_confirm"
    advance until id "hud_inventory"
    assert eval hard_enemy_magic_result == "retreat" and equipment_condition[1] == 29
    exit

label equipment_defeat_smoke_start:
    $ player.update(name="Найра", hp=1)
    $ dungeon_combat_taught = True
    $ inventory_add("gear_canvas_bag")
    $ equipment_set("bag", 1)
    call dungeon_combat("mana_wisp", difficulty=3) from equipment_defeat_smoke_done
    $ equipment_defeat_result = _return
    jump academy_location

testcase equipment_defeat_smoke:
    run Language(None)
    run Start("equipment_defeat_smoke_start")
    click id "squad_menu_defense"
    click id "squad_action_guard"
    click id "squad_confirm"
    click id "squad_end_turn"
    advance until id "hud_inventory"
    assert eval equipment_defeat_result == "defeated" and equipment_condition[1] == 23
    exit
