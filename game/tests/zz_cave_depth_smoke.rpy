init python:
    def cave_paths_to_goal(rooms, current, goal, path=()):
        path = path + (current,)
        if current == goal:
            return [path]
        return [route for target in rooms[current]["links"].values() if target not in path
                for route in cave_paths_to_goal(rooms, target, goal, path)]

    def cave_depth_check_layouts():
        for level in (1, 5, 20):
            for difficulty in starter_cave_difficulties:
                for two_bosses in ((False, True) if difficulty > 1 else (False,)):
                    rooms = starter_cave_generate_rooms(difficulty, level, two_bosses)
                    assert len(rooms) == starter_cave_room_count(difficulty, level)
                    assert len({room["map_pos"] for room in rooms.values()}) == len(rooms)
                    seen = set()
                    pending = ["entrance"]
                    while pending:
                        room_id = pending.pop()
                        if room_id in seen:
                            continue
                        seen.add(room_id)
                        x, y = rooms[room_id]["map_pos"]
                        for direction, target in rooms[room_id]["links"].items():
                            next_x, next_y = rooms[target]["map_pos"]
                            assert x == next_x or y == next_y
                            assert rooms[target]["links"][starter_cave_opposite[direction]] == room_id
                            pending.append(target)
                    assert seen == set(rooms)
                    assert rooms["entrance"]["map_pos"]==(0,0)
                    assert sum(len(r["links"]) for r in rooms.values())==2*(len(rooms)-1)
                    leaves = [k for k,r in rooms.items() if k!="entrance" and len(r["links"])==1]
                    assert all(rooms[k].get("boss") or rooms[k].get("treasure") for k in leaves)
                    assert rooms["guardian_hall"]["depth"]==max(r["depth"] for r in rooms.values())
                    assert sum(bool(r.get("boss")) for r in rooms.values())==1+int(two_bosses)
                    for k,r in rooms.items():
                        assert len(cave_paths_to_goal(rooms,"entrance",k)[0])==r["depth"]+1
                        for neighbor in r["links"].values():
                            x,y = rooms[neighbor]["map_pos"]
                            assert abs(x-r["map_pos"][0])+abs(y-r["map_pos"][1])==150
                    findings = starter_cave_roll_findings(difficulty, rooms)
                    assert len(set(findings.values())) == len(findings)
        assert len(dungeon_materials) == 114
        assert set(dungeon_material_groups) == set(dungeon_enemies) == set(encyclopedia_monsters)
        assert all(item_database[item]["type"] == "resource" for item in dungeon_materials)
        base = "images/locations/dungeons/plain_forward"
        files = [base + suffix + ".png" for suffix in
                 ("", "_evening", "_1", "_2_day", "_2_night", "_12", "_right", "_3_copy")]
        assert set(starter_cave_background_variants(base + ".png", files)) == {
            base + suffix + ".png" for suffix in ("", "_1", "_2", "_12")
        }
        assert starter_cave_background_variants(base + ".png", [base + "_2_day.png"]) == (base + "_2.png",)
        assert starter_cave_background_variants(base + ".webp", [base + "_2_day.png", base + "_2_night.webp"]) == (base + "_2.webp",)

