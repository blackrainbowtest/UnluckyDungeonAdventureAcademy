label dungeon_squad_combat(monster_id, starting_hp, difficulty, route_risk, support):
    $ squad_battle = SquadCombat(monster_id, starting_hp, difficulty, route_risk, support)
    hide day01_nyra_sprite
    hide starter_cave_nyra
    hide training_slime_sprite
    hide training_beetle_sprite
    hide screen training_dungeon_map
    if not dungeon_combat_taught:
        "Бойцы ходят по очереди. Посмотри на очередь вверху и выбери действие для бойца, чей сейчас ход."
        "Нажми на бойца, чтобы увидеть его характеристики. После выбора атаки или зелья нажми на нужную цель."
        $ dungeon_combat_taught = True
    $ squad_previous_quick_menu = quick_menu
    $ quick_menu = False
    show screen squad_battle_scene(squad_battle)
    window hide None
    while not squad_battle.result():
        if squad_battle.units[squad_battle.actor]["side"] == "ally":
            call screen squad_battle_controls(squad_battle)
            $ squad_battle.target_mode = None
            $ squad_battle.menu_group = None
            $ squad_battle.ally_turn(*_return)
        else:
            call screen squad_battle_delay(0.30)
            $ squad_battle.enemy_turn()
        if not squad_battle.retreat:
            call screen squad_battle_delay(0.36)
        $ squad_battle.update_actor()
    $ squad_outcome = squad_battle.result()
    $ squad_defeated_support = squad_battle.finish(squad_outcome)
    $ squad_battle_rewards = squad_defeated_support if squad_outcome == "victory" else ()
    hide screen squad_battle_scene
    $ quick_menu = squad_previous_quick_menu
    $ squad_battle = None
    window auto
    if squad_outcome == "defeated" and dungeon_try_emergency_dash():
        "[dungeon_dash_message!t]"
        return "retreat"
    return squad_outcome
