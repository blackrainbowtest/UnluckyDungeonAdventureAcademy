label combat_controls_smoke_start:
    $ generated_equipment_save = True
    $ training_permit = True
    $ calendar_start_day(3, 1)
    $ calendar_set_hour(12)
    $ starter_cave_enter()
    scene expression starter_cave_backdrop("guardian_hall")
    show screen hud(story_mode=True, location_title=_("Начальная пещера"))
    $ starter_cave_state["room"] = "guardian_hall"
    $ cave_target = "stone_guardian"
    jump starter_cave_fight

testcase combat_enemy_inspection:
    run Language(None)
    run Start("combat_controls_smoke_start")
    advance until id "squad_menu_attack"
    assert eval len(squad_battle.units) == 2 and squad_battle.units["nyra"]["cell"] == (1, 1)
    assert eval squad_battle_target(squad_battle)["key"] == "enemy_0"
    click id "squad_menu_inspect"
    click id "squad_unit_enemy_0"
    assert eval squad_battle.inspected_unit("enemy")["arm"] == 8
    assert eval squad_battle.inspected_unit("enemy")["hp"] == 60
    assert not id "squad_confirm"

testcase combat_controls_desktop:
    if eval not renpy.variant("touch"):
        run Language(None)
        run Start("combat_controls_smoke_start")
        advance until id "squad_menu_attack"
        assert not id "hud_inventory"
        assert id "combat_turn_order"
        run Function(renpy.random.seed, 0)
        run SetDict(renpy.session, "combat_preview_rng", renpy.random.getstate())
        run SetDict(renpy.session, "combat_preview_mp", squad_battle.units["nyra"]["mp"])
        click id "squad_menu_attack"
        click id "squad_action_quick"
        click id "squad_action_heavy"
        click id "squad_action_normal"
        click id "squad_aim_part"
        assert eval squad_battle.units["enemy_0"]["hp"] == 60 and squad_battle.units["enemy_0"]["arm"] == 8
        assert eval squad_battle.units["nyra"]["mp"] == renpy.session["combat_preview_mp"] and renpy.random.getstate() == renpy.session["combat_preview_rng"]
        keysym "K_ESCAPE"
        assert not id "squad_confirm"
        click id "squad_action_normal"
        assert eval squad_battle_forecast(squad_battle, "normal", squad_battle_target(squad_battle)) == (4, 100, 100)
        click id "squad_confirm"
        pause until id "squad_menu_attack"
        assert eval squad_battle.units["enemy_0"]["hp"] == 53
        click id "combat_log"
        assert eval squad_battle.menu_group == "log" and bool(squad_battle.journal)
        keysym "K_ESCAPE"
        click id "squad_end_turn"
        click id "squad_menu_attack"
        click id "squad_action_normal"
        click id "squad_aim_part"
        click id "squad_confirm"
        pause until id "squad_menu_attack"
        assert eval squad_battle.units["enemy_0"]["arm"] == 4
        click id "squad_end_turn"
        click id "squad_menu_attack"
        click id "squad_action_normal"
        click id "squad_aim_part"
        click id "squad_confirm"
        pause until id "squad_menu_attack"
        assert eval squad_battle.units["enemy_0"]["arm"] == 0 and not squad_battle.units["enemy_0"]["charging"]
        click id "squad_end_turn"
        click id "squad_menu_attack"
        click id "squad_action_heavy"
        assert not id "squad_aim_part"
        run SetDict(squad_battle.units["enemy_0"]["stats"], "eva", -25)
        click id "squad_confirm"
        pause until id "squad_menu_attack"
        assert eval squad_battle.units["enemy_0"]["hp"] == 45

testcase combat_controls_touch:
    if eval renpy.variant("touch"):
        run Language(None)
        run Start("combat_controls_smoke_start")
        advance until id "squad_menu_attack"
        run Function(inventory_add, "health_potion")
        run SetDict(squad_battle.units["nyra"], "hp", 40)
        run SetDict(renpy.session, "ui13_potion_turn", squad_battle.units["nyra"]["time"])
        click id "squad_menu_items"
        click id "squad_action_potion_hp"
        keysym "K_ESCAPE"
        assert eval inventory_count("health_potion") == 1 and squad_battle.units["nyra"]["hp"] == 40
        click id "squad_action_potion_hp"
        click id "squad_confirm"
        pause until id "squad_menu_attack"
        assert eval inventory_count("health_potion") == 0 and squad_battle.units["nyra"]["hp"] == 90
        assert eval squad_battle.units["nyra"]["time"] == renpy.session["ui13_potion_turn"]
        assert eval squad_battle.actions_left("bonus") == 0 and squad_battle.actions_left("main") == 1
        run Function(inventory_add, "bread")
        click id "squad_end_turn"
        pause until id "squad_menu_items"
        click id "squad_menu_items"
        click id "squad_full_inventory"
        assert screen "nyra_character_sheet"
        click id ("inventory_select_resources_{}".format(next(index for index, stack in enumerate(inventory["slots"]["resources"]) if stack and stack[0] == "bread")))
        click id "inventory_consume"
        pause until id "squad_end_turn"
        assert not screen "nyra_character_sheet"
        assert eval squad_battle.actions_left("bonus") == 0 and squad_battle.actions_left("main") == 1
        assert eval squad_battle.units["nyra"]["max_hp"] == 105 and not inventory_has("bread")

label combat_redesign_save_start:
    $ generated_equipment_save = True
    $ hud_collapsed = True
    jump combat_controls_smoke_start

testcase combat_redesign_save_smoke:
    run Language(None)
    run Start("combat_redesign_save_start")
    advance until id "squad_menu_attack"
    click id "squad_menu_attack"
    click id "squad_action_heavy"
    click id "squad_aim_part"
    run Function(renpy.save, "combat-ui13-smoke")
    run SetDict(squad_battle.units["enemy_0"], "hp", 1)
    run SetVariable("hud_collapsed", False)
    run Function(renpy.load, "combat-ui13-smoke")
    pause until id "squad_menu_attack"
    assert eval hud_collapsed and squad_battle.units["enemy_0"]["hp"] == 60 and squad_battle.units["enemy_0"]["arm"] == 8
    assert not id "hud_inventory"
    click id "squad_menu_defense"
    click id "squad_action_retreat"
    click id "squad_confirm"
    advance until screen "say"
    assert eval squad_battle is None and hud_collapsed
    assert not id "hud_inventory"
    run Function(renpy.unlink_save, "combat-ui13-smoke")

testcase ui13_rollback_smoke:
    run Language(None)
    run Start("combat_controls_smoke_start")
    advance until id "squad_menu_attack"
    run SetDict(renpy.session, "ui13_before_attack_time", squad_battle.units["nyra"]["time"])
    click id "squad_menu_attack"
    click id "squad_action_normal"
    click id "squad_confirm"
    pause until id "squad_menu_attack"
    assert eval squad_battle.units["enemy_0"]["hp"] == 53
    keysym "K_PAGEUP"
    pause until id "squad_menu_attack"
    assert eval squad_battle.units["enemy_0"]["hp"] == 60 and squad_battle.units["nyra"]["first_strike"]
    assert eval squad_battle.units["nyra"]["time"] == renpy.session["ui13_before_attack_time"]
