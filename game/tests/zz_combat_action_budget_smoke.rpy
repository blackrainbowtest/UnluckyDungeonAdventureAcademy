testcase combat_action_budget_ui:
    run Language(None)
    run Start("combat_controls_smoke_start")
    advance until id "squad_action_budget"
    assert id "squad_actions_main"
    assert id "squad_actions_bonus"
    assert eval squad_battle.actions_left("main") == 1 and squad_battle.actions_left("bonus") == 1
    run SetDict(renpy.session, "action_budget_test_time", squad_battle.units["nyra"]["time"])
    run SetDict(renpy.session, "action_budget_test_turn", squad_battle.turn_number)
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
