label room_desktop_smoke_start:
    $ day_01_completed = True
    $ player["room_access"] = True
    $ world_state["current_location"] = "dormitory_5"
    jump academy_location

label momo_food_discovery_smoke_start:
    $ generated_equipment_save = True
    $ add_momo_contact()
    $ inventory_add("baked_apple", 2)
    call character_offer_food("momo") from momo_after_discovery_test_gift
    call screen character_food_picker("momo")
    return

label momo_question_smoke_start:
    call momo_talk(momo_conversations["dormitory_5_lounge"]) from momo_after_question_test
    return

testcase momo_question_smoke:
    run Language(None)
    run Start("momo_question_smoke_start")
    advance until screen "choice"
    assert eval "печенье" in renpy.get_widget("choice", "what").text[0]
    click id "choice_option_0"
    assert screen "say"

testcase room_desktop_smoke:
    run Language(None)
    run Start("room_desktop_smoke_start")
    click id "room_computer"
    assert screen "nyra_computer_desktop"
    assert not screen "monster_encyclopedia"
    click id "computer_game"
    assert id "computer_game_notice"
    click id "computer_back"
    click id "computer_encyclopedia"
    assert screen "monster_encyclopedia"
    keysym "K_ESCAPE"
    assert screen "nyra_computer_desktop"

testcase momo_food_discovery_smoke:
    run Language(None)
    run Start("momo_food_discovery_smoke_start")
    click id "character_food_baked_apple"
    assert eval character_known_food_affinity("momo", "baked_apple") is None
    click id "character_food_confirm"
    pause until screen "say"
    assert eval character_known_food_affinity("momo", "baked_apple") == "liked" and inventory_count("baked_apple") == 1
    assert eval character_reply_queues[("momo", "new_food_replies", "liked")][0] == gift_line
    run Function(renpy.save, "momo-food-discovery")
    run SetVariable("character_reply_queues", {})
    run SetDict(character_tasted_food, "momo", {})
    run Function(renpy.load, "momo-food-discovery")
    pause until screen "say"
    assert eval character_known_food_affinity("momo", "baked_apple") == "liked" and inventory_count("baked_apple") == 1
    assert eval character_reply_queues[("momo", "new_food_replies", "liked")][0] == gift_line
    advance until id "character_food_baked_apple"
    click id "character_food_baked_apple"
    assert eval "+6" in str(renpy.get_widget("character_food_picker", "character_food_preview").text)

testcase momo_repeated_visit_smoke:
    run Language(None)
    run Start("dormitory_guests_smoke_start")
    click id "corridor_dormitory_5_lounge"
    advance until id "momo_visit"
    click id "momo_visit"
    click "О персонаже"
    click id "player_panel_close"
    click "О персонаже"
    click id "player_panel_close"
    click "О персонаже"
    click id "player_panel_close"
    assert eval character_visit_count("momo", "profile") == 3
    assert screen "say"
    advance until screen "choice"
    click "Попрощаться"
    advance until id "momo_visit"
    click id "momo_visit"
    click "Попрощаться"
    advance until id "momo_visit"
    click id "momo_visit"
    assert screen "say"
    assert eval character_visit_is_busy("momo")
