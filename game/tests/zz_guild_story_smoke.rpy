init python:
    def guild_test_gather(session):
        for _ in range(session.target):
            session.falling = (("silverleaf", session.basket, forest_gathering_basket_y - 1),)
            session.step()

    def guild_test_unlock(rank):
        global guild_registered, nyra_guild_rank
        guild_registered = True
        nyra_guild_rank = rank
        quest_runs[guild_herb_order] = [{"state": "claimed", "period": 0, "progress": {0: 3}, "deadline": None}]

label guild_registration_smoke_start:
    $ day_01_completed = True
    $ player["room_access"] = True
    $ calendar_start_day(2, 1)
    $ calendar_set_hour(14)
    $ day_02_lunch_bell_heard = True
    $ world_state["current_location"] = "academy_classroom"
    jump academy_location

testcase guild_registration_smoke:
    run Language(None)
    run Start("guild_registration_smoke_start")
    click id "academy_visit_lesson"
    click pos (1280, 650) until "Непрерывную блестящую полосу." timeout 15
    click "Непрерывную блестящую полосу."
    click pos (1280, 650) until id "room_bed" timeout 30
    assert eval guild_rank() == "F" and game_calendar["hour"] == 18
    assert eval inventory_has("guild_exit_permit")
    assert eval quest_waiting_for_departure(guild_herb_order) and quest_waypoint() is None
    assert eval quest_status(guild_herb_order) == "accepted" and world_state["current_location"] == "dormitory_5"

label guild_hall_smoke_start:
    $ day_01_completed = True
    $ guild_registered = True
    $ world_state["current_location"] = "academy_hall"
    jump academy_location

testcase guild_hall_smoke:
    run Language(None)
    run Start("guild_hall_smoke_start")
    click id "academy_to_academy_guild"
    assert eval world_state["current_location"] == "academy_guild"
    assert id "guild_liriel"
    click id "expedition_trade"
    assert screen "academy_shop"
    click id "academy_shop_close"
    click id "guild_board"
    assert screen "academy_quests"


label guild_forest_smoke_start:
    $ generated_equipment_save = True
    $ day_01_completed = True
    $ day_02_aurelia_met = True
    $ guild_registered = True
    $ dungeon_combat_taught = True
    $ squad_members = ("momo", None, None, None)
    $ player["stats"].update(atk=90, spd=100)
    $ calendar_start_day(3, 1)
    $ calendar_set_hour(15)
    $ world_state["current_location"] = "main_gate"
    $ quest_begin_story(guild_herb_order)
    jump academy_location

testcase guild_forest_smoke:
    run Language(None)
    run Start("guild_forest_smoke_start")
    click id "guild_forest_entry"
    click pos (1280, 650) until id "guild_stop_forest" timeout 15
    assert eval world_state["current_location"] == "bus_stop" and inventory_has("guild_exit_permit")
    click id "guild_stop_forest"
    click "Купить билет в Лес новичков за 20 золота"
    click pos (1280, 650) until id "guild_forest_trail" timeout 15
    assert eval aurelia_forest_fare_given and inventory["gold"] == 0 and nyra_adventure_stats["gold_spent"] == 20
    assert eval momo_forest_compass_seen and inventory_has("momo_magic_compass")
    assert eval world_state["current_location"] == "beginner_forest" and quest_waypoint() == "beginner_forest"
    click id "guild_forest_trail"
    click pos (1280, 650) until "Перевернуть парные листья" timeout 15
    click "Перевернуть парные листья"
    click pos (1280, 650) until "Сразиться со слизнем вместе с Аурелией" timeout 15
    assert eval not inventory_has("silverleaf")
    run Function(renpy.save, "guild-stream-smoke")
    click "Сразиться со слизнем вместе с Аурелией"
    advance until id "squad_menu_attack" timeout 15
    assert eval set(squad_battle.units) == {"nyra", "momo", "aurelia", "enemy_0"}
    assert eval squad_members == ("momo", None, None, None)
    run Function(renpy.load, "guild-stream-smoke")
    pause until "Обойти слизня по сухому берегу"
    assert eval squad_battle is None and not inventory_has("silverleaf")
    click "Обойти слизня по сухому берегу"
    click pos (1280, 650) until screen "forest_gathering" timeout 15
    run Function(guild_test_gather, renpy.get_screen_variable("session", "forest_gathering"))
    advance until id "hud_inventory" timeout 15
    assert eval quest_status(guild_herb_order) == "ready" and squad_members == ("momo", None, None, None)
    assert eval world_state["current_location"] == "beginner_forest" and quest_waypoint() == "academy_guild"
    click id "academy_to_bus_stop"
    assert eval world_state["current_location"] == "bus_stop" and nyra_adventure_stats["gold_spent"] == 20
    run SetDict(world_state, "current_location", "academy_guild")
    run Jump("academy_location")
    click id "guild_liriel"
    click pos (1280, 650) until "Разошлись по взаимному согласию." timeout 15
    click "Разошлись по взаимному согласию."
    click pos (1280, 650) until id "guild_board" timeout 15
    assert eval guild_rank() == "F" and inventory_count("silverleaf") == 0
    assert eval guild_herb_report == "bypass_joke"
    click id "guild_herb_report"
    click pos (1280, 650) until eval renpy.get_screen("say") and "Разошлись по взаимному согласию." in renpy.get_screen_variable("what", "say") timeout 15

