label lockpicking_smoke_start:
    $ generated_equipment_save = True
    $ training_permit = True
    $ dungeon_combat_taught = True
    $ calendar_start_day(3, 1)
    $ calendar_set_hour(12)
    $ starter_cave_enter()
    $ starter_cave_state["room"] = "guardian_hall"
    $ starter_cave_state["bypassed"] = ("guardian_hall",)
    $ starter_cave_state["findings"]["guardian_chest"] = "found"
    $ inventory_add("lockpick", 2)
    jump starter_cave_explore

testcase lockpicking_rules_smoke:
    run Language(None)
    run Start("lockpicking_smoke_start")
    assert eval lockpicking_power() == 5.0
    assert eval [row["stages"] for row in lockpicking_difficulties.values()] == [1, 2, 5, 5, 6]
    assert eval abs(lockpicking_amplitude(0, 0, lockpicking_difficulties["common"]) - 0.6) < 0.001
    assert eval abs(lockpicking_amplitude(0, 0, lockpicking_difficulties["legendary"]) - 4.8) < 0.001
    assert eval lockpicking_amplitude(-90, 90, lockpicking_difficulties["common"]) == 6.0
    run SetDict(player["stats"], "eva", 10)
    assert eval lockpicking_power() == 8.0
    run SetDict(player["stats"], "spd", 10)
    assert eval lockpicking_power() == 10.0
    assert eval lockpicking_amplitude(0, 0, lockpicking_difficulties["legendary"]) < 4.8
    click id "starter_cave_lockpick"
    assert id "lockpicking_title"
    assert eval inventory_count("lockpick") == 2
    run SetDict(lockpicking_session.record, "target_angle", 42.0)
    drag pos (1280, 650) to pos (1455, 650)
    assert eval abs(lockpicking_session.angle - 42.0) < 0.5
    if eval not renpy.variant("touch"):
        keysym "K_RIGHT"
        assert eval abs(lockpicking_session.angle - 45.0) < 0.5
        keysym "K_a"
        keysym "K_SPACE"
    else:
        click id "lockpicking_turn"
    pause until eval lockpicking_session.phase == "searching" and lockpicking_session.record["completed_stages"] == 1
    assert eval inventory_count("lockpick") == 2
    assert eval abs(lockpicking_session.record["target_angle"] - 42.0) >= 22.0
    run Function(setattr, renpy.store, "lockpicking_smoke_target", lockpicking_session.record["target_angle"])
    click id "lockpicking_stop"
    assert id "starter_cave_lockpick"
    assert eval inventory_count("lockpick") == 2
    click id "starter_cave_lockpick"
    assert eval lockpicking_session.record["target_angle"] == lockpicking_smoke_target
    assert eval lockpicking_session.record["completed_stages"] == 1
    run Function(lockpicking_session.set_angle, -100 if lockpicking_smoke_target >= 0 else 100)
    assert eval abs(lockpicking_session.angle) == 90.0
    click id "lockpicking_turn"
    run Function(lockpicking_session.confirm)
    pause until eval lockpicking_session.phase == "pick_breaking"
    assert eval inventory_count("lockpick") == 1
    pause until eval lockpicking_session.phase == "searching"
    assert eval lockpicking_session.angle == 0.0
    assert eval lockpicking_session.record["completed_stages"] == 1 and lockpicking_session.record["target_angle"] == lockpicking_smoke_target
    run Function(lockpicking_session.set_angle, lockpicking_smoke_target)
    if eval not renpy.variant("touch"):
        keysym "K_RETURN"
    else:
        click id "lockpicking_turn"
    pause until id "room_claim" timeout 15
    click id "room_claim"
    pause until eval starter_cave_state["findings"]["guardian_chest"] == "depleted"
    assert eval inventory_count("lockpick") >= 1
    assert eval 14 <= starter_cave_run["room_gold"] <= 19
    assert eval sum(inventory_count(item_id) for item_id in chest_loot_profiles["guardian_chest"]["items"]) > 1
    assert not id "starter_cave_lockpick"
    assert not id "starter_cave_harvest"
    assert eval not starter_cave_finding_locked("guardian_chest")
    assert eval nyra_adventure_stats.get("locks_picked") == nyra_adventure_stats.get("chests_opened") == 1

testcase lockpicking_key_smoke:
    run Language("english")
    run Start("lockpicking_smoke_start")
    run Function(quest_accept, "test_chest")
    run Function(inventory_remove, "lockpick")
    click id "starter_cave_lockpick"
    assert eval renpy.get_widget("lockpicking_screen", "lockpicking_title").text == ["Lockpicking · Guardian’s Chest"]
    run SetDict(lockpicking_session.record, "target_angle", 60.0)
    run Function(lockpicking_session.set_angle, -60)
    click id "lockpicking_turn"
    pause until eval lockpicking_session.phase == "no_lockpicks"
    assert eval inventory_count("lockpick") == 0
    assert eval renpy.get_widget("lockpicking_screen", "lockpicking_status").text == ["No Lockpicks"]
    run Function(lockpicking_session.confirm)
    assert eval lockpicking_session.phase == "no_lockpicks"
    click id "lockpicking_stop"
    assert eval inventory_count("lockpick") == 0 and starter_cave_finding_locked("guardian_chest")
    run Function(inventory_add, "academy_key")
    assert eval not starter_cave_use_chest_key("guardian_chest")
    run Function(inventory_add, "guardian_chest_key")
    click id "starter_cave_unlock_key"
    pause until id "room_claim" timeout 15
    click id "room_claim"
    assert eval quest_status("test_chest") == "ready"
    assert eval starter_cave_state["findings"]["guardian_chest"] == "depleted"
    assert eval 14 <= starter_cave_run["room_gold"] <= 19
    assert eval any(inventory_has(item_id) for item_id in chest_loot_profiles["guardian_chest"]["items"])
    assert eval not inventory_has("guardian_chest_key") and inventory_has("academy_key")
    run Function(inventory_add, "guardian_chest_key")
    assert eval not starter_cave_use_chest_key("guardian_chest") and inventory_count("guardian_chest_key") == 1
    assert eval not nyra_adventure_stats.get("locks_picked") and nyra_adventure_stats.get("chests_opened") == 1

