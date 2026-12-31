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
    advance until id "guild_forest_trail" timeout 45
    assert eval aurelia_forest_fare_given and inventory["gold"] == 0 and nyra_adventure_stats["gold_spent"] == 20
    assert eval momo_forest_compass_seen and inventory_has("momo_magic_compass")
    assert eval world_state["current_location"] == "beginner_forest" and quest_waypoint() == "beginner_forest"
    click id "guild_forest_trail"
    click pos (1280, 650) until "Перевернуть парные листья" timeout 15
    click "Перевернуть парные листья"
    advance until "Сразиться со слизнем вместе с Аурелией" timeout 35
    assert eval not inventory_has("silverleaf")
    run Function(renpy.save, "guild-stream-smoke")
    click "Сразиться со слизнем вместе с Аурелией"
    advance until screen "stream_training" timeout 15
    click "Дальше"
    click "Пропустить"
    advance until id "squad_menu_physical" timeout 15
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
    $ test_room_boss("guardian_hall")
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
    advance until id "guild_forest_trail" timeout 45
    click id "guild_forest_trail"
    click pos (1280, 650) until "Перевернуть парные листья" timeout 15
    click "Перевернуть парные листья"
    advance until "Сразиться со слизнем вместе с Аурелией" timeout 35
    click "Сразиться со слизнем вместе с Аурелией"
    advance until screen "stream_training" timeout 15
    click "Дальше" repeat 12 timeout 40
    click "В бой"
    assert eval stream_briefed and dungeon_combat_taught
    advance until id "squad_menu_physical" timeout 15
    assert eval squad_battle.units["aurelia"]["side"] == "ally"
    assert eval squad_battle.actor == "nyra"
    click id "squad_menu_physical"
    pause .4
    click id "squad_sector_attack"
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
    advance until id "quest_row_guild_web_nest"
    assert eval web_stage=="board"
    click id "quest_row_guild_web_nest"
    click id "quest_accept"
    advance until id "equipment_apply"
    click id "equipment_apply"
    assert eval equipment_loadout()["main_hand"]==web_equipment["gear_guild_torch"]
    click id "player_panel_close"
    advance until id "hud_inventory"
    assert eval web_stage=="evening"

label web_checks_start:
    $ world_state["current_location"] = "dormitory_5"
    $ day_01_completed = True
    $ guild_registered = True
    $ calendar_start_day(4,1)
    $ quest_runs[guild_herb_order] = [{"state":"claimed","period":0,"progress":{0:3},"deadline":None}]
    $ web_stage = "board"
    $ quest_accept("guild_web_nest")
    $ web_stage = "hunt"
    $ web_book_received = True
    python:
        web_invite()
        assert "momo" in squad_members and "aurelia" in squad_members
        assert web_issue("gear_guild_torch")
        assert gear_instances[equipment_serial]["effects"][0]["effect_id"]=="burn"
        assert web_issue("gear_guild_guard") and web_issue("gear_guild_fists")
        t = GuildBreakfastTiming()
        for radius in (14,12,10,8,6):
            assert t.radius==radius
            t.complete_toss(90)
            result = t.complete_toss(100)
        assert result==100
        for pack in web_waves:
            b = SquadCombat(pack[0],None,1,None,pack[1:])
            assert len(b.living("enemy"))==len(pack)
            test_room_clear("web",pack)
        assert inventory_has(web_set[0]) and inventory_has("queen_eye")
        assert quest_status("guild_web_nest")=="ready" and web_stage=="report"
        for k in web_set:
            if not inventory_has(k):
                assert web_pack(k)
            stack = next(s for s in inventory["slots"]["equipment"] if s and s[0]==k)
            equipment_set(item_database[k]["slot"],stack[2])
        # Random compensating penalties may reduce total speed below the set bonus.
        equipped = equipment_loadout()
        raw_speed = sum(equipment_modifiers(equipment_stack(serial)).get("spd",0) for serial in set(equipped.values()))
        assert gear_totals(equipped)["spd"] == min(power_keys["spd"][3],raw_speed+3)
    jump room_books