testcase cave_depth_smoke:
    run Language(None)
    run Function(cave_depth_check_layouts)
    run Start("dungeon_reveal_smoke_start")
    run Function(calendar_set_hour,12)
    run Function(guild_test_unlock, "C")
    run SetDict(player, "level", 5)
    click id "starter_cave_entry"
    click "Сложная · 16 комн."
    advance until id "starter_cave_forward"
    assert eval starter_cave_difficulty() == 3 and len(starter_cave_current_rooms()) == 16
    assert eval all(dungeon_enemy_stats(room["enemy"], 3, room["route_risk"])["level"] > player["level"] for room in starter_cave_current_rooms().values() if "route_risk" in room)
    run SetDict(starter_cave_state, "layout", {})
    run SetDict(starter_cave_current_rooms()["inner_passage"], "background", "images/locations/dungeons/plain_forward.webp")
    assert eval nyra_energy["regular"]==energy_capacity-4
    assert not screen "dungeon_floor_plan"
    click id "starter_cave_map_open"
    assert id "starter_cave_map_current_entrance"
    click id "floor_close"
    assert not screen "dungeon_floor_plan"
    click id "starter_cave_forward"
    run SetDict(starter_cave_current_rooms()["ore_corridor"], "enemy", "crystal_crab")
    run SetDict(starter_cave_current_rooms()["ore_corridor"], "group_support", ())
    run SetDict(player["stats"], "spd", 50)
    click id "starter_cave_fight"
    assert eval squad_battle.units["enemy_0"]["entity"] == "crystal_crab"
    assert eval squad_battle.units["enemy_0"]["hp"] > deep_cave_enemies["crystal_crab"]["hp"]
    click id "squad_menu_attack"
    click id "squad_action_quick"
    click id "squad_aim_part"
    click id "squad_confirm"
    advance until id "squad_menu_attack"
    assert eval squad_battle.units["enemy_0"]["arm"] == 0
    click id "squad_menu_magic"
    run Function(renpy.random.pushback, [0.0, 0.0])
    click id "squad_action_spell"
    click id "squad_confirm"
    pause until id "room_claim" timeout 18
    click id "room_claim"
    pause until screen "say" timeout 15
    assert eval monster_victories("crystal_crab") == 1
    assert eval "ore_corridor" in starter_cave_state["defeated"]
    assert eval starter_cave_run["room_items"] >= 1 and not starter_cave_run["loot"]
    advance until id "starter_cave_forward"
    run SetDict(renpy.session, "cave_previous_background", starter_cave_background_path("ore_corridor"))
    run SetDict(renpy.session, "cave_background_count", len(starter_cave_background_variants("images/locations/dungeons/plain_forward.webp", renpy.list_files())))
    click id "starter_cave_forward"
    assert eval renpy.session["cave_background_count"] <= 1 or starter_cave_background_path("inner_passage") != renpy.session["cave_previous_background"]
    run SetDict(renpy.session, "cave_previous_background", starter_cave_background_path("inner_passage"))
    click id "starter_cave_back"
    assert eval renpy.session["cave_background_count"] <= 1 or starter_cave_background_path("ore_corridor") != renpy.session["cave_previous_background"]
    click id "starter_cave_back"
    click id "starter_cave_leave"
    click id "expedition_accept"
    advance until screen "say"
    assert eval sum(inventory_count(item) for item in dungeon_material_groups["crystal_crab"]) == 1

testcase cave_aggression_smoke:
    run Language(None)
    run Start("dungeon_reveal_smoke_start")
    run Function(calendar_set_hour,12)
    run Function(guild_test_unlock, "D")
    click id "starter_cave_entry"
    click "Средняя · 8 комн."
    advance until id "starter_cave_forward"
    run SetDict(player["talents"], "stealth", "invisibility")
    run SetDict(starter_cave_state, "defeated", ("ore_corridor",))
    click id "starter_cave_forward"
    click id "starter_cave_forward"
    run SetDict(renpy.session,"cave_side_room",next(k for k in starter_cave_current_rooms()["inner_passage"]["links"].values() if k!="ore_corridor"))
    run SetDict(starter_cave_current_rooms()[renpy.session["cave_side_room"]],"locked_door",False)
    run SetDict(starter_cave_current_rooms()[renpy.session["cave_side_room"]],"boss",False)
    run SetDict(starter_cave_current_rooms()[renpy.session["cave_side_room"]],"enemy","venom_spider")
    run SetDict(starter_cave_current_rooms()[renpy.session["cave_side_room"]],"group_support",())
    click id ("starter_cave_"+starter_cave_opposite[starter_cave_current_rooms()[renpy.session["cave_side_room"]]["retreat"]])
    advance until id "squad_menu_magic" timeout 15
    assert eval starter_cave_can_move(renpy.session["cave_side_room"],starter_cave_current_rooms()[renpy.session["cave_side_room"]]["retreat"])
    assert eval not starter_cave_bypass("venom_spider")
    run Function(bus_test_weaken)
    click id "squad_menu_magic"
    click id "squad_action_spell"
    click id "squad_confirm"
    pause until id "room_claim" timeout 18
    click id "room_claim"
    advance until id "starter_cave_map_open"
    assert not id "starter_cave_aggressive"
    click id ("starter_cave_"+starter_cave_current_rooms()[renpy.session["cave_side_room"]]["retreat"])
    assert eval starter_cave_state["room"]=="inner_passage"

label cave_two_bosses_smoke_start:
    $ training_permit = True
    $ dungeon_combat_taught = True
    $ calendar_start_day(3, 1)
    $ calendar_set_hour(12)
    $ player["stats"].update(matk=100, spd=50)
    $ guild_test_unlock("C")
    $ renpy.random.pushback([0.0])
    $ starter_cave_enter(3)
    $ starter_cave_state["room"] = "guardian_hall"
    jump starter_cave_explore

