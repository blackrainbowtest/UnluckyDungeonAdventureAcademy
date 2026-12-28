label ironclad_character_smoke_start:
    $ day_01_completed = True
    $ player_contacts["ironclad"] = {"friendship": 40}
    $ player["stats"]["atk"] = 13
    $ calendar_start_day(4, 1)
    $ alive_base_chance = 100
    $ alive_max_chance = 100
    $ inventory_add("gear_iron_sword")
    $ equipment_set("main_hand", equipment_serial)
    $ gear_instances[equipment_serial]["durability_current"] = 4
    $ inventory_add("vegetable_soup")
    $ world_state["current_location"] = "academy_forge"
    jump academy_location

testcase ironclad_character_smoke:
    run Language(None)
    run Start("ironclad_character_smoke_start")
    advance until screen "choice"
    click "Доверить оружие Айронклад"
    advance until id "ironclad_visit"
    assert eval gear_instances[equipment_serial]["durability_current"] == 10 and inventory["gold"] == 0
    assert eval alive_event_progress["ironclad_quick_repair"] == "complete"
    click id "ironclad_visit"
    click "Вызвать Айронклад на армрестлинг"
    advance until screen "choice"
    click "Попробовать взять силой"
    advance until screen "choice"
    assert eval character_friendship("ironclad") == 45 and game_calendar["hour"] == 7
    assert not "Вызвать Айронклад на армрестлинг"
    click "Поговорить"
    advance until screen "choice"
    assert eval ironclad_respect_seen
    click "О персонаже"
    click id "character_profile_gift"
    click id "character_food_vegetable_soup"
    click id "character_food_confirm"
    advance until screen "choice"
    assert eval character_friendship("ironclad") == 54 and not inventory_has("vegetable_soup")
    assert not "Подарить материал"

label ironclad_forgebreaker_smoke_start:
    $ squad_members = ("ironclad", None, None, None)
    $ squad_battle = SquadCombat("beetle", None, 3, None, ("beetle", "beetle"))
    $ squad_battle.actor = "ironclad"
    $ ironclad_test_actor = squad_battle.units["ironclad"]
    $ ironclad_test_actor["stats"]["atk"] = 10
    $ ironclad_test_main = squad_battle.units["enemy_0"]
    $ ironclad_test_side = squad_battle.units["enemy_1"]
    $ ironclad_test_diagonal = squad_battle.units["enemy_2"]
    python:
        for unit in squad_battle.living("enemy"):
            unit.update(hp=100, max_hp=100)
            unit["stats"].update({"def": 10, "vit": 0, "eva": 0})
    $ ironclad_test_main.update(cell=(1, 1), cells=((1, 1),))
    $ ironclad_test_side.update(cell=(0, 1), cells=((0, 1),))
    $ ironclad_test_diagonal.update(cell=(0, 0), cells=((0, 0),))
    show screen squad_battle_scene(squad_battle)
    call screen squad_battle_controls(squad_battle)
    $ assert squad_battle.ally_turn(*_return)
    $ squad_battle.target_mode = None
    $ squad_battle.menu_group = None
    call screen squad_battle_controls(squad_battle)
    return

testcase ironclad_forgebreaker_smoke:
    run Language(None)
    run Start("ironclad_forgebreaker_smoke_start")
    click id "squad_menu_magic"
    click id "squad_action_forgebreaker"
    click id "squad_unit_enemy_0"
    assert eval squad_battle_forecast(squad_battle, "forgebreaker", ironclad_test_main) == (21, 100, 0)
    assert eval ironclad_test_main["hp"] == 100 and ironclad_test_side["hp"] == 100
    click id "squad_confirm"
    pause until id "squad_menu_attack"
    assert eval ironclad_test_main["hp"] == 79 and ironclad_test_side["hp"] == 94 and ironclad_test_diagonal["hp"] == 100
    assert eval squad_battle.stat(ironclad_test_side, "def") == 8 and ironclad_test_side["effects"]["armor_break"] == 3
    assert eval squad_battle_forecast(squad_battle, "normal", ironclad_test_side)[0] > squad_battle_forecast(squad_battle, "normal", ironclad_test_diagonal)[0]
    assert eval not ironclad_test_diagonal["effects"] and not squad_battle.available("forgebreaker")
    run SetVariable("ironclad_crushing_chance", 100)
    run Function(squad_battle.ally_turn, "quick", "enemy_2")
    assert eval ironclad_test_diagonal["effects"]["armor_break"] == 3
    run Function(squad_battle.advance, ironclad_test_diagonal, None)
    run Function(squad_battle.advance, ironclad_test_diagonal, None)
    assert eval squad_battle.stat(ironclad_test_diagonal, "def") == 8
    run Function(squad_battle.advance, ironclad_test_diagonal, None)
    assert eval squad_battle.stat(ironclad_test_diagonal, "def") == 10