testcase web_contract_rewards:
    run Language(None)
    run Start("web_checks_start")
    advance until id "shelf_read_stance"
    run SetVariable("web_previous_points",character_skill_points["nyra"])
    click id "shelf_place_stance_1"
    assert eval shelf_row("stance")==1
    click id "shelf_read_stance"
    assert eval "stance" in shelf_read and character_skill_points["nyra"]==web_previous_points+1
    click id "player_panel_close"
    advance until id "hud_inventory"
    run SetDict(world_state,"current_location","academy_guild")
    run SetVariable("web_before_liriel",character_friendship("liriel"))
    run Jump("guild_liriel_visit")
    advance until id "guild_liriel"
    assert eval web_stage=="done" and quest_completed("guild_web_nest") and not inventory_has("queen_eye")
    assert eval character_friendship("liriel")==min(100,web_before_liriel+5) and inventory_has("mana_potion",2) and inventory_has("health_potion",3)

label web_school_start:
    $ calendar_start_day(4,1)
    $ day_01_completed = guild_registered = True
    $ web_stage = "books"
    $ web_day = 2
    $ world_state["current_location"] = "dormitory_5"
    jump academy_location

testcase web_school_trip:
    run Language(None)
    run Start("web_school_start")
    advance until screen "choice"
    click "Принять душ вместе с Момо"
    advance until screen "kitchen_timing"
    run SetField(web_timing,"step_size",0)
    run SetField(web_timing,"step",web_timing.center)
    click id "kitchen_timing_hit"
    pause 0.45
    run SetField(web_timing,"step",web_timing.center)
    click id "kitchen_timing_hit"
    pause 0.45
    run SetField(web_timing,"step",web_timing.center)
    click id "kitchen_timing_hit"
    pause 0.45
    run SetField(web_timing,"step",web_timing.center)
    click id "kitchen_timing_hit"
    pause 0.45
    run SetField(web_timing,"step",web_timing.center)
    click id "kitchen_timing_hit"
    pause 0.45
    advance until id "inventory_select_tutorial"
    click id "inventory_select_tutorial"
    click id "inventory_consume"
    advance until screen "choice"
    pause 0.2
    assert eval web_subject=="monsters" and renpy.showing("nyra")
    click "Он будет ходить реже."
    advance until screen "choice"
    click "Исцелить навыком и ударить оружием."
    advance until screen "choice"
    click "Нанести ловушку и обход на карту."
    advance until id "academy_to_academy_guild"
    assert eval web_stage=="brief" and game_calendar["hour"]==15 and kitchen_knows_recipe("walnut_porridge")
    assert eval "momo" in squad_members and "aurelia" in squad_members
    click id "academy_to_academy_guild"
    click id "guild_liriel"
    advance until id "equipment_apply"
    click id "equipment_apply"
    click id "player_panel_close"
    click id "equipment_apply"
    click id "player_panel_close"
    advance until screen "member_growth"
    click id "player_panel_close"
    advance until screen "web_arrange"
    click id "player_panel_close"
    advance until id "guild_liriel"
    assert eval web_stage=="hunt" and equipment_loadout("aurelia")["off_hand"] and equipment_loadout("momo")["main_hand"]

label web_route_start:
    $ day_01_completed = guild_registered = dungeon_combat_taught = True
    $ calendar_start_day(4,1)
    $ calendar_set_hour(15)
    $ player["stats"].update(atk=99,spd=100,eva=80)
    $ world_state["current_location"] = "beginner_forest"
    $ web_stage = "hunt"
    $ web_invite()
    jump academy_location

testcase web_nest_entry:
    run Language(None)
    run Start("web_route_start")
    click id "web_nest"
    advance until id "web_fight"
    click id "web_map_open"
    assert id "web_map_current_entrance"
    click id "floor_close"
    click id "web_fight"
    pause until id "squad_menu_attack"
    click id "squad_menu_attack"
    click id "squad_action_quick"
    click id "squad_confirm"
    advance until id "web_exit" timeout 18
    assert eval web_wave==1 and monster_victories("silk_spider")==1
    click id "web_exit"
    click id "expedition_accept"
    pause until id "web_nest"
    assert eval game_calendar["hour"]==16

