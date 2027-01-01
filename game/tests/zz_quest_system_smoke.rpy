label quest_smoke_start:
    $ generated_equipment_save = True
    $ day_01_completed = True
    $ dungeon_combat_taught = True
    $ world_state["current_location"] = "academy_hall"
    $ world_state["unlocked_locations"].append("quest_board")
    $ calendar_start_day(3, 1)
    $ last_class_day = calendar_elapsed_days()
    jump academy_location

testcase quest_hover_smoke:
    run Function(quest_accept, "test_visit")
    run Function(quest_track, "test_visit")
    run Show("academy_quests", journal=True)
    move id "quest_row_test_visit"
    assert eval not button_feedback_layer.allows_overlay(renpy.get_widget("academy_quests", "quest_row_test_visit"))
    assert eval button_feedback_layer.allows_overlay(renpy.get_widget("academy_quests", "quest_tab_archive"))
    click id "quest_board_close"
    run Show("quest_tracker")
    move id "quest_tracker_toggle"
    assert eval not button_feedback_layer.allows_overlay(renpy.get_widget("quest_tracker", "quest_tracker_toggle"))
    click id "quest_tracker_toggle"
    assert eval quest_tracker_collapsed
    click id "quest_tracker_toggle"
    assert not eval quest_tracker_collapsed

testcase quest_board_smoke:
    run Language(None)
    run Start("quest_smoke_start")
    click id "academy_order"
    assert not id "academy_order"
    click id "quest_row_test_momo"
    assert not id "quest_accept"
    click id "quest_row_test_visit"
    click id "quest_accept"
    assert eval quest_status("test_visit") == "accepted"
    click id "quest_track"
    assert eval quest_tracked == "test_visit"
    run Function(quest_visit, "training_grounds")
    assert id "quest_claim"
    click id "quest_claim"
    run Function(quest_claim, "test_visit")
    assert eval quest_completed("test_visit") and inventory["gold"] == 2
    click id "quest_tab_available"
    click id "quest_row_test_momo"
    click id "quest_accept"
    run Function(character_change_friendship, "momo", "talk", 1)
    click id "quest_claim"
    assert eval quest_completed("test_momo") and player["exp"] == 3
    click id "quest_board_close"
    assert id "academy_order"
    click id "hud_inventory"
    click id "nyra_sheet_tab_quests"
    assert not id "quest_tab_available"
    click id "quest_tab_archive"
    assert id "quest_row_test_momo"
    assert screen "nyra_character_sheet"
    assert not screen "academy_quests"
    click id "nyra_sheet_tab_inventory"
    assert id "inventory_close"
    click id "inventory_close"
    click id "academy_order"
    click id "quest_rank_E"
    click id "quest_row_test_chest"
    click id "quest_accept"
    click id "quest_cancel"
    click "Да"
    assert eval quest_status("test_chest") == "cancelled"
    assert screen "academy_quests"
    assert not screen "confirm"
    assert id "quest_tab_available"
    click id "quest_tab_available"
    click id "quest_rank_E"
    click id "quest_row_test_chest"
    click id "quest_accept"
    assert eval quest_status("test_chest") == "accepted"
    run Function(inventory_add, "slime", 2)
    click id "quest_tab_available"
    click id "quest_row_academy_slime_order"
    click id "quest_accept"
    click id "quest_claim"
    click "Нет"
    assert eval inventory_count("slime") == 2 and not quest_completed("academy_slime_order")
    click id "quest_claim"
    click "Да"
    assert eval quest_completed("academy_slime_order") and not inventory_has("slime")

testcase quest_inventory_period_smoke:
    run Language("english")
    run Start("quest_smoke_start")
    assert eval quest_name("test_copper") == "Copper Vein"
    run Function(inventory_add, "slime", 2)
    run Function(quest_accept, "academy_slime_order")
    assert eval quest_status("academy_slime_order") == "ready"
    run Function(quest_claim, "academy_slime_order")
    assert eval inventory["gold"] == academy_order_gold and not inventory_has("slime")
    run Function(quest_accept, "test_copper")
    run Function(inventory_add, "copper_ore", 3)
    assert eval quest_status("test_copper") == "progress"
    run Function(quest_event, "gather", "copper_ore", 1, unique="vein-a")
    run Function(quest_event, "gather", "copper_ore", 1, unique="vein-a")
    assert eval quest_progress("test_copper", 0) == 1
    run Function(quest_cancel, "test_copper")
    assert eval quest_status("test_copper") == "cancelled"
    run Function(quest_accept, "test_copper")
    assert eval quest_progress("test_copper", 0) == 0
    run Function(quest_event, "gather", "copper_ore", 2, unique="vein-b")
    run Function(inventory_add, "bread", 620)
    assert eval quest_status("test_copper") == "ready" and inventory_occupied("resources") == 32
    run Function(quest_claim, "test_copper")
    assert eval inventory_count("copper_ore") == 3 and quest_status("test_copper") == "ready" and not inventory_has("lockpick")
    run Function(inventory_remove, "bread", 20)
    run Function(quest_claim, "test_copper")
    run Function(quest_claim, "test_copper")
    assert eval inventory_count("copper_ore") == 1 and inventory_count("lockpick") == 1
    run Function(quest_accept, "test_slimes")
    run Function(record_monster_victory, "slime")
    run Function(quest_claim, "test_slimes")
    assert eval not quest_can_accept("test_slimes") and not quest_can_accept("test_copper")
    run Function(calendar_start_day, 4, 1)
    assert eval quest_can_accept("test_slimes") and not quest_can_accept("test_copper")
    run Function(calendar_start_day, 9, 1)
    assert eval quest_can_accept("test_copper")
    run Function(calendar_start_day, 3, 1)
    assert eval quest_can_accept("test_copper") and quest_completed("test_copper")

