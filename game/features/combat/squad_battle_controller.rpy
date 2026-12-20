default squad_battle = None
default squad_battle_rewards = ()

default squad_command_used = False

label dungeon_squad_combat(monster_id, starting_hp, difficulty, route_risk, support, background_kind=None, roster=None):
    $ squad_battle = SquadCombat(monster_id, starting_hp, difficulty, route_risk, support, roster=roster)
    $ squad_battle.background_kind = background_kind
    $ squad_battle.background_file = battle_location_background(background_kind)
    call dungeon_hide_expedition_scene from dungeon_after_hiding_expedition_scene
    call combat_intro from dungeon_after_combat_intro
    $ squad_previous_quick_menu = quick_menu
label dungeon_squad_resume:
    show screen squad_battle_backdrop(squad_battle)
    show screen squad_battle_scene(squad_battle)
    window hide None
    while not squad_battle.result():
        if squad_battle.units[squad_battle.actor]["side"] == "ally":
            $ squad_battle.prepare_actor()
            if not any(remaining for remaining, _ in squad_battle.action_budget.values()):
                $ _return = ("end_turn", None, False)
                $ squad_battle.pending_command = None
            elif squad_battle.pending_command is None:
                call screen squad_battle_controls(squad_battle)
            else:
                $ _return = squad_battle.pending_command
                $ squad_battle.pending_command = None
            $ squad_battle.target_mode = None
            $ squad_battle.aim_part = False
            $ squad_battle.menu_group = None
            $ squad_command_used = squad_resolve_visual(squad_battle, _return)
            $ squad_turn_used = squad_command_used and squad_battle.action_budget is None
        else:
            $ squad_command_used = True
            $ squad_turn_used = True
            $ renpy.pause(battle_visual_timing["enemy_ready"], hard=True, checkpoint=False)
            $ squad_resolve_visual(squad_battle)
        if squad_command_used and squad_battle.feedback:
            $ squad_battle.journal = (getattr(squad_battle, "journal", ()) + (squad_battle.feedback,))[-30:]
        if squad_command_used and not squad_battle.retreat and squad_battle.visual:
            if squad_battle.visual["approach"]:
                $ renpy.pause(squad_battle.visual["approach"], hard=True, checkpoint=False)
            $ squad_battle.visual["impact"] = True
            $ renpy.pause(squad_battle.visual["hold"], hard=True, checkpoint=False)
        $ squad_battle.visual = None
        if squad_turn_used:
            $ squad_battle.update_actor()
            $ squad_battle.turn_number = getattr(squad_battle, "turn_number", 1) + 1
    $ squad_outcome = squad_battle.result()
    $ achievement_unfinished_battle(squad_battle, squad_outcome)
    $ squad_defeated_support = squad_battle.finish(squad_outcome)
    $ squad_battle_rewards = squad_defeated_support if squad_outcome == "victory" else ()
    hide screen squad_battle_scene
    hide screen squad_battle_backdrop
    $ quick_menu = squad_previous_quick_menu
    $ squad_battle = None
    window auto
    if squad_outcome == "defeated" and dungeon_try_emergency_dash():
        "[dungeon_dash_message!t]"
        return "retreat"
    return squad_outcome

label dungeon_combat(monster_id, starting_hp=None, difficulty=1, route_risk=None, support=(), background_kind=None, roster=None):
    $ squad_battle_rewards = ()
    $ combat_pickpockets = ()
    call dungeon_squad_combat(monster_id, starting_hp, difficulty, route_risk, support, background_kind, roster) from dungeon_after_squad_combat
    return _return

# Statement anchors for saves paused in either version of the original duel UI.
label dungeon_combat_round:
    call screen dungeon_battle_controls(monster_id, combat_feedback)
label dungeon_legacy_action_return:
    $ combat_action = _return
    if combat_action in ("attack", "magic", "abilities"):
        call screen dungeon_battle_controls(monster_id, combat_feedback, mode=combat_action)
        $ combat_action = _return
    if combat_attack_target == "arm":
        call screen dungeon_battle_controls(monster_id, combat_feedback, mode="target")
label dungeon_legacy_target_return:
    $ combat_attack_target = _return
    jump dungeon_restore_legacy_combat

label dungeon_combat_enemy_turn:
label dungeon_combat_defeat:
    jump dungeon_restore_legacy_combat
