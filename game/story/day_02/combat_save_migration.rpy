# Values read only when opening a save from the retired duel loop.
default combat_timeline = None
default combat_enemy = None
default combat_mp = 0
default combat_arm_hp = None
default combat_turn = 1
default combat_enemy_turns = 0
default combat_first_strike = False
default combat_staggered = False
default combat_stance = None
default combat_buff = None
default combat_buff_turns = 0
default combat_used_ability = False
default combat_player_effects = {}
default combat_feedback = ()
default combat_journal = ()
default combat_action = None
default combat_attack_target = None

init python:
    def dungeon_legacy_command(return_value):
        anchor = renpy.get_return_stack()[-1]
        action_return = renpy.game.script.lookup("dungeon_legacy_action_return")
        target_return = renpy.game.script.lookup("dungeon_legacy_target_return")
        if anchor in (action_return.name, action_return.next.name):
            if isinstance(return_value, tuple) and len(return_value) == 2:
                action, aim = return_value
            elif return_value in ("guard", "evade", "heal", "spell", "talent", "retreat"):
                action, aim = return_value, "body"
            else:
                return None
        elif anchor in (target_return.name, target_return.next.name) and return_value in ("body", "arm"):
            action, aim = combat_action, return_value
        else:
            return None
        target = "enemy_0" if action in squad_attack_actions else "nyra" if action == "heal" else None
        return action, target, aim == "arm"

    def dungeon_resume_legacy_state(monster_id, difficulty, route_risk):
        global combat_timeline, squad_battle, squad_previous_quick_menu
        battle = SquadCombat(monster_id, combat_hp, difficulty, route_risk, (), roster=())
        hero, enemy = battle.units["nyra"], battle.units["enemy_0"]
        hero.update(time=combat_timeline["nyra"], first_strike=combat_first_strike,
                    guard="evade" if combat_stance == "dodge" else combat_stance,
                    buff=combat_buff, buff_turns=combat_buff_turns, used_talent=combat_used_ability,
                    effects=dict(combat_player_effects))
        enemy.update(time=combat_timeline["enemy"], data=combat_enemy, stats=squad_enemy_stats(combat_enemy),
                     hp=combat_hp, max_hp=combat_enemy["hp"],
                     mp=combat_mp, arm=combat_enemy.get("arm_hp", 0) if combat_arm_hp is None else combat_arm_hp, turns=combat_enemy_turns,
                     charging="nyra" if combat_charging else None, staggered=combat_staggered)
        battle.journal = combat_journal
        battle.feedback = " ".join(renpy.translate_string(line) for line in combat_feedback)
        battle.turn_number = combat_turn
        battle.update_actor()
        renpy.hide("dungeon_nyra")
        renpy.hide(dungeon_enemy_sprite_tag(monster_id))
        renpy.hide_screen("combat_enemy_hud")
        renpy.hide_screen("dungeon_enemy_hp_labels", layer="master")
        combat_timeline = None
        squad_battle = battle
        squad_previous_quick_menu = quick_menu
        renpy.block_rollback()

label after_load:
    if squad_battle is not None:
        $ squad_battle.selection = None
    if combat_timeline is not None and squad_battle is None:
        $ dungeon_migrating_command = dungeon_legacy_command(_return)
        $ renpy.pop_call()
        $ dungeon_resume_legacy_state(monster_id, difficulty, route_risk)
        $ squad_battle.pending_command = dungeon_migrating_command
        $ dungeon_migrating_command = None
        jump dungeon_squad_resume
    return

label dungeon_restore_legacy_combat:
    $ dungeon_resume_legacy_state(monster_id, difficulty, route_risk)
    jump dungeon_squad_resume

screen dungeon_battle_controls(monster_id, feedback, mode="main"):
    timer 0.01 action Jump("dungeon_restore_legacy_combat")