testcase quest_save_deadline_smoke:
    run Language(None)
    run Start("quest_smoke_start")
    run Function(quest_accept, "test_lesson")
    run Function(academy_finish_lesson, (11, 12, "magic"))
    run Function(quest_claim, "test_lesson")
    run Function(quest_accept, "test_chest")
    run Function(quest_accept, "test_copper")
    run Function(quest_event, "gather", "copper_ore")
    run Function(renpy.save, "quest-smoke")
    run Function(calendar_start_day, 6, 1)
    assert eval quest_status("test_chest") == "failed"
    run Function(renpy.load, "quest-smoke")
    pause until id "academy_order"
    assert eval quest_completed("test_lesson") and quest_status("test_chest") == "accepted"
    assert eval quest_progress("test_copper", 0) == 1
    run Function(quest_claim, "test_lesson")
    assert eval player["exp"] == academy_daily_lesson_xp + 3

label quest_reward_types_start:
    $ item_database = dict(item_database, quest_fixture={"name": "Token", "type": "quest", "max_stack": 1})
    $ quest_definitions = dict(quest_definitions)
    $ quest_definitions["test_visit"] = dict(quest_definitions["test_visit"], rewards={"items": {"gear_canvas_bag": 1, "quest_fixture": 1}, "recipes": ("honey_apple",), "friendship": {"momo": 4}, "unlock": ("test_chest",)})
    $ quest_definitions["test_chest"] = dict(quest_definitions["test_chest"], hidden=True)
    jump quest_smoke_start

testcase quest_reward_types_smoke:
    run Language(None)
    run Start("quest_reward_types_start")
    assert eval not quest_can_accept("test_chest") and not kitchen_knows_recipe("honey_apple")
    run Function(quest_accept, "test_visit")
    run Function(quest_visit, "training_grounds")
    run Function(quest_claim, "test_visit")
    assert eval inventory_occupied("equipment") == 1 and equipment_stack(equipment_serial)[0] == "gear_canvas_bag"
    assert eval inventory_occupied("quest") == 1 and inventory_occupied("resources") == 0
    assert eval kitchen_knows_recipe("honey_apple") and character_friendship("momo") == 44
    assert eval quest_can_accept("test_chest")

testcase quest_order_reload_smoke:
    run Language(None)
    run Start("quest_smoke_start")
    run Function(inventory_add, "slime", academy_order_slime)
    run Function(quest_accept, "academy_slime_order")
    run Function(quest_claim, "academy_slime_order")
    run Function(renpy.retain_after_load)
    run Function(renpy.save, "quest-order-reload")
    run Function(renpy.load, "quest-order-reload")
    pause until id "academy_order"
    assert eval quest_completed("academy_slime_order") and not quest_can_accept("academy_slime_order")
    run Function(quest_claim, "academy_slime_order")
    assert eval inventory["gold"] == academy_order_gold

label quest_rollback_start:
    $ quest_accept("test_slimes")
    "До победы."
    $ record_monster_victory("slime")
    $ quest_claim("test_slimes")
    "После победы."
    return

testcase quest_rollback_smoke:
    run Language(None)
    run Start("quest_rollback_start")
    advance until eval quest_completed("test_slimes")
    assert eval inventory["gold"] == 3
    keysym "K_PAGEUP"
    pause until eval quest_status("test_slimes") == "accepted"
    assert eval inventory["gold"] == 0 and monster_victories("slime") == 0

testcase quest_copper_source_smoke:
    run Language(None)
    run Start("starter_cave_random_smoke_start")
    run Function(quest_accept, "test_copper")
    run Function(inventory_add, "pickaxe")
    run SetDict(starter_cave_state, "layout", {"ore_corridor": "ore_vein"})
    click id "starter_cave_forward"
    click id "starter_cave_inspect"
    advance until id "starter_cave_harvest"
    run SetDict(starter_cave_state, "hazards", {})
    run SetDict(starter_cave_state, "mining_yields", {"ore_vein": 2})
    click id "starter_cave_harvest"
    click id "vein_hit"
    click id "vein_hit"
    click id "vein_hit"
    pause until id "starter_cave_forward"
    assert eval inventory_count("copper_ore") == 2 and quest_status("test_copper") == "ready"
