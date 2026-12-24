label school_long_dialogue_test:
    $ long_line = "Найра записала номер метки и все повороты до библиотеки. " * 40
    momo "[long_line]"
    $ school_long_line_done = True
    "Следующая реплика."
    return

label school_cafeteria_test:
    $ day_01_completed = True
    $ calendar_start_day(2, 1)
    $ calendar_set_hour(10)
    $ world_state["current_location"] = "dining_hall"
    jump academy_location

label school_card_test:
    $ generated_equipment_save = True
    $ day_01_completed = True
    $ guild_registered = True
    $ inventory_gain_gold(30)
    $ quest_runs[guild_herb_order] = [{"state": "claimed", "period": 0, "progress": {0: 3}, "deadline": None}]
    $ quest_runs["guild_forest_patrol"] = [{"state": "claimed", "period": date, "progress": {0: 1}, "deadline": None} for date in (3, 4, 5)]
    $ world_state["current_location"] = "academy_guild"
    jump academy_location

label school_gather_test:
    $ generated_equipment_save = True
    call forest_gathering_run from school_after_gather_test
    $ school_gather_result = _return
    "Проверка результата."
    return

label school_guild_morning_test:
    $ day_01_completed = True
    $ training_open_practice()
    $ player["room_access"] = True
    $ guild_registered = True
    $ calendar_start_day(2, 1)
    $ calendar_set_hour(18)
    $ energy_spend(2)
    $ energy_add_bonus()
    $ inventory_add("bread_with_jam")
    $ quest_begin_story(guild_herb_order)
    $ calendar_sleep_next_day()
    $ world_state["current_location"] = "dormitory_5"
    jump academy_location

label school_first_cafeteria_test:
    $ generated_equipment_save = True
    $ day_01_completed = True
    $ calendar_start_day(2, 1)
    $ calendar_set_hour(11)
    $ academy_completed_subjects = ("orientation",)
    $ world_state["current_location"] = "academy_classroom"
    $ momo_morning_stage = "magic_lesson"
    $ quest_begin_story("academy_story_magic")
    jump academy_location

label school_gate_focus_test:
    $ day_01_completed = True
    $ guild_registered = True
    $ guild_gate_tutorial = True
    $ world_state["current_location"] = "academy_classroom"
    jump academy_location

