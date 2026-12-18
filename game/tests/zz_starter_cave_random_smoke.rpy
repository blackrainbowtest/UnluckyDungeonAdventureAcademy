label starter_cave_random_smoke_start:
    $ training_permit = True
    $ calendar_start_day(3, 1)
    $ calendar_set_hour(12)
    $ starter_cave_enter()
    $ starter_cave_state["defeated"] = ("ore_corridor",)
    $ inventory_add("lockpick")
    jump starter_cave_explore

testcase starter_cave_random_smoke:
    run Language(None)
    run Start("starter_cave_random_smoke_start")
    run SetDict(renpy.session, "udaa_cave_test_rolls", [starter_cave_roll_findings(1) for index in range(200)])
    assert eval any(not layout for layout in renpy.session["udaa_cave_test_rolls"])
    assert eval {finding for layout in renpy.session["udaa_cave_test_rolls"] for finding in layout.values()} == {row[0] for row in starter_cave_finding_weights}
    assert eval all(sum(finding in ("ore_vein", "tin_vein") for finding in layout.values()) <= 1 for layout in renpy.session["udaa_cave_test_rolls"])
    run SetDict(starter_cave_state, "layout", {"ore_corridor": "coin_purse", "inner_passage": "common_chest"})
    click id "starter_cave_forward"
    click id "starter_cave_inspect"
    advance until id "starter_cave_harvest"
    click id "starter_cave_harvest"
    assert eval starter_cave_run["gold"] == 1
    assert not id "starter_cave_harvest"
    click id "starter_cave_forward"
    assert id "starter_cave_map_current_inner_passage"
    click id "starter_cave_inspect"
    advance until id "starter_cave_lockpick"
    run SetDict(starter_cave_state, "hazards", {})
    click id "starter_cave_lockpick"
    assert eval lockpicking_session.rarity == "common" and lockpicking_session.difficulty["stages"] == 1
    run Function(lockpicking_session.set_angle, lockpicking_session.record["target_angle"])
    click id "lockpicking_turn"
    pause until eval starter_cave_state["findings"]["common_chest"] == "depleted"
    assert eval 2 <= starter_cave_run["gold"] <= 4
    assert eval nyra_adventure_stats.get("chests_opened") == 1
    click id "starter_cave_forward"
    assert id "starter_cave_map_current_guardian_hall"
    assert eval starter_cave_room_enemy("guardian_hall") == "stone_guardian"
    exit

testcase starter_cave_trap_ore_smoke:
    run Language(None)
    run Start("starter_cave_random_smoke_start")
    run SetDict(starter_cave_state, "layout", {"ore_corridor": "tin_vein", "inner_passage": "trapped_bundle"})
    click id "starter_cave_forward"
    click id "starter_cave_inspect"
    advance until id "starter_cave_harvest_problem"
    assert eval not renpy.get_widget("starter_cave_actions", "starter_cave_harvest").is_sensitive()
    run Function(inventory_add, "pickaxe")
    run SetDict(starter_cave_state, "hazards", {})
    click id "starter_cave_harvest"
    assert eval 1 <= inventory_count("tin_ore") <= 3 and nyra_energy["regular"] == 5
    assert eval nyra_adventure_stats["ore_mined"] == inventory_count("tin_ore") and inventory_tool_uses(inventory["slots"]["resources"][1]) == 7
    click id "starter_cave_forward"
    click id "starter_cave_inspect"
    advance until id "starter_cave_hazard_detected"
    click id "starter_cave_harvest"
    advance until id "starter_cave_map_current_inner_passage"
    assert eval player["hp"] == 88
    assert eval starter_cave_state["findings"]["trapped_bundle"] == "depleted"
    exit

testcase daily_food_smoke:
    run Language(None)
    run Start("starter_cave_random_smoke_start")
    run Function(inventory_add, "bread", 2)
    run Function(inventory_add, "jam")
    run Function(inventory_add, "bread_with_jam")
    run Function(inventory_add, "vegetable_soup")
    run Show("nyra_inventory")
    click id "inventory_select_resources_1"
    click id "inventory_consume"
    assert eval player["max_hp"] == 105 and player["hp"] == 105 and inventory_count("bread") == 1
    run Hide("nyra_inventory")
    run Function(inventory_consume_food, "bread")
    assert eval player["max_hp"] == 105
    run Function(inventory_consume_food, "jam")
    assert eval player["max_mp"] == 55
    run Function(inventory_consume_food, "bread_with_jam")
    assert eval player["max_hp"] == 115 and player["max_mp"] == 65
    run Function(inventory_consume_food, "vegetable_soup")
    run Function(change_player_hp, -20)
    run Function(dungeon_combat_regenerate)
    assert eval player["hp"] == 101
    run Function(calendar_set_hour, 23)
    assert eval player["max_hp"] == 115 and daily_food_bonuses["combat_hp_regen"] == 5
    run Function(calendar_advance_hour)
    assert eval player["max_hp"] == 100 and player["max_mp"] == 50 and player["hp"] == 100 and player["mp"] == 50
    assert eval not daily_food_bonuses
    exit