testcase cave_two_bosses_smoke:
    run Language(None)
    run Start("cave_two_bosses_smoke_start")
    advance until id "starter_cave_boss_progress"
    click id "starter_cave_map_open"
    assert id "starter_cave_icon_guardian_hall"
    assert id "starter_cave_icon_basalt_hall"
    click id "floor_close"
    assert eval starter_cave_boss_progress() == (0, 2)
    click id "starter_cave_fight"
    click id "squad_menu_magic"
    click id "squad_action_spell"
    click id "squad_confirm"
    pause until id "room_claim" timeout 18
    click id "room_claim"
    advance until id "starter_cave_inspect"
    assert eval starter_cave_boss_progress() == (1, 2) and not starter_cave_state["completed"]
    click id "starter_cave_map_open"
    assert not id "starter_cave_icon_guardian_hall"
    assert id "starter_cave_icon_basalt_hall"
    click id "floor_close"
    assert eval starter_cave_room_finding("guardian_hall") == "guardian_chest"
    run SetDict(starter_cave_state,"defeated",tuple(k for k in starter_cave_current_rooms() if k!="basalt_hall"))
    run Function(lockpicking_unlock,starter_cave_state["locks"],"basalt_hall")
    run SetDict(starter_cave_state,"locks",{k:{"is_locked":False} for k in starter_cave_current_rooms()})
    click id "starter_cave_map_open"
    click id "cave_node_basalt_hall"
    click id "cave_node_basalt_hall"
    advance until id "starter_cave_fight"
    assert eval starter_cave_state["room"] == "basalt_hall"
    click id "starter_cave_fight"
    click id "squad_menu_magic"
    click id "squad_action_spell"
    click id "squad_confirm"
    pause until id "room_claim" timeout 18
    click id "room_claim"
    advance until id "starter_cave_completed"
    assert eval starter_cave_boss_progress() == (2, 2) and starter_cave_state["completed"]
    assert eval starter_cave_room_finding("basalt_hall") == "basalt_chest"
    assert eval monster_victories("stone_guardian") == monster_victories("basalt_construct") == 1
    assert eval nyra_boss_victories() == 2

label cave_effect_smoke_start:
    $ dungeon_combat_taught = True
    $ player["stats"]["eva"] = 0
    $ player["stats"]["spd"] = 9
    call dungeon_combat("venom_spider") from cave_effect_smoke_after_combat
    return

testcase cave_effect_smoke:
    run Language(None)
    run Start("cave_effect_smoke_start")
    click id "squad_menu_defense"
    click id "squad_action_guard"
    click id "squad_confirm"
    click id "squad_end_turn"
    advance until eval squad_battle.units["nyra"]["effects"].get("poison") == 3
    advance until id "squad_menu_attack"
    run SetDict(renpy.session, "cave_hp_before_poison", squad_battle.units["nyra"]["hp"])
    run SetDict(squad_battle.units["nyra"]["stats"], "vit", 0)
    run Function(squad_battle.advance, squad_battle.units["nyra"], "guard")
    assert eval squad_battle.units["nyra"]["hp"] == renpy.session["cave_hp_before_poison"] - 3
    assert eval squad_battle.units["nyra"]["effects"]["poison"] == 2

label cave_exit_shower_start:
    $ day_01_completed = True
    $ training_permit = True
    $ calendar_start_day(4,1)
    $ calendar_set_hour(12)
    $ starter_cave_enter()
    $ starter_cave_state["room"] = "guardian_hall"
    $ starter_cave_win("guardian_hall")
    $ outings_since_shower = 1
    $ nyra_energy["regular"] = 2
    jump starter_cave_explore

testcase cave_exit_shower:
    run Start("cave_exit_shower_start")
    assert id "starter_cave_fast_exit"
    click id "starter_cave_fast_exit"
    click id "expedition_accept"
    pause until screen "say"
    assert eval starter_cave_run is None and renpy.showing("nyra happy")
    advance until id "hud_inventory"
    assert eval shower_hint_day == calendar_elapsed_days()
    run SetDict(world_state,"current_location","dormitory_5_bathroom")
    run Jump("academy_location")
    click id "take_shower"
    pause until id "take_shower"
    assert eval nyra_energy["regular"]==4 and outings_since_shower==0
    run SetDict(nyra_energy,"regular",energy_capacity-1)
    click id "take_shower"
    pause until id "take_shower"
    assert eval nyra_energy["regular"]==energy_capacity

label cave_boss_bonus_start:
    $ training_permit = True
    $ calendar_set_hour(12)
    python:
        assert starter_cave_enter()
        rooms = starter_cave_current_rooms()
        path = cave_paths_to_goal(rooms,"entrance","guardian_hall")[0]
        lockpicking_unlock(starter_cave_state["locks"],"guardian_hall")
        previous = path[-2]
        starter_cave_state["room"] = previous
        starter_cave_state["defeated"] = [previous]
        starter_cave_run["visited"] = list(path[:3]) + [previous]
        original_loot = exploration_loot
        try:
            exploration_loot = lambda *args, **kwargs: (0, {"slime_gel": 1})
            starter_cave_move("guardian_hall")
            starter_cave_move(previous)
            starter_cave_move("guardian_hall")
        finally:
            exploration_loot = original_loot
    "Проверка входа в зал босса."
    return

testcase cave_boss_bonus:
    run Start("cave_boss_bonus_start")
    pause until screen "say"
    assert eval starter_cave_state["room"]=="guardian_hall" and starter_cave_run["loot"]=={"slime_gel":1}
