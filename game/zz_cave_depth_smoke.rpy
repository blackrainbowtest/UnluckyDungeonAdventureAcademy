init python:
    def cave_depth_check_layouts():
        opposite = {"forward": "back", "back": "forward", "left": "right", "right": "left"}
        for level in (1, 5, 20):
            for difficulty in starter_cave_difficulties:
                rooms = starter_cave_generate_rooms(difficulty, level)
                assert len(rooms) == starter_cave_room_count(difficulty, level)
                assert len({room["map_pos"] for room in rooms.values()}) == len(rooms)
                seen = set()
                pending = ["entrance"]
                while pending:
                    room_id = pending.pop()
                    if room_id in seen:
                        continue
                    seen.add(room_id)
                    for direction, target in rooms[room_id]["links"].items():
                        assert rooms[target]["links"][opposite[direction]] == room_id
                        pending.append(target)
                assert seen == set(rooms)
                findings = starter_cave_roll_findings(difficulty, rooms)
                assert len(set(findings.values())) == len(findings)
        assert len(dungeon_materials) == 114
        assert set(dungeon_material_groups) == set(dungeon_enemies)
        assert all(item_database[item]["type"] == "resource" for item in dungeon_materials)
        base = "images/locations/dungeons/plain_forward"
        files = [base + suffix + ".png" for suffix in
                 ("", "_evening", "_1", "_2_day", "_2_night", "_12", "_right", "_3_copy")]
        assert set(starter_cave_background_variants(base + ".png", files)) == {
            base + suffix + ".png" for suffix in ("", "_1", "_2", "_12")
        }
        assert starter_cave_background_variants(base + ".png", [base + "_2_day.png"]) == (base + "_2.png",)

    def cave_depth_map_viewport():
        return renpy.get_widget("starter_cave_map", "starter_cave_map_viewport")

testcase cave_depth_smoke:
    run Language(None)
    run Function(cave_depth_check_layouts)
    run Start("dungeon_reveal_smoke_start")
    run SetDict(player, "level", 5)
    click id "starter_cave_entry"
    click "Опасная · 16 комн."
    advance until id "starter_cave_forward"
    assert eval starter_cave_difficulty() == 3 and len(starter_cave_current_rooms()) == 16
    run SetDict(starter_cave_state, "layout", {})
    assert id "starter_cave_map_current_entrance"
    run SetDict(renpy.session, "cave_map_initial_y", cave_depth_map_viewport().yadjustment.value)
    drag pos (185, 575) to pos (185, 815)
    assert eval cave_depth_map_viewport().yadjustment.value < renpy.session["cave_map_initial_y"]
    click id "starter_cave_map_center"
    assert eval cave_depth_map_viewport().yadjustment.value == renpy.session["cave_map_initial_y"]
    click id "starter_cave_forward"
    run SetDict(starter_cave_current_rooms()["ore_corridor"], "enemy", "crystal_crab")
    run SetDict(player["stats"], "spd", 50)
    click id "starter_cave_fight"
    assert eval renpy.showing("dungeon_enemy_crystal_crab")
    assert eval combat_enemy["hp"] > deep_cave_enemies["crystal_crab"]["hp"]
    click id "combat_attack"
    click id "combat_quick"
    click id "combat_arm"
    advance until id "combat_attack"
    assert eval combat_arm_hp == 0
    click id "combat_magic"
    run Function(renpy.random.pushback, [0.0, 0.0])
    click id "combat_spell"
    advance until screen "say"
    assert eval monster_victories("crystal_crab") == 1
    assert eval "ore_corridor" in starter_cave_state["defeated"]
    assert eval sum(starter_cave_run["loot"].values()) == 1
    advance until id "starter_cave_forward"
    run SetDict(renpy.session, "cave_previous_background", starter_cave_background_path("ore_corridor"))
    run SetDict(renpy.session, "cave_background_count", len(starter_cave_background_variants("images/locations/dungeons/plain_forward.png", renpy.list_files())))
    click id "starter_cave_forward"
    assert eval renpy.session["cave_background_count"] <= 1 or starter_cave_background_path("inner_passage") != renpy.session["cave_previous_background"]
    run SetDict(renpy.session, "cave_previous_background", starter_cave_background_path("inner_passage"))
    click id "starter_cave_back"
    assert eval renpy.session["cave_background_count"] <= 1 or starter_cave_background_path("ore_corridor") != renpy.session["cave_previous_background"]
    click id "starter_cave_back"
    click id "starter_cave_leave"
    advance until screen "say"
    assert eval sum(inventory_count(item) for item in dungeon_material_groups["crystal_crab"]) == 1
    exit

testcase cave_aggression_smoke:
    run Language(None)
    run Start("dungeon_reveal_smoke_start")
    click id "starter_cave_entry"
    click "Сложная · 8 комн."
    advance until id "starter_cave_forward"
    run SetDict(player["talents"], "stealth", "invisibility")
    run SetDict(starter_cave_state, "defeated", ("ore_corridor",))
    run SetDict(starter_cave_current_rooms()["depth_0"], "enemy", "venom_spider")
    click id "starter_cave_forward"
    click id "starter_cave_forward"
    click id "starter_cave_forward"
    assert id "starter_cave_aggressive"
    assert not id "starter_cave_bypass"
    assert eval not starter_cave_can_move("depth_0", "forward")
    assert eval not starter_cave_can_move("depth_0", "right")
    assert eval starter_cave_can_move("depth_0", "back")
    run Function(starter_cave_move, "alcove_0")
    assert eval starter_cave_state["room"] == "depth_0"
    assert eval not starter_cave_bypass("venom_spider")
    click id "starter_cave_fight"
    click id "combat_magic"
    click id "combat_spell"
    advance until id "starter_cave_right"
    assert not id "starter_cave_aggressive"
    assert eval starter_cave_can_move("depth_0", "forward")
    click id "starter_cave_right"
    assert eval starter_cave_state["room"] == "alcove_0"
    exit

label cave_effect_smoke_start:
    $ dungeon_combat_taught = True
    $ player["stats"]["eva"] = 0
    $ player["stats"]["spd"] = 9
    call dungeon_combat("venom_spider") from cave_effect_smoke_after_combat
    return

testcase cave_effect_smoke:
    run Language(None)
    run Start("cave_effect_smoke_start")
    click id "combat_guard"
    advance until eval combat_player_effects.get("poison") == 3
    advance until id "combat_attack"
    run SetDict(renpy.session, "cave_hp_before_poison", player["hp"])
    run Function(dungeon_tick_player_effects)
    assert eval player["hp"] == renpy.session["cave_hp_before_poison"] - 3
    assert eval combat_player_effects["poison"] == 2
    exit
