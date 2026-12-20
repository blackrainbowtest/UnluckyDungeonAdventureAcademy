label momo_morning_smoke_start:
    $ day_01_completed = True
    $ player["room_access"] = True
    $ calendar_sleep_until(2, 1)
    jump day_02_morning

testcase momo_morning_guide_smoke:
    run Language(None)
    run Start("momo_morning_smoke_start")
    advance until id "room_door"
    assert eval quest_tracked == "momo_morning_wash" and nyra_energy["regular"] == energy_capacity - 3
    assert id "quest_tracker_goal_0"
    assert eval all(any(option[2] == "dormitory_5_corridor" and option[3] for option in academy_travel_options(room)) for room in ("dormitory_5", *dormitory_5_shared_rooms))
    assert eval all(any(option[2] == room and option[3] for option in academy_travel_options("dormitory_5_corridor")) for room in ("dormitory_5", *dormitory_5_shared_rooms))
    click id "room_to_class"
    click pos (1250, 385)
    assert id "tutorial_spotlight_message"
    assert eval world_state["current_location"] == "dormitory_5"

    click id "room_door"
    click id "corridor_dormitory_5_laundry"
    click id "corridor_dormitory_5_laundry"
    assert id "tutorial_spotlight_message"
    assert eval world_state["current_location"] == "dormitory_5_corridor"
    click id "corridor_dormitory_5_bathroom"
    advance until eval momo_morning_stage == "drink"
    advance until id "hud_inventory"
    assert eval world_state["current_location"] == "dormitory_5_bathroom"
    assert eval quest_progress("momo_morning_wash", 0) == 1
    assert id "shared_room_to_corridor"
    click id "shared_room_to_corridor"
    advance until id "hud_inventory"
    assert eval world_state["current_location"] == "dormitory_5_bathroom" and momo_morning_mistakes == 0
    click id "hud_inventory"
    click id "inventory_select_tutorial"
    click id "inventory_consume"
    advance until id "shared_room_to_corridor"
    assert eval quest_completed("momo_morning_wash") and nyra_energy["bonus"] == 1
    click id "shared_room_to_corridor"
    click id "corridor_dormitory_5_kitchen"
    advance until id "kitchen_counter"
    assert id "shared_room_to_corridor"
    click id "shared_room_to_corridor"
    advance until id "kitchen_counter"
    assert eval world_state["current_location"] == "dormitory_5_kitchen" and momo_morning_mistakes == 0
    click id "kitchen_counter"
    click id "breakfast_slot_0"
    click id "breakfast_ingredient_bread"
    click id "breakfast_slot_1"
    click id "breakfast_ingredient_jam"
    click id "breakfast_cook"
    run Function(food_smoke_center_marker, kitchen_timing_session)
    click id "kitchen_timing_hit"
    advance until id "hud_inventory"
    assert eval momo_morning_stage == "eat" and quest_progress("momo_morning_breakfast", 1) == 1
    assert id "shared_room_to_corridor"
    click id "hud_inventory"
    click id "inventory_select_tutorial"
    click id "inventory_consume"
    advance until id "shared_room_to_corridor"
    assert eval quest_completed("momo_morning_breakfast") and quest_tracked == "momo_morning_class"
    click id "shared_room_to_corridor"
    click id "corridor_courtyard"
    click id "academy_to_academy_hall"
    click id "academy_to_academy_left_wing"
    click id "academy_to_academy_classroom"
    advance until id "academy_visit_lesson"
    assert eval quest_completed("momo_morning_class") and momo_morning_stage == "first_lesson" and quest_tracked == "academy_story_orientation"
    assert not id "academy_timetable"
    click id "academy_visit_lesson"
    assert not id "academy_timetable"
    assert not id "quest_tracker"
    assert eval game_calendar["hour"] == 9
    exit
