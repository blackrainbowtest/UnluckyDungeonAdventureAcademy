default squad_command_used = False

label dungeon_squad_combat(monster_id, starting_hp, difficulty, route_risk, support, background_kind=None):
    $ squad_battle = SquadCombat(monster_id, starting_hp, difficulty, route_risk, support, roster=squad_members)
    $ squad_battle.background_kind = background_kind
    hide day01_nyra_sprite
    hide starter_cave_nyra
    hide screen starter_cave_map
    hide training_slime_sprite
    hide training_beetle_sprite
    hide screen training_dungeon_map
    if not dungeon_combat_taught:
        "Очередь вверху показывает, кто ходит следующим. Скорость и выбранная атака влияют на время до следующего хода." id dungeon_combat_f022f939
        "Физические атаки не расходуют ману. Тёмная магия наносит урон, а исцеление восстанавливает здоровье." id dungeon_combat_64bb839c
        "Если здоровье на исходе, можно отступить с добычей. Следи за предупреждениями противника: перед тяжёлым ударом доступна «Защита»." id dungeon_combat_136a09eb
        "Нажми на бойца, чтобы увидеть его характеристики. После выбора атаки или зелья нажми на нужную цель."
        "У тебя есть основное и дополнительное действие. Навыки и предметы расходуют дополнительное. Можно закончить ход в любой момент."
        $ dungeon_combat_taught = True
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
