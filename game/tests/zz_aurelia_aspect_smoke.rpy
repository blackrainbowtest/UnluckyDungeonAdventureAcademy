label aurelia_aspect_smoke_start:
    $ day_01_completed = True
    $ day_02_aurelia_met = True
    $ calendar_start_day(3, 1)
    $ calendar_set_hour(17)
    $ world_state["current_location"] = "dormitory_5_lounge"
    jump academy_location

testcase aurelia_aspect_smoke:
    run Language(None)
    run Start("aurelia_aspect_smoke_start")
    click id "aurelia_visit"
    assert "Поговорить"
    assert not "Поговорить после заката"
    click "Поговорить"
    click "Почему монстры злые?"
    advance until id "aurelia_visit"
    assert eval game_calendar["hour"] == 18 and not aurelia_night_seen
    click id "aurelia_visit"
    assert eval aurelia_dark_aspect() and character_can_act("aurelia", "night_talk")
    click "Поговорить после заката"
    advance until id "shared_room_to_corridor"
    click id "shared_room_to_corridor"
    assert id "aurelia_visit"
    assert eval aurelia_night_seen and aurelia_dark_aspect()
    run Function(calendar_set_hour, 22)
    assert eval character_current_room("aurelia") == "academy_courtyard"
    run Function(calendar_start_day, 4, 1)
    run Function(calendar_set_hour, 5)
    assert eval aurelia_dark_aspect() and character_current_room("aurelia") == "academy_courtyard"
    run Function(calendar_advance_hour)
    assert eval not aurelia_dark_aspect() and character_current_room("aurelia") is None
    run Function(calendar_set_hour, 16)
    click id "corridor_dormitory_5_lounge"
    click id "aurelia_visit"
    click "Поговорить"
    advance until id "aurelia_visit"
    assert eval aurelia_day_followup_seen
    exit

label aurelia_aspect_combat_smoke_start:
    $ squad_members = ("aurelia", None, None, None)
    $ combat_passive_choices["aurelia"] = "aurelia_mend"
    $ calendar_set_hour(17)
    $ aurelia_test_fight = SquadCombat("beetle", None, 3, None, ())
    $ aurelia_test_fight.actor = "aurelia"
    $ aurelia_test_ally = aurelia_test_fight.units["aurelia"]
    $ aurelia_test_target = aurelia_test_fight.units["enemy_0"]
    $ aurelia_test_ally["hp"] = 1
    $ assert aurelia_test_fight.available("heal")
    $ aurelia_test_fight.ally_attack(aurelia_test_ally, aurelia_test_target, "spell")
    $ aurelia_test_light_damage = aurelia_test_target["max_hp"] - aurelia_test_target["hp"]
    $ aurelia_test_mp = aurelia_test_ally["mp"]
    $ calendar_set_hour(18)
    $ assert not aurelia_test_fight.ally_turn("heal", "aurelia")
    $ assert aurelia_test_ally["mp"] == aurelia_test_mp
    $ aurelia_test_target["hp"] = aurelia_test_target["max_hp"]
    $ assert aurelia_test_fight.ally_turn("spell", "enemy_0")
    $ assert aurelia_test_target["max_hp"] - aurelia_test_target["hp"] == aurelia_test_light_damage + 5
    $ assert aurelia_test_target["effects"]["slow"] == 2
    $ assert aurelia_test_fight.ally_turn("end_turn")
    $ calendar_set_hour(6)
    $ assert aurelia_test_fight.available("heal")
    jump academy_location

testcase aurelia_aspect_combat_smoke:
    run Language(None)
    run Start("aurelia_aspect_combat_smoke_start")
    assert id "hud_inventory"
    exit

label aurelia_alive_smoke_start:
    $ day_01_completed = True
    $ day_02_aurelia_met = True
    $ day01_add_momo_contact()
    $ calendar_start_day(6, 1)
    $ calendar_set_hour(18)
    $ alive_last_seen["momo_snack"] = calendar_elapsed_days()
    $ assert not alive_available_events("dormitory_5_lounge", calendar_elapsed_days(), {"momo", "aurelia"})
    $ aurelia_night_seen = True
    $ alive_base_chance = 100
    $ alive_max_chance = 100
    $ world_state["current_location"] = "dormitory_5_lounge"
    jump academy_location

testcase aurelia_alive_smoke:
    run Language(None)
    run Start("aurelia_alive_smoke_start")
    advance until screen "choice"
    click "Оставить решение Момо"
    advance until id "aurelia_visit"
    assert eval alive_event_progress["aurelia_night_game"] == "complete"
    exit
