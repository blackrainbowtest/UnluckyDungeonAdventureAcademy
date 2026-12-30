init python:
    def cave_rules_check():
        for action in ("guard","evade"):
            battle = SquadCombat("slime",None,1,None,(),roster=())
            battle.actor = "nyra"
            battle.background_kind = "boss_room"
            assert not battle.available("retreat")
            actor = battle.units["nyra"]
            assert squad_resolve_visual(battle,(action,None,False))
            assert combat_statuses(actor)[-1][0]==action
            actor["effects"]["burn"] = 2
            assert len(combat_statuses(actor))==2
        assert starter_cave_enter()
        assert cave_path("inner_passage") is None
        starter_cave_state["defeated"] = ("ore_corridor",)
        cave_route("inner_passage")
        assert starter_cave_state["room"]=="inner_passage"
        renpy.random.pushback([0.0])
        assert cave_search_door() and not cave_search_door()
        assert cave_path("vault0") is None
        lockpicking_unlock(starter_cave_state["locks"],"vault0")
        cave_route("vault0")
        assert starter_cave_room_finding("vault0")=="vault0_common_chest"
        assert not starter_cave_can_move("guardian_hall","back")

testcase cave_rules_check:
    run SetVariable("training_permit",True)
    run Function(calendar_start_day,3,1)
    run Function(calendar_set_hour,12)
    run Function(cave_rules_check)

testcase cave_map_tap:
    run Start("starter_cave_random_smoke_start")
    click id "starter_cave_map_open"
    click id "cave_node_ore_corridor"
    click id "cave_node_ore_corridor"
    pause until eval starter_cave_state["room"]=="ore_corridor" timeout 4
    assert not screen "dungeon_floor_plan"

label debug_grounds_start:
    $ day_01_completed = True
    $ world_state["current_location"] = "training_grounds"
    $ training_permit = False
    jump academy_location

testcase debug_grounds:
    run Start("debug_grounds_start")
    assert id "training_briefing"
    assert not id "starter_cave_entry"
    assert not id "training_entry"

testcase cave_potion_pickup:
    run Start("starter_cave_random_smoke_start")
    run SetDict(starter_cave_state, "layout", {"ore_corridor":"mana_stash"})
    click id "starter_cave_forward"
    click id "starter_cave_inspect"
    advance until id "starter_cave_harvest"
    click id "starter_cave_harvest"
    pause until screen "cave_finds"
    pause until screen "treasure_collect"
    pause until id "starter_cave_forward"
    assert eval inventory_has("mana_potion") and starter_cave_state["findings"]["mana_stash"]=="depleted"

label courtyard_debug_start:
    $ day_01_completed = True
    $ world_state["current_location"] = "academy_courtyard"
    $ world_state["unlocked_locations"] = list(academy_courtyard_destinations)
    jump academy_location

testcase courtyard_routes_debug:
    run Start("courtyard_debug_start")
    click id "academy_route_dormitory_5"
    assert eval world_state["current_location"]=="dormitory_5_corridor"

label cave_vault_start:
    $ training_permit = True
    $ calendar_start_day(3,1)
    $ calendar_set_hour(12)
    $ starter_cave_enter()
    $ starter_cave_state["defeated"] = ("ore_corridor",)
    $ cave_route("inner_passage")
    $ starter_cave_state["layout"] = {}
    $ inventory_add("lockpick")
    $ renpy.random.pushback([0.0])
    jump starter_cave_explore

testcase cave_vault_debug:
    run Start("cave_vault_start")
    click id "starter_cave_inspect"
    advance until screen "starter_cave_map"
    assert id ("starter_cave_door_"+starter_cave_opposite[next(iter(starter_cave_current_rooms()["vault0"]["links"]))])
    assert eval cave_path("vault0") is None
    click id ("starter_cave_door_"+starter_cave_opposite[next(iter(starter_cave_current_rooms()["vault0"]["links"]))])
    click id "door_pick"
    run Function(lockpicking_session.set_angle,lockpicking_session.record["target_angle"])
    click id "lockpicking_turn"
    pause until id "starter_cave_harvest" timeout 15
    assert eval starter_cave_state["room"]=="vault0"
    click id "starter_cave_harvest"
    pause until id "room_claim" timeout 15
    click id "room_claim"
    pause until id "starter_cave_map_open"
    assert eval starter_cave_room_finding("vault0")!="vault0_common_chest"
    click id ("starter_cave_"+next(iter(starter_cave_current_rooms()["vault0"]["links"])))
    assert eval starter_cave_state["room"]=="inner_passage"

testcase cave_force_smoke:
    run Start("starter_cave_random_smoke_start")
    run SetDict(starter_cave_current_rooms()["guardian_hall"],"locked_door",True)
    run SetDict(player["stats"],"atk",30)
    click id "starter_cave_forward"
    click id "starter_cave_forward"
    assert eval cave_path("guardian_hall") is None
    click id ("starter_cave_door_"+starter_cave_opposite[starter_cave_current_rooms()["guardian_hall"]["retreat"]])
    click id "door_cancel"
    assert eval cave_door_locked("guardian_hall")
    click id ("starter_cave_door_"+starter_cave_opposite[starter_cave_current_rooms()["guardian_hall"]["retreat"]])
    click id "door_force"
    click id "boss_enter"
    advance until id "starter_cave_fight"
    assert eval not cave_door_locked("guardian_hall") and starter_cave_state["room"]=="guardian_hall"
    assert eval nyra_energy["regular"]==energy_capacity-2

testcase dungeon_control_safety:
    run Language(None)
    run Start("starter_cave_random_smoke_start")
    click id "starter_cave_leave"
    click id "expedition_cancel"
    assert eval starter_cave_run is not None
    run SetVariable("squad_members",("momo",None,None,None))
    run SetDict(squad_expedition_vitals,"momo",(1,0))
    run SetDict(starter_cave_state,"defeated",())
    click id "starter_cave_forward"
    click id "starter_cave_fight"
    assert screen "expedition_prompt"
    assert eval len(dungeon_wounded())==1
    click id "expedition_cancel"
    run SetDict(player,"hp",1)
    run SetDict(player["stats"],"spd",100)
    click id "starter_cave_fight"
    assert eval len(dungeon_wounded())==2
    click id "expedition_accept"
    advance until id "squad_menu_attack" timeout 15

testcase cave_door_recoil_check:
    run SetVariable("training_permit", True)
    run Function(calendar_start_day, 3, 1)
    run Function(calendar_set_hour, 12)
    python:
        assert starter_cave_enter()
        rooms = starter_cave_current_rooms()
        door = next(iter(rooms[starter_cave_state["room"]]["links"].values()))
        damage = max(1, player_stat_value("atk"))
        rooms[door].update(locked_door=True, door_atk=1, door_hp=2*damage)
        hp_before = player["hp"]
        assert cave_door_locked(door)
        assert not cave_force_door(door)
        assert player["hp"] == hp_before - (damage+1)//2
        assert cave_door_hp(door)[0] == damage
        assert cave_force_door(door)
        assert player["hp"] == hp_before - (damage+1)//2
        assert not cave_door_locked(door)
