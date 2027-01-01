testcase academy_registration_smoke:
    run Function(academy_register_student)
    run Function(academy_register_student)
    assert eval player["academy_registered"] and player["dormitory"] == 5
    assert eval inventory_count("academy_key") == 1
    assert eval world_state["unlocked_locations"].count("dormitory_5") == 1
    assert eval not player.get("room_access")
    run Function(academy_grant_room_access)
    assert eval player["room_access"]
    run Function(training_open_practice)
    run Function(training_open_practice)
    assert eval world_state["unlocked_locations"].count("training_grounds") == 1

label day01_media_smoke_start:
    $ generated_equipment_save = True
    scene day01_bg_nyra_room_evening
    show nyra neutral at nyra_courtyard_position
    jump day_01_watch_tv

testcase day01_media_smoke:
    run Language(None)
    assert eval location_background_file("images/locations/nyra_room.webp", "evening") == "images/locations/nyra_room_evening.webp"
    assert eval location_background_file("images/locations/nyra_room.png", "night") == "images/locations/nyra_room_night.webp"
    run Start("day01_media_smoke_start")
    click pos (1280, 720) until id "story_tv_monitor" timeout 15
    assert id "story_tv_presenter"
    click pos (1280, 720) until eval renpy.get_screen_variable("channel", "story_television") == "ad" timeout 15
    click pos (1280, 720) until eval renpy.get_screen_variable("channel", "story_television") == "weather" timeout 15
    assert id "story_tv_presenter"
    click pos (1280, 720) until id "story_phone_next" timeout 15
    assert not screen "story_television"
    click id "story_phone_next"
    assert id "story_phone_reply_A"
    assert id "story_phone_reply_B"
    assert id "story_phone_reply_C"
    run Function(renpy.save, "day01-phone-smoke")
    click id "story_phone_reply_C"
    assert eval player_choice_history["day01_momo_first_message"] == "C" and player_personality["humor"] == 2
    assert eval (True, dict(day01_phone_replies)["C"]) in renpy.get_screen_variable("messages", "story_phone_chat")
    run Function(renpy.load, "day01-phone-smoke")
    pause until id "story_phone_reply_B"
    assert eval "day01_momo_first_message" not in player_choice_history
    click id "story_phone_reply_B"
    assert eval player_personality["sincerity"] == 2 and player_personality["humor"] == 0
    keysym "K_PAGEUP"
    pause until id "story_phone_reply_B"
    assert eval "day01_momo_first_message" not in player_choice_history and player_personality["sincerity"] == 0
    click id "story_phone_reply_B"
    click id "story_phone_next"
    assert "Убрать телефон"
    click id "story_phone_next"
    assert not screen "story_phone_chat"

testcase day01_story_flow_smoke:
    run Language(None)
    run Start("day_01_start")
    click pos (1280, 720) until "Большое спасибо! Ты меня очень выручила." timeout 35
    click "Большое спасибо! Ты меня очень выручила."
    click pos (1280, 720) until "Хочу путешествовать и исследовать подземелья." timeout 35
    click "Хочу путешествовать и исследовать подземелья."
    click pos (1280, 720) until "Читать книги." timeout 35
    click "Читать книги."
    click pos (1280, 720) until "Знаю несколько простых рецептов." timeout 35
    click "Знаю несколько простых рецептов."
    click pos (1280, 720) until id "story_phone_next" timeout 35
    assert eval not inventory_has("energy_drink") and momo_morning_stage is None
    assert eval quest_tracked != "momo_first_drink"
    assert eval inventory_has("academy_key") and player["room_access"] and nyra_character_has_met("momo")
    assert eval player_choice_history["day01_student_response"] == "A" and player_choice_history["day01_academy_motivation"] == "C"
    assert eval player_choice_history["day01_free_time_preference"] == "C" and player_choice_history["day01_cooking_preference"] == "B"
    click id "story_phone_next"
    click id "story_phone_reply_A"
    click id "story_phone_next"
    click id "story_phone_next"
    click pos (1280, 720) until id "room_bed" timeout 15
    click id "room_bed"
    assert not id "bed_nap"
    click id "bed_back"
    click id "room_bed"
    click id "bed_sleep"
    click pos (1280, 720) until eval day_01_completed timeout 20
