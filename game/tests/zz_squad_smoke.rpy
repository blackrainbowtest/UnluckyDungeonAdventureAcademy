label squad_smoke_start:
    $ add_momo_contact()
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
    click id "squad_growth"
    click id "stat_plus_atk"
    click id "stat_minus_atk"
    keysym "K_ESCAPE"
    click id "squad_passive_settings"
    click id "squad_passive_aurelia_mend"
    assert eval combat_passive_selected("aurelia") == "aurelia_mend"
    click id "squad_passive_close"
    assert not screen "squad_passive_picker"
    click id "squad_preset_wedge"
    pause 0.6
    click id "squad_cell_2_1"
    assert eval squad_formation[2] == (2, 1) and len(set(squad_formation)) == 5
    assert eval squad_allied_stats("aurelia")["matk"] > squad_allied_stats("aurelia")["atk"]
    click id "squad_roster_1"
    click id "squad_member_gear"
    click id "equipment_slot_main_hand"
    click id "equipment_candidate_1"
    click id "equipment_apply"
    assert eval equipment_loadout("momo")["main_hand"] == 1 and player_stat_value("atk") == 102
    click id "squad_gear_back"
    click id "player_panel_close"
    run Jump("squad_smoke_fight")
    pause until id "squad_menu_items"
    assert id "squad_hp_momo"
    assert id "squad_hp_enemy_1"
    click id "squad_menu_inspect"
    click id "squad_unit_aurelia"
    assert eval squad_battle.inspected_unit("ally")["key"] == "aurelia" and squad_battle.actor == "nyra"
    click id "squad_unit_enemy_1"
    assert eval squad_battle.inspected_unit("ally")["key"] == "aurelia"
    assert eval squad_battle.inspected_unit("enemy")["key"] == "enemy_1" and squad_battle.actor == "nyra"
    assert not id "squad_inspect_next"
    click id "squad_menu_items"
    click id "squad_action_potion_hp"
    click id "squad_unit_momo"
    click id "squad_confirm"
    pause until id "squad_menu_attack"
    assert eval squad_battle.units["momo"]["hp"] == 72 and not inventory_has("health_potion")
    click id "squad_menu_attack"
    click id "squad_action_normal"
    click id "squad_unit_enemy_1"
    click id "squad_confirm"
    pause until id "squad_menu_attack"
    assert eval squad_battle.units["enemy_1"]["hp"] == 0 and squad_battle.units["enemy_0"]["hp"] == squad_battle.units["enemy_0"]["max_hp"]
    assert not id "squad_unit_enemy_1"
    run SetDict(squad_battle.units["enemy_0"], "hp", 1)
    click id "squad_menu_attack"
    click id "squad_action_normal"
    click id "squad_unit_enemy_0"
    click id "squad_confirm"
    pause until id "hud_inventory"
    assert eval squad_smoke_result == "victory" and squad_battle_rewards == ("cave_bat",)
    assert eval 0 < gear_instances[1]["durability_current"] <= gear_instances[1]["durability_max"] and squad_expedition_vitals["momo"][0] >= 72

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

label squad_cave_group_smoke_start:
    $ training_permit = True
    $ dungeon_combat_taught = True
    $ calendar_start_day(3, 1)
    $ calendar_set_hour(12)
    $ player["stats"].update(atk=100, spd=100)
    $ guild_test_unlock("D")
    $ starter_cave_enter(2)
    $ starter_cave_state["room"] = next(key for key, room in starter_cave_current_rooms().items() if room.get("group_support"))
    $ squad_smoke_cave_support = starter_cave_current_rooms()[starter_cave_state["room"]]["group_support"][0]
    $ squad_smoke_support_wins_before = monster_victories(squad_smoke_cave_support)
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
    click id "squad_unit_enemy_0"
    click id "squad_confirm"
    click id "squad_end_turn"
    pause until id "squad_menu_attack"
    click id "squad_menu_attack"
    click id "squad_action_normal"
    click id "squad_unit_enemy_1"
    click id "squad_confirm"
    advance until id "starter_cave_inspect"
    assert eval monster_victories(squad_smoke_cave_support) == squad_smoke_support_wins_before + 1 and squad_battle is None
label ui13_compositions_start:
    $ dungeon_combat_taught = True
    $ player["stats"]["spd"] = 100
    $ ui13_compositions = (
        ((None,) * 4, ()),
        ((None,) * 4, ("cave_bat", "beetle")),
        (("momo", "aurelia", None, None), ()),
        (("momo", "aurelia", None, None), ("cave_bat", "beetle")),
        (("momo", "aurelia", "ironclad", None), ("cave_bat", "beetle", "cave_rat", "rootling", "moss_slug", "crystal_crab", "sporecap", "mana_wisp")),
    )
    $ ui13_case = 0
    while ui13_case < len(ui13_compositions):
        $ squad_members, ui13_support = ui13_compositions[ui13_case]
        scene training_dungeon_bg
        call dungeon_combat("slime", support=ui13_support) from ui13_compositions_return
        $ assert _return == "retreat"
        $ ui13_case += 1
    jump academy_location