label forest_bus_hours_start:
    $ day_01_completed = guild_registered = True
    $ calendar_start_day(5,1)
    $ calendar_set_hour(21)
    $ last_class_day = calendar_elapsed_days()
    $ world_state["current_location"] = "main_gate"
    jump academy_location

testcase forest_bus_hours:
    run Language(None)
    run Start("forest_bus_hours_start")
    click id "guild_forest_entry"
    advance until id "academy_to_main_gate" timeout 20
    assert eval world_state["current_location"]=="bus_stop" and not beginner_forest_can_travel() and academy_location_available("bus_stop")
    run Function(guild_test_unlock,"F")
    run SetDict(world_state,"current_location","beginner_forest")
    run Function(calendar_set_hour,22)
    run Jump("academy_location")
    assert eval forest_map_blocked() and not guild_gate_open() and not academy_location_available("bus_stop")
    click id "hud_map"
    click id "map_academy_hall"
    assert eval world_state["current_location"]=="beginner_forest"
    run Hide("world_map")
    click id "forest_tree_rest"
    click "Переночевать на дереве"
    advance until id "academy_to_bus_stop" timeout 20
    assert eval game_calendar["hour"]==6 and beginner_forest_can_return() and guild_gate_open()
    click id "academy_to_bus_stop"
    assert eval world_state["current_location"]=="bus_stop"

label guild_delayed_school_start:
    $ day_01_completed = True
    $ guild_registered = True
    $ world_state["current_location"] = "academy_classroom"
    $ calendar_start_day(2,1)
    $ quest_begin_story(guild_herb_order)
    $ assert not guild_breakfast_pending()
    $ calendar_start_day(12,1)
    $ assert guild_breakfast_pending()
    $ calendar_set_hour(11)
    $ assert not guild_breakfast_pending()
    $ guild_school_morning_seen = True
    $ quest_begin_story("academy_story_alchemy")
    $ academy_finish_lesson(academy_classroom_lesson("alchemy"))
    $ assert quest_tracked == "academy_story_combat"
    $ calendar_start_day(13,1)
    $ calendar_set_hour(14)
    $ academy_finish_lesson(academy_classroom_lesson("combat"))
    $ assert quest_tracked == "academy_story_history"
    $ calendar_start_day(17,1)
    $ assert not guild_breakfast_pending()
    $ calendar_set_hour(14)
    $ alive_event_day = calendar_elapsed_days()
    jump academy_guild_history_lesson

testcase guild_delayed_school:
    run Start("guild_delayed_school_start")
    advance until id "hud_map" timeout 20
    assert eval guild_gate_hint_seen and guild_gate_tutorial and quest_completed("academy_story_history")
    click id "hud_map"
    click id "map_main_gate"
    assert eval not guild_gate_tutorial and guild_gate_hint_seen

label combat_guide_test_start:
    call combat_intro
    jump mask_test_scene

testcase combat_guide_skip:
    run Language(None)
    run Start("combat_guide_test_start")
    pause until screen "stream_training" timeout 20
    click "Дальше"
    click "Назад"
    click "Пропустить"
    pause until id "squad_menu_inspect"
    assert eval stream_briefed and dungeon_combat_taught
    click id "squad_menu_inspect"
    pause until id "battle_guide"
    click id "battle_guide"
    pause until screen "stream_training"
    click "Дальше" repeat 11 timeout 40
    click "К осмотру"
    assert id "inspection_panel"
    assert eval squad_battle.actor == "nyra" and squad_battle.actions_left("main") == 1

label stream_cards_test_start:
    $ player["stats"].update(atk=90, spd=100)
    call dungeon_combat("slime", background_kind="beginner_forest_stream", roster=("momo","aurelia"), reward_kind="field")
    return

testcase stream_cards_complete:
    run Language(None)
    run Start("stream_cards_test_start")
    pause until screen "stream_training" timeout 20
    click "Дальше" repeat 12 timeout 40
    click "В бой"
    pause until id "squad_menu_physical"
    assert eval stream_briefed and dungeon_combat_taught
    click id "squad_menu_physical"
    pause .4
    click id "squad_sector_attack"
    click id "squad_action_normal"
    click id "squad_confirm"
