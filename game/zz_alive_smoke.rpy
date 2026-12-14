label alive_snack_smoke_start:
    $ day_01_completed = True
    $ day01_add_momo_contact()
    $ calendar_start_day(4, 1)
    $ calendar_set_hour(12)
    $ alive_base_chance = 0
    $ assert alive_pick_event("dormitory_5_corridor") is None
    $ alive_base_chance = 100
    $ alive_max_chance = 100
    $ assert alive_pick_event("dormitory_5_corridor") is None
    $ world_state["current_location"] = "dormitory_5_lounge"
    jump academy_location

testcase alive_snack_smoke:
    run Language(None)
    run Start("alive_snack_smoke_start")
    advance until screen "choice"
    click "Взять хлеб с вареньем"
    advance until id "momo_visit"
    assert eval inventory_count("bread_with_jam") == 1 and game_calendar["hour"] == 12
    click id "shared_room_to_corridor"
    click id "corridor_dormitory_5_kitchen"
    assert eval alive_event_day == calendar_elapsed_days() and inventory_count("bread_with_jam") == 1
    assert eval not alive_available_events("dormitory_5_lounge", calendar_elapsed_days() + 1, {"momo"})
    exit

label alive_dispute_smoke_start:
    $ day_01_completed = True
    $ day_02_aurelia_met = True
    $ day01_add_momo_contact()
    $ calendar_start_day(6, 1)
    $ calendar_set_hour(17)
    $ alive_base_chance = 100
    $ alive_max_chance = 100
    $ alive_last_seen["momo_snack"] = calendar_elapsed_days()
    $ assert not alive_available_events("dormitory_5_lounge", calendar_elapsed_days(), {"momo"})
    $ world_state["current_location"] = "dormitory_5_lounge"
    jump academy_location

testcase alive_dispute_smoke:
    run Language(None)
    run Start("alive_dispute_smoke_start")
    advance until screen "choice"
    click "Начать игру у дивана, пока Аурелия дописывает"
    advance until id "momo_visit"
    assert eval alive_event_progress["lounge_dispute"] == "sofa"
    click id "momo_visit"
    click "Поговорить"
    advance until screen "choice"
    assert eval momo_lounge_followup_seen
    exit

label alive_ore_smoke_start:
    $ day_01_completed = True
    $ training_permit = True
    $ player_contacts["ironclad"] = {"friendship": 0}
    $ calendar_start_day(3, 1)
    $ alive_base_chance = 100
    $ alive_max_chance = 100
    $ world_state["current_location"] = "academy_forge"
    jump academy_location

testcase alive_ore_smoke:
    run Language(None)
    run Start("alive_ore_smoke_start")
    advance until screen "choice"
    click "Пообещать принести медную руду"
    advance until id "ironclad_visit"
    click id "ironclad_visit"
    click "Медная руда для урока"
    advance until screen "choice"
    assert eval alive_event_progress["ironclad_ore"] == "active"
    run Function(inventory_add, "copper_ore")
    run SetDict(inventory, "gold", 0)
    click "Медная руда для урока"
    advance until screen "choice"
    assert eval alive_event_progress["ironclad_ore"] == "complete"
    assert eval not inventory_has("copper_ore") and inventory["gold"] == 8
    assert not "Медная руда для урока"
    exit