testcase ui13_compositions_smoke:
    run Language(None)
    run Start("ui13_compositions_start")
    pause until id "squad_menu_attack"
    assert eval len(squad_battle.living("ally")) == 1 and len(squad_battle.living("enemy")) == 1
    assert eval squad_battle.units["nyra"]["cell"] == squad_battle.units["enemy_0"]["cell"] == (1, 1)
    run SetDict(renpy.session, "ui13_nyra_size", squad_battle_sprite_size(squad_battle.units["nyra"]))
    click id "squad_menu_defense"
    click id "squad_action_retreat"
    click id "squad_confirm"
    pause until eval ui13_case == 1 and renpy.get_screen("squad_battle_controls") is not None
    assert eval len(squad_battle.living("ally")) == 1 and len(squad_battle.living("enemy")) == 3
    click id "squad_unit_enemy_2"
    assert eval squad_battle_target(squad_battle)["key"] == "enemy_2"
    click id "squad_menu_defense"
    click id "squad_action_retreat"
    click id "squad_confirm"
    pause until eval ui13_case == 2 and renpy.get_screen("squad_battle_controls") is not None
    assert eval len(squad_battle.living("ally")) == 3 and len(squad_battle.living("enemy")) == 1
    assert eval squad_battle.units["enemy_0"]["cell"] == (1, 1)
    click id "squad_menu_defense"
    click id "squad_action_retreat"
    click id "squad_confirm"
    pause until eval ui13_case == 3 and renpy.get_screen("squad_battle_controls") is not None
    assert eval len(squad_battle.living("ally")) == 3 and len(squad_battle.living("enemy")) == 3
    click id "squad_menu_defense"
    click id "squad_action_retreat"
    click id "squad_confirm"
    pause until eval ui13_case == 4 and renpy.get_screen("squad_battle_controls") is not None
    assert eval len(squad_battle.living("ally")) == 4 and len(squad_battle.living("enemy")) == 9
    assert eval squad_battle_sprite_size(squad_battle.units["nyra"]) == renpy.session["ui13_nyra_size"]
    assert eval len({unit["cell"] for unit in squad_battle.living("enemy")}) == 9
    click id "squad_menu_defense"
    click id "squad_action_retreat"
    click id "squad_confirm"
    pause until id "hud_inventory"
    assert eval squad_battle is None and ui13_case == 5

label ui13_downed_ally_start:
    $ dungeon_combat_taught = True
    $ player["stats"]["spd"] = 100
    $ squad_members = ("momo", None, None, None)
    $ inventory_add("health_potion")
    scene training_dungeon_bg
    call dungeon_combat("slime") from ui13_downed_ally_return
    return

testcase ui13_downed_ally_smoke:
    run Language(None)
    run Start("ui13_downed_ally_start")
    pause until id "squad_menu_items"
    run SetDict(squad_battle.units["momo"], "hp", 1)
    run SetDict(squad_battle.units["momo"]["stats"], "vit", 0)
    run SetDict(squad_battle.units["momo"]["effects"], "poison", 2)
    run Function(squad_battle.advance, squad_battle.units["momo"], "guard")
    assert eval squad_battle.units["momo"]["hp"] == 0 and len(squad_battle.living("ally")) == 1
    click id "squad_menu_items"
    click id "squad_action_potion_hp"
    assert eval squad_battle_target(squad_battle)["key"] == "momo"
    click id "squad_confirm"
    pause until id "squad_menu_items"
    assert eval squad_battle.units["momo"]["hp"] > 0 and inventory_count("health_potion") == 0

init python:
    def squad_grid_matches(squad_battle):
        return (
            set(enemy_footprints) == set(enemy_role_ids) and
            len(squad_battle.units["enemy_0"]["cells"]) == 4 and
            len({c for u in squad_battle.living("enemy") for c in squad_cells(u)}) == 6 and
            squad_battle.adjacent_enemies(squad_battle.units["enemy_0"]) == [squad_battle.units["enemy_1"]] and
            len(squad_enemy_layout([("vishap", 0)])[0]) == 9 and
            [len(c) for c in squad_enemy_layout([("basalt_construct", 0), ("beetle", 1)])] == [6, 1] and
            [len(c) for c in squad_enemy_layout([("shade_hound", 1)] * 2)] == [2, 2]
        )

label squad_grid_smoke_start:
    $ player["stats"]["spd"] = 100
    $ dungeon_combat_taught = True
    scene training_dungeon_bg
    call dungeon_combat("crystal_crab", support=("beetle", "beetle"), background_kind="cave") from squad_grid_smoke_return
    return

testcase squad_grid_smoke:
    run Language(None)
    run Start("squad_grid_smoke_start")
    pause until id "squad_menu_attack"
    assert eval squad_grid_matches(squad_battle)
    click id "squad_unit_enemy_1"
    assert eval squad_battle_target(squad_battle)["key"] == "enemy_1"
    click id "squad_cell_enemy_0_3"
    assert eval squad_battle_target(squad_battle)["key"] == "enemy_0"
