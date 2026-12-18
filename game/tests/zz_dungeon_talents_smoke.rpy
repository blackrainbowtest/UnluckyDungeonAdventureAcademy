label dungeon_talents_world_start:
    $ training_permit = True
    $ dungeon_combat_taught = True
    $ calendar_start_day(3, 1)
    $ calendar_set_hour(12)
    $ player["talents"]["stealth"] = "invisibility"
    $ player["stats"]["matk"] = 100
    $ starter_cave_enter()
    $ starter_cave_state["findings"]["guardian_chest"] = "found"
    $ lockpicking_unlock(starter_cave_state["locks"], "guardian_chest")
    jump starter_cave_explore

testcase dungeon_talents_world:
    run Language(None)
    run Start("dungeon_talents_world_start")
    assert not id "starter_cave_heard_ore_corridor"
    click id "starter_cave_forward"
    click id "starter_cave_bypass"
    advance until id "starter_cave_forward"
    assert eval player["mp"] == 44 and not starter_cave_state["defeated"]
    assert eval starter_cave_room_enemy("ore_corridor") == "cave_bat"
    assert id "dungeon_room_enemy"
    assert id "starter_cave_inspect"
    assert id "starter_cave_fight"
    assert not id "starter_cave_bypass"
    click id "starter_cave_forward"
    assert id "starter_cave_map_current_inner_passage"
    click id "starter_cave_forward"
    click id "starter_cave_bypass"
    advance until id "starter_cave_harvest"
    assert eval player["mp"] == 38 and not starter_cave_state["completed"]
    assert eval starter_cave_room_enemy("guardian_hall") == "stone_guardian"
    assert id "starter_cave_fight"
    click id "starter_cave_harvest"
    assert eval starter_cave_state["findings"]["guardian_chest"] == "depleted"
    assert eval 14 <= starter_cave_run["gold"] <= 19
    assert eval any(inventory_has(item_id) for item_id in chest_loot_profiles["guardian_chest"]["items"])
    assert id "dungeon_room_enemy"
    exit

label training_invisibility_smoke_start:
    $ training_permit = True
    $ calendar_start_day(3, 1)
    $ calendar_set_hour(12)
    $ player["talents"]["stealth"] = "invisibility"
    $ training_enter()
    jump training_dungeon_explore

testcase training_invisibility_smoke:
    run Language(None)
    run Start("training_invisibility_smoke_start")
    click id "training_move_forward"
    assert id "dungeon_room_enemy"
    assert not id "training_inspect_niche"
    click id "training_room_encounter"
    advance until screen "choice"
    click "Стать невидимой (6 MP)"
    advance until id "training_inspect_niche"
    assert eval player["mp"] == 44 and training_room_enemy("slime_hall") == "slime"
    assert id "dungeon_room_enemy"
    assert id "training_room_encounter"
    click id "training_move_forward"
    assert eval training_run["room"] == "fork"
    click id "training_move_back"
    assert id "dungeon_room_enemy"
    assert id "training_inspect_niche"
    exit

label start_talent_preview:
    call screen create_nyra
    return

testcase dungeon_talent_creation:
    run Language(None)
    run Start("start_talent_preview")
    click id "create_talent_physical"
    assert id "create_select_endurance"
    click id "create_select_damage"
    assert eval player_talent("physical") == "damage"
    exit

testcase dungeon_talent_combat:
    run Language(None)
    run Start("combat_controls_smoke_start")
    advance until id "squad_menu_attack"
    run Show("nyra_skills")
    click id "nyra_sheet_tab_talents"
    assert id "nyra_talents_list"
    click id "nyra_sheet_tab_skills"
    assert not id "nyra_talents_list"
    click id "nyra_sheet_tab_talents"
    keysym "K_ESCAPE"
    assert not screen "nyra_skills"
    run Function(squad_battle.open_inventory)
    run SetDict(player["stats"], "vit", 10)
    run SetDict(player["stats"], "mana", 11)
    run SetDict(player["stats"], "matk", 14)
    run Function(player_sync_mana_capacity)
    run SetDict(player, "mp", 40)
    run Function(squad_battle.close_inventory)
    assert eval inventory_resource_capacity() == 32 and player["max_mp"] == 74
    click id "squad_menu_magic"
    assert id "squad_action_talent"
    click id "squad_action_talent"
    click id "squad_confirm"
    click id "squad_end_turn"
    advance until id "squad_menu_attack"
    assert eval squad_battle.units["nyra"]["used_talent"] and squad_battle.units["nyra"]["buff_turns"] == 2 and squad_battle.stat(squad_battle.units["nyra"], "vit") == 14
    assert eval squad_battle.units["nyra"]["mp"] == 43
    click id "squad_menu_defense"
    click id "squad_action_guard"
    click id "squad_confirm"
    click id "squad_end_turn"
    advance until id "squad_menu_attack"
    assert eval squad_battle.units["nyra"]["buff_turns"] == 1
    click id "squad_menu_defense"
    click id "squad_action_evade"
    click id "squad_confirm"
    click id "squad_end_turn"
    advance until id "squad_menu_attack"
    assert eval squad_battle.units["nyra"]["buff"] is None and squad_battle.stat(squad_battle.units["nyra"], "vit") == 10
    run SetDict(squad_battle.units["nyra"], "hp", 40)
    click id "squad_menu_magic"
    click id "squad_action_heal"
    click id "squad_confirm"
    click id "squad_end_turn"
    advance until id "squad_menu_attack"
    assert eval squad_battle.units["nyra"]["hp"] > 40 and squad_battle.units["nyra"]["mp"] == 42
    exit

label dungeon_mimic_smoke_start:
    $ training_permit = True
    $ dungeon_combat_taught = True
    $ calendar_start_day(3, 1)
    $ calendar_set_hour(12)
    $ player["stats"]["matk"] = 100
    $ starter_cave_enter()
    $ starter_cave_state["room"] = "guardian_hall"
    $ starter_cave_state["bypassed"] = ("guardian_hall",)
    $ starter_cave_state["findings"]["guardian_chest"] = "found"
    $ starter_cave_state["hazards"]["guardian_chest"] = "mimic"
    $ lockpicking_unlock(starter_cave_state["locks"], "guardian_chest")
    jump starter_cave_explore

testcase dungeon_mimic_smoke:
    run Language(None)
    run Start("dungeon_mimic_smoke_start")
    assert not id "starter_cave_hazard_detected"
    click id "starter_cave_harvest"
    advance until id "squad_menu_magic"
    assert eval squad_battle.units["enemy_0"]["entity"] == "cave_mimic"
    click id "squad_menu_magic"
    click id "squad_action_spell"
    click id "squad_confirm"
    advance until screen "say"
    assert eval squad_battle is None
    assert eval monster_victories("cave_mimic") == 1 and not starter_cave_state["completed"]
    exit

testcase dungeon_quick_dash_smoke:
    run Language(None)
    run Start("combat_controls_smoke_start")
    advance until id "squad_menu_attack"
    run SetDict(player["talents"], "stealth", "quick_dash")
    run SetDict(squad_battle.units["nyra"]["stats"], "eva", 0)
    run SetDict(squad_battle.units["nyra"], "hp", 1)
    run Function(renpy.random.seed, 0)
    click id "squad_menu_defense"
    click id "squad_action_guard"
    click id "squad_confirm"
    click id "squad_end_turn"
    advance until screen "say"
    assert eval player["hp"] == 1 and combat_dash_day == (1, 3)
    assert eval not dungeon_try_emergency_dash() and squad_battle is None
    exit