testsuite school_followthrough:
    testcase gate_focus:
        run Language(None)
        run Start("school_gate_focus_test")
        click pos (1500, 300)
        click pos (1500, 300)
        assert id "tutorial_spotlight_message"
        click id "hud_map"
        click pos (200, 775)
        click pos (200, 775)
        assert id "tutorial_spotlight_message"
        assert eval world_state["current_location"] == "academy_classroom"
        click id "map_main_gate"
        assert eval world_state["current_location"] == "main_gate" and not guild_gate_tutorial

    testcase first_cafeteria:
        run Language(None)
        run Start("school_first_cafeteria_test")
        click id "academy_visit_lesson"
        click pos (1260, 645) until "Вернуть внимание к выбранной точке и дышать ровно." timeout 15
        click "Вернуть внимание к выбранной точке и дышать ровно."
        advance until id "academy_to_academy_left_wing"
        assert eval quest_tracked == "momo_first_cafeteria" and game_calendar["hour"] == 12
        click id "academy_to_academy_left_wing"
        click id "academy_to_dining_hall"
        advance until id "academy_lunch_buy"
        assert eval quest_progress("momo_first_cafeteria", 0) == 1
        run Function(renpy.save, "first-cafeteria-guidance")
        click id "academy_lunch_buy"
        click id "academy_shop_close"
        click pos (1250, 380)
        assert id "tutorial_spotlight_message"
        click id "academy_buy_student_lunch"
        advance until id "academy_to_academy_left_wing"
        assert eval quest_completed("momo_first_cafeteria") and inventory_has("student_lunch")
        assert eval quest_tracked == "academy_story_monsters" and not academy_can_take_free_lunch()
        run Function(renpy.load, "first-cafeteria-guidance")
        pause until id "academy_lunch_buy"
        assert eval quest_tracked == "momo_first_cafeteria" and not inventory_has("student_lunch")

    testcase breakfast_and_tracking:
        run Language(None)
        run Start("school_guild_morning_test")
        advance until id "quest_board_close" timeout 12
        assert eval nyra_energy["bonus"] == 0 and quest_tracked == "momo_guild_breakfast"
        click id "quest_board_close"
        advance until id "inventory_select_tutorial"
        assert eval inventory_has("student_lunch") and world_state["current_location"]=="dormitory_5_kitchen"
        click id "inventory_select_tutorial"
        click id "inventory_consume"
        advance until id "hud_quests"
        assert eval not inventory_has("student_lunch") and world_state["current_location"]=="academy_courtyard"
        click id "hud_quests"
        assert screen "nyra_character_sheet"
        assert eval quest_completed("momo_guild_breakfast") and quest_tracked == "academy_story_alchemy"
        assert eval quest_waypoint() == "academy_classroom" and quest_next_step("dormitory_5") == "dormitory_5_corridor"
        click id "quest_track"
        assert eval quest_tracked is None and quest_waypoint() is None

    testcase long_dialogue:
        run Language(None)
        run Start("school_long_dialogue_test")
        pause until id "dialogue_scroll"
        drag pos (810, 1230) to pos (810, 1120)
        assert screen "say"
        assert eval renpy.get_widget("say", "dialogue_scroll").yadjustment.value > 0
        assert not eval getattr(renpy.store, "school_long_line_done", False)
        click pos (1280, 650) until eval getattr(renpy.store, "school_long_line_done", False) timeout 10

    testcase cafeteria:
        run Language(None)
        run Start("school_cafeteria_test")
        assert eval academy_aurelia_at_table()
        click id "academy_lunch_buy"
        assert id "academy_buy_student_lunch"
        assert eval not academy_can_take_free_lunch()
        run Function(calendar_set_hour, 12)
        click id "academy_buy_student_lunch"
        assert eval inventory_count("student_lunch") == 1 and inventory["gold"] == 0
        assert eval not academy_can_take_free_lunch()
        assert id "academy_shop_feedback"
        click id "academy_shop_close"
        assert id "academy_lunch_sit"

    testcase guild_card:
        run Language(None)
        run Start("school_card_test")
        click id "guild_card"
        assert eval guild_rank() == "F" and guild_promotion_ready()
        run Function(renpy.save, "school-guild-card")
        click id "guild_promote"
        assert eval guild_rank() == "E" and inventory["gold"] == 10
        run Function(renpy.load, "school-guild-card")
        pause until id "guild_card"
        click id "guild_card"
        assert eval guild_rank() == "F" and inventory["gold"] == 30
        click id "guild_promote"
        assert eval guild_rank() == "E"

    testcase basket:
        run Language(None)
        run Start("school_gather_test")
        pause until screen "forest_gathering"
        assert id "forest_gather_basket"
        run Function(forest_gathering_session.move, 632.5)
        assert eval renpy.get_widget("forest_gathering", "forest_gather_basket").get_placement()[0] == 632
        drag pos (720, 704) to pos (960, 704)
        assert eval renpy.get_screen_variable("session", "forest_gathering").basket < 730
        keysym "K_RIGHT"
        run Function(renpy.get_screen_variable("session", "forest_gathering").catch, "forest_twig")
        run Function(renpy.save, "school-gather")
        run Function(renpy.get_screen_variable("session", "forest_gathering").catch, "forest_twig")
        run Function(renpy.load, "school-gather")
        pause until id "forest_gather_finish"
        assert eval forest_gathering_session.count("forest_twig") == 1
        click id "forest_gather_finish"
        assert eval dict(school_gather_result)["forest_twig"] == 1