testcase boss_key_drop_smoke:
    run Language(None)
    run Start("lockpicking_smoke_start")
    assert eval 0 < starter_cave_boss_key_drop_chance < 100
    run SetDict(starter_cave_state, "rooms", starter_cave_generate_rooms(2, 1, True))
    run SetVariable("starter_cave_boss_key_drop_chance", 0)
    run Function(test_room_boss, "guardian_hall")
    assert eval not inventory_has("guardian_chest_key")
    run Function(inventory_add, "guardian_chest_key")
    run SetVariable("starter_cave_boss_key_drop_chance", 100)
    run Function(test_room_boss, "basalt_hall")
    assert eval inventory_count("guardian_chest_key") == 2
    run Function(test_room_boss, "basalt_hall")
    assert eval inventory_count("guardian_chest_key") == 2
    run Function(starter_cave_use_chest_key, "basalt_chest", _update_screens=False)
    assert eval not starter_cave_finding_locked("basalt_chest") and inventory_count("guardian_chest_key") == 1

testcase chest_loot_full_bag:
    run Language(None)
    run Start("lockpicking_smoke_start")
    run Function(inventory_add, "lockpick", 18)
    run Function(inventory_add, "bread", 620)
    run Function(inventory_add, "guardian_chest_key")
    click id "starter_cave_unlock_key"
    pause until id "room_claim" timeout 15
    click id "room_claim"
    pause until id "starter_cave_harvest"
    assert eval starter_cave_state["chests"]["guardian_chest"]["items"]
    assert eval not inventory_has("guardian_chest_key") and not starter_cave_finding_locked("guardian_chest")
    assert eval starter_cave_state["chests"]["guardian_chest"]["gold"] == 0
    assert eval 14 <= starter_cave_run["room_gold"] <= 19
    run SetDict(renpy.session, "chest_loot_pending", dict(starter_cave_state["chests"]["guardian_chest"]["items"]))
    run SetDict(renpy.session, "chest_loot_gold", starter_cave_run["room_gold"])
    run SetDict(player, "level", 10)
    click id "starter_cave_harvest"
    pause until id "room_claim" timeout 15
    click id "room_claim"
    pause until id "starter_cave_harvest"
    assert eval starter_cave_state["chests"]["guardian_chest"]["items"] == renpy.session["chest_loot_pending"]
    assert eval starter_cave_run["room_gold"] == renpy.session["chest_loot_gold"]
    run Function(inventory_remove, "bread", 160)
    click id "starter_cave_harvest"
    pause until id "room_claim" timeout 15
    click id "room_claim"
    pause until eval starter_cave_state["findings"]["guardian_chest"] == "depleted"
    assert eval all(inventory_count(item) == amount + (20 if item == "lockpick" else 0) for item, amount in renpy.session["chest_loot_pending"].items())
    assert eval starter_cave_run["room_gold"] == renpy.session["chest_loot_gold"]

testcase lockpicking_save_smoke:
    run Language(None)
    run Start("lockpicking_smoke_start")
    click id "starter_cave_lockpick"
    run Function(lockpicking_session.set_angle, lockpicking_session.record["target_angle"])
    click id "lockpicking_turn"
    pause until eval lockpicking_session.phase == "searching" and lockpicking_session.record["completed_stages"] == 1
    run SetDict(renpy.session, "udaa_lockpicking_saved_target", lockpicking_session.record["target_angle"])
    run Function(lockpicking_session.set_angle, -90 if lockpicking_session.record["target_angle"] >= 0 else 90)
    click id "lockpicking_turn"
    pause until eval lockpicking_session.phase == "pick_breaking"
    run Function(renpy.save, "lockpicking-smoke-state")
    run SetDict(lockpicking_session.record, "completed_stages", 0)
    run SetDict(lockpicking_session.record, "target_angle", 0.0)
    run Function(renpy.load, "lockpicking-smoke-state")
    pause until screen "lockpicking_screen"
    pause until eval lockpicking_session.phase == "searching"
    assert eval lockpicking_session.record["completed_stages"] == 1
    assert eval lockpicking_session.record["target_angle"] == renpy.session["udaa_lockpicking_saved_target"]
    assert eval inventory_count("lockpick") == 1
    click id "lockpicking_stop"
    run Function(renpy.unlink_save, "lockpicking-smoke-state")
