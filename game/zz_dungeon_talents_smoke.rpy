label dungeon_talents_world_start:
    $ training_permit = True
    $ dungeon_combat_taught = True
    $ calendar_start_day(3, 1)
    $ calendar_set_hour(12)
    $ player["talents"]["stealth"] = "invisibility"
    $ player["talents"]["cat"] = "hearing"
    $ player["stats"]["matk"] = 100
    $ starter_cave_enter()
    $ starter_cave_state["findings"]["guardian_chest"] = "found"
    $ lockpicking_unlock(starter_cave_state["locks"], "guardian_chest")
    jump starter_cave_explore

testcase dungeon_talents_world:
    run Language(None)
    run Start("dungeon_talents_world_start")
    assert id "starter_cave_heard_ore_corridor"
    assert id "starter_cave_heard_guardian_hall"
    run SetDict(player["talents"], "cat", "instinct")
    assert eval starter_cave_route("entrance") == ("entrance", "ore_corridor", "inner_passage", "guardian_hall")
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
    advance until id "combat_attack"
    run Show("nyra_skills")
    click id "nyra_sheet_tab_talents"
    assert id "nyra_talents_list"
    click id "nyra_sheet_tab_skills"
    assert not id "nyra_talents_list"
    click id "nyra_sheet_tab_talents"
    keysym "K_ESCAPE"
    assert not screen "nyra_skills"
    run SetDict(player["stats"], "vit", 10)
    run SetDict(player["stats"], "mana", 11)
    run SetDict(player["stats"], "matk", 14)
    run Function(player_sync_mana_capacity)
    run SetDict(player, "mp", 40)
    assert eval inventory_resource_capacity() == 17 and player["max_mp"] == 74
    click id "combat_abilities"
    assert id "combat_talent"
    assert eval not renpy.get_widget("dungeon_battle_controls", "combat_damage").is_sensitive()
    click id "combat_talent"
    advance until id "combat_attack"
    assert eval combat_turn == 2 and combat_buff_turns == 2 and dungeon_combat_stat("vit") == 14
    assert eval player["mp"] == 43
    click id "combat_guard"
    advance until id "combat_attack"
    assert eval combat_buff_turns == 1
    click id "combat_evade"
    advance until id "combat_attack"
    assert eval combat_buff is None and dungeon_combat_stat("vit") == 10
    run SetDict(player, "hp", 40)
    click id "combat_magic"
    assert eval not renpy.get_widget("dungeon_battle_controls", "combat_fire").is_sensitive()
    click id "combat_heal"
    advance until id "combat_attack"
    assert eval player["hp"] > 40 and player["mp"] == 42
    exit

label dungeon_mimic_smoke_start:
    $ training_permit = True
    $ dungeon_combat_taught = True
    $ calendar_start_day(3, 1)
    $ calendar_set_hour(12)
    $ player["talents"]["cat"] = "cat_vision"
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
    assert id "starter_cave_hazard_detected"
    click id "starter_cave_harvest"
    advance until id "combat_magic"
    assert eval renpy.showing("starter_cave_mimic")
    click id "combat_magic"
    click id "combat_spell"
    advance until screen "say"
    assert eval not renpy.showing("starter_cave_mimic")
    assert eval monster_victories("cave_mimic") == 1 and not starter_cave_state["completed"]
    exit

testcase dungeon_quick_dash_smoke:
    run Language(None)
    run Start("combat_controls_smoke_start")
    advance until id "combat_attack"
    run SetDict(player["talents"], "stealth", "quick_dash")
    run SetDict(player["stats"], "eva", 0)
    run SetDict(player, "hp", 1)
    run Function(renpy.random.seed, 0)
    click id "combat_guard"
    advance until screen "say"
    assert eval player["hp"] == 1 and combat_dash_day == (1, 3)
    assert eval not dungeon_try_emergency_dash() and combat_hp == 60
    exit