label guild_rank_smoke_start:
    $ guild_registered = True
    $ training_permit = True
    $ calendar_start_day(3, 1)
    $ calendar_set_hour(12)
    $ assert guild_rank() == "F" and not starter_cave_enter(2) and not starter_cave_enter(3)
    $ guild_test_unlock("D")
    $ assert guild_rank() == "D" and not starter_cave_enter(3)
    $ assert starter_cave_enter(2)
    $ starter_cave_state["rooms"] = {"guardian_hall": starter_cave_current_rooms()["guardian_hall"]}
    $ starter_cave_win("guardian_hall")
    $ assert starter_cave_medium_cleared and guild_rank() == "D"
    $ nyra_guild_rank = "C"
    "Проверка рангов гильдии."
    return

testcase guild_rank_smoke:
    run Start("guild_rank_smoke_start")
    assert eval guild_cave_difficulty_allowed(3)

label guild_lessons_smoke_start:
    $ day_01_completed = True
    $ guild_registered = True
    $ calendar_start_day(3, 1)
    $ calendar_set_hour(6)
    $ world_state["current_location"] = "academy_classroom"
    $ quest_begin_story("academy_story_alchemy")
    jump academy_location

testcase guild_lessons_smoke:
    run Language(None)
    run Start("guild_lessons_smoke_start")
    click id "academy_visit_lesson"
    click pos (1280, 650) until "Парные листья с серебристой нижней стороной" timeout 15
    click "Парные листья с серебристой нижней стороной"
    advance until id "academy_timetable_open" timeout 15
    assert eval "alchemy" in academy_completed_subjects and game_calendar["hour"] == 10
    assert eval quest_completed("academy_story_alchemy") and quest_tracked == "academy_story_combat"
    click id "academy_visit_lesson"
    pause until screen "say"
    click pos (1280, 650) until "На сухом берегу, сбоку от пути отхода" timeout 15
    click "На сухом берегу, сбоку от пути отхода"
    advance until id "academy_timetable_open" timeout 15
    assert eval "combat" in academy_completed_subjects and game_calendar["hour"] == 12
    assert eval quest_completed("academy_story_combat") and quest_tracked == "academy_story_history"
    click id "academy_visit_lesson"
    pause until screen "say"
    click pos (1280, 650) until id "academy_timetable_open" timeout 15
    assert eval "history" in academy_completed_subjects and game_calendar["hour"] == 15
    assert eval player["exp"] == 60 and quest_completed("academy_story_history")

testcase guild_forest_combat_smoke:
    run Language(None)
    run Start("guild_forest_smoke_start")
    click id "guild_forest_entry"
    click pos (1280, 650) until id "guild_stop_forest" timeout 15
    click id "guild_stop_forest"
    click "Купить билет в Лес новичков за 20 золота"
    click pos (1280, 650) until id "guild_forest_trail" timeout 15
    click id "guild_forest_trail"
    click pos (1280, 650) until "Перевернуть парные листья" timeout 15
    click "Перевернуть парные листья"
    click pos (1280, 650) until "Сразиться со слизнем вместе с Аурелией" timeout 15
    click "Сразиться со слизнем вместе с Аурелией"
    advance until id "squad_menu_attack" timeout 15
    assert eval squad_battle.units["aurelia"]["side"] == "ally"
    assert eval squad_battle.actor == "nyra"
    click id "squad_menu_attack"
    click id "squad_action_normal"
    click id "squad_confirm"
    click pos (1280, 650) until screen "forest_gathering" timeout 15
    click id "forest_gather_finish"
    advance until id "guild_forest_clearing"
    assert eval beginner_forest_stream_fought and monster_victories("slime") == 1
    assert eval squad_members == ("momo", None, None, None) and "aurelia" not in squad_expedition_vitals
    click id "guild_forest_clearing"
    click pos (1280, 650) until screen "forest_gathering" timeout 15
    assert eval world_state["current_location"] == "beginner_forest" and squad_battle is None
    assert eval nyra_adventure_stats["gold_spent"] == 20

label guild_farewell_start:
    $ day_01_completed = True
    $ guild_registered = True
    $ world_state["current_location"] = "academy_guild"
    $ quest_begin_story(guild_herb_order)
    $ inventory_add("silverleaf",3)
    $ quest_claim(guild_herb_order)
    jump academy_location

testcase guild_farewell:
    run Start("guild_farewell_start")
    assert eval liriel_farewell_pending
    click id "academy_to_academy_hall"
    pause until screen "say"
    assert eval renpy.showing("liriel") and not liriel_farewell_pending
    advance until id "hud_inventory"
    assert eval world_state["current_location"]=="academy_hall"
