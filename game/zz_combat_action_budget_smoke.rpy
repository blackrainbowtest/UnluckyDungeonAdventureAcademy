label combat_action_budget_equipment_start:
    $ training_permit = True
    $ inventory_add("gear_canvas_bag")
    $ action_test_bag = item_database["gear_canvas_bag"]
    $ action_test_stats = dict(action_test_bag["stats"], main_actions=1, bonus_actions=-1)
    $ item_database = dict(item_database, gear_canvas_bag=dict(action_test_bag, stats=action_test_stats))
    $ equipment_set("bag", equipment_choices("bag")[0][2])
    $ squad_battle = SquadCombat("stone_guardian", None, 1, None, (), roster=("momo",))
    $ squad_battle.actor = "nyra"
    $ squad_battle.units["nyra"]["time"] = 0
    $ squad_battle.units["nyra"]["hp"] = 70
    $ squad_battle.units["nyra"]["mp"] = 20
    call screen combat_action_budget_model_test
    return

screen combat_action_budget_model_test():
    textbutton _("Проверка") id "combat_action_budget_test"

testcase combat_action_budget_equipment:
    run Start("combat_action_budget_equipment_start")
    assert eval squad_battle.actions_left("main") == 2 and squad_battle.actions_left("bonus") == 0
    run Function(squad_battle.ally_turn, "guard")
    assert eval squad_battle.actions_left("main") == 1 and squad_battle.units["nyra"]["time"] == 0
    assert eval squad_battle.units["nyra"]["hp"] == 70 and squad_battle.units["nyra"]["mp"] == 20
    assert eval not squad_battle.available("spell") and not squad_battle.available("talent")
    run Function(squad_battle.ally_turn, "evade")
    assert eval squad_battle.action_budget is None and squad_battle.units["nyra"]["time"] > 0
    assert eval squad_battle.units["nyra"]["hp"] == 70 + squad_battle.stat(squad_battle.units["nyra"], "vit") // 4
    run SetField(squad_battle, "actor", "momo")
    assert eval squad_battle.actions_left("main") == 1 and squad_battle.actions_left("bonus") == 1
    exit

testcase combat_action_budget_ui:
    run Language(None)
    run Start("combat_controls_smoke_start")
    advance until id "squad_action_budget"
    assert id "squad_actions_main"
    assert id "squad_actions_bonus"
    assert eval squad_battle.actions_left("main") == 1 and squad_battle.actions_left("bonus") == 1
    run SetDict(renpy.session, "action_budget_test_time", squad_battle.units["nyra"]["time"])
    run SetDict(renpy.session, "action_budget_test_turn", getattr(squad_battle, "turn_number", 1))
    click id "squad_menu_defense"
    click id "squad_action_guard"
    click id "squad_confirm"
    pause until id "squad_actions_main"
    assert eval squad_battle.actions_left("main") == 0 and squad_battle.actions_left("bonus") == 1
    assert eval squad_battle.units["nyra"]["time"] == renpy.session["action_budget_test_time"]
    run Function(renpy.save, "action-budget-mid-turn")
    run SetField(squad_battle, "action_budget", None)
    run Function(renpy.load, "action-budget-mid-turn")
    pause until id "squad_actions_main"
    assert eval squad_battle.actions_left("main") == 0 and squad_battle.actions_left("bonus") == 1
    run Function(renpy.unlink_save, "action-budget-mid-turn")
    click id "squad_menu_magic"
    click id "squad_action_talent"
    keysym "K_ESCAPE"
    assert eval squad_battle.actions_left("bonus") == 1 and not squad_battle.units["nyra"]["used_talent"]
    click id "squad_action_talent"
    click id "squad_confirm"
    pause until id "squad_actions_bonus"
    assert eval squad_battle.units["nyra"]["used_talent"] and squad_battle.units["nyra"]["buff_turns"] == 2
    assert eval squad_battle.turn_number > renpy.session["action_budget_test_turn"]
    assert eval squad_battle.actions_left("main") == 1 and squad_battle.actions_left("bonus") == 1
    run SetDict(renpy.session, "action_budget_test_turn", squad_battle.turn_number)
    click id "squad_end_turn"
    pause until id "squad_actions_bonus"
    assert eval squad_battle.turn_number > renpy.session["action_budget_test_turn"]
    exit
