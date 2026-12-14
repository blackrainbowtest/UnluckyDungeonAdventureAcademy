label squad_smoke_start:
    $ day01_add_momo_contact()
    $ player_contacts["momo"]["friendship"] = 60
    $ day_02_aurelia_met = True
    $ player_contacts["aurelia"] = {"friendship": 65}
    $ player_contacts["ironclad"] = {"friendship": 55}
    $ player["level"] = 5
    $ player["stats"].update(atk=100, spd=100)
    $ dungeon_combat_taught = True
    $ inventory_add("gear_iron_sword")
    $ inventory_add("health_potion")
    scene training_dungeon_bg
    jump academy_location

label squad_smoke_fight:
    $ squad_expedition_vitals["momo"] = (22, 12)
    scene training_dungeon_bg
    call dungeon_combat("slime", support=("cave_bat",)) from squad_smoke_fight_return
    $ squad_smoke_result = _return
    jump academy_location

testcase squad_management_battle_smoke:
    run Language(None)
    run Start("squad_smoke_start")
    click id "hud_inventory"
    click id "nyra_sheet_tab_squad"
    click id "squad_roster_1"
    assert id "squad_friend_list"
    assert not id "squad_invite_ironclad"
    click id "squad_invite_momo"
    click id "squad_roster_2"
    click id "squad_invite_aurelia"
    assert eval squad_members == ("momo", "aurelia", None, None)
    assert eval squad_formation[0] == (1, 1)
    click id "squad_passive_settings"
    click id "squad_passive_aurelia_mend"
    assert eval combat_passive_selected("aurelia") == "aurelia_mend"
    click id "squad_passive_close"
    assert not screen "squad_passive_picker"
    click id "squad_preset_wedge"
    click id "squad_cell_2_1"
    assert eval squad_formation[2] == (2, 1) and len(set(squad_formation)) == 5
    assert eval squad_allied_stats("aurelia")["matk"] > squad_allied_stats("aurelia")["atk"]
    click id "squad_roster_1"
    click id "squad_member_gear"
    click id "equipment_slot_main_hand"
    click id "equipment_candidate_1"
    click id "equipment_apply"
    assert eval equipment_loadout("momo")["main_hand"] == 1 and player_stat_value("atk") == 100
    click id "squad_gear_back"
    click id "player_panel_close"
    run Jump("squad_smoke_fight")
    pause until id "squad_menu_items"
    assert id "squad_hp_momo"
    assert id "squad_hp_enemy_1"
    click id "squad_unit_aurelia"
    assert eval squad_battle.inspected_unit("ally")["key"] == "aurelia" and squad_battle.actor == "nyra"
    click id "squad_unit_enemy_1"
    assert eval squad_battle.inspected_unit("ally")["key"] == "aurelia"
    assert eval squad_battle.inspected_unit("enemy")["key"] == "enemy_1" and squad_battle.actor == "nyra"
    assert not id "squad_inspect_next"
    click id "squad_menu_items"
    click id "squad_action_potion_hp"
    click id "squad_target_momo"
    pause until id "squad_menu_attack"
    assert eval squad_battle.units["momo"]["hp"] == 72 and not inventory_has("health_potion")
    click id "squad_menu_attack"
    click id "squad_action_normal"
    click id "squad_unit_enemy_1"
    pause until id "squad_menu_attack"
    assert eval squad_battle.units["enemy_1"]["hp"] == 0 and squad_battle.units["enemy_0"]["hp"] == squad_battle.units["enemy_0"]["max_hp"]
    run SetDict(squad_battle.units["enemy_0"], "hp", 1)
    click id "squad_menu_attack"
    click id "squad_action_normal"
    click id "squad_target_enemy_0"
    pause until id "hud_inventory"
    assert eval squad_smoke_result == "victory" and squad_battle_rewards == ("cave_bat",)
    assert eval equipment_condition[1] == 29 and squad_expedition_vitals["momo"][0] >= 72
    exit

testcase squad_timeline_smoke:
    run Language(None)
    run Start("squad_smoke_start")
    run SetDict(renpy.session, "squad_test_battle", SquadCombat("mana_wisp", None, 3, 1, ("cave_bat", "slime", "beetle", "cave_rat", "rootling", "moss_slug", "crystal_crab", "sporecap")))
    assert eval len({unit["cell"] for unit in renpy.session["squad_test_battle"].living("enemy")}) == 9
    assert eval set(renpy.session["squad_test_battle"].preview()) <= set(renpy.session["squad_test_battle"].units)
    run Function(squad_assign, 3, "momo")
    run Function(squad_move_member, 4, (2, 1))
    assert eval squad_members == (None, None, None, "momo") and squad_formation[4] == (2, 1)
    assert eval squad_allied_stats("momo", (2, 1))["spd"] == squad_allied_stats("momo")["spd"] + 2
    exit

label squad_cave_group_smoke_start:
    $ training_permit = True
    $ dungeon_combat_taught = True
    $ calendar_start_day(3, 1)
    $ calendar_set_hour(12)
    $ player["stats"].update(atk=100, spd=100)
    $ starter_cave_enter(2)
    $ starter_cave_state["room"] = next(key for key, room in starter_cave_current_rooms().items() if room.get("group_support"))
    $ squad_smoke_cave_support = starter_cave_current_rooms()[starter_cave_state["room"]]["group_support"][0]
    jump starter_cave_explore

testcase squad_cave_group_smoke:
    run Language(None)
    run Start("squad_cave_group_smoke_start")
    assert id "starter_cave_group_size"
    click id "starter_cave_fight"
    assert eval len(squad_battle.living("enemy")) == 2 and squad_battle.living("ally")[0]["key"] == "nyra"
    run SetDict(squad_battle.units["enemy_0"]["stats"], "eva", 0)
    run SetDict(squad_battle.units["enemy_1"]["stats"], "eva", 0)
    click id "squad_menu_attack"
    click id "squad_action_normal"
    click id "squad_target_enemy_0"
    pause until id "squad_menu_attack"
    click id "squad_menu_attack"
    click id "squad_action_normal"
    click id "squad_target_enemy_1"
    advance until id "starter_cave_inspect"
    assert eval monster_victories(squad_smoke_cave_support) == 1 and squad_battle is None
    exit
