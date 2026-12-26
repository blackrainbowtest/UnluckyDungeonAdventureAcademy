init python:
    def check_strike_actions():
        for family in ("fist","dagger","sword","hammer"):
            for attack in ("quick","normal","heavy"):
                assert renpy.loadable("audio/sfx/strikes/{}_{}.ogg".format(family,attack))
        for action in ("quick","normal","heavy","guard","evade"):
            battle = SquadCombat("stone_guardian",None,1,None,(),roster=())
            battle.actor = "nyra"
            battle.prepare_actor()
            assert battle.actions_left("bonus")==1
            target = "enemy_0" if action in battle_motion else None
            assert squad_resolve_visual(battle,(action,target,False))
            assert battle.action_budget is None
            if target:
                assert battle.visual["windup"]>0 and battle.visual["strike"].endswith("_"+action+".ogg")
        assert inventory_add("gear_light_rapier")
        equipment_set("main_hand",equipment_serial)
        assert strike_family(battle.units["nyra"])=="dagger"
        assert inventory_add("gear_iron_sword")
        equipment_set("main_hand",equipment_serial)
        assert strike_family(battle.units["nyra"])=="sword"

testcase strike_actions:
    run Function(check_strike_actions)

testcase combat_action_budget_ui:
    run Language(None)
    run Start("combat_controls_smoke_start")
    advance until id "squad_action_budget"
    assert id "squad_actions_main"
    assert id "squad_actions_bonus"
    run SetDict(renpy.session, "action_budget_test_time", squad_battle.units["nyra"]["time"])
    run SetDict(renpy.session, "action_budget_test_turn", squad_battle.turn_number)
    click id "squad_menu_magic"
    click id "squad_action_talent"
    keysym "K_ESCAPE"
    assert eval squad_battle.actions_left("bonus") == 1 and not squad_battle.units["nyra"]["used_talent"]
    click id "squad_action_talent"
    click id "squad_confirm"
    pause until id "squad_actions_main"
    assert eval squad_battle.actions_left("main") == 1 and squad_battle.actions_left("bonus") == 0
    assert eval squad_battle.units["nyra"]["time"] == renpy.session["action_budget_test_time"]
    run Function(renpy.save, "action-budget-mid-turn")
    run SetField(squad_battle, "action_budget", None)
    run Function(renpy.load, "action-budget-mid-turn")
    pause until id "squad_actions_main"
    assert eval squad_battle.actions_left("main") == 1 and squad_battle.actions_left("bonus") == 0
    run Function(renpy.unlink_save, "action-budget-mid-turn")
    click id "squad_menu_defense"
    click id "squad_action_guard"
    click id "squad_confirm"
    pause until id "squad_actions_bonus" timeout 12
    assert eval squad_battle.turn_number > renpy.session["action_budget_test_turn"]
    assert eval squad_battle.actions_left("main") == 1 and squad_battle.actions_left("bonus") == 1
    run SetDict(renpy.session, "action_budget_test_turn", squad_battle.turn_number)
    click id "squad_menu_attack"
    click id "squad_action_quick"
    click id "squad_confirm"
    pause until id "squad_actions_bonus" timeout 12
    assert eval squad_battle.turn_number > renpy.session["action_budget_test_turn"]
