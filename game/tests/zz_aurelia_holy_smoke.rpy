label aurelia_holy_visit_test_start:
    $ generated_equipment_save = True
    $ day_01_completed = True
    $ day_02_aurelia_met = True
    $ calendar_start_day(5, 1)
    $ calendar_set_hour(10)
    $ world_state["current_location"] = "library"
    $ player["hp"] = 20
    $ inventory_gain_gold(10)
    jump academy_location

testcase aurelia_holy_visit_smoke:
    run Language(None)
    run Start("aurelia_holy_visit_test_start")
    click id "aurelia_visit"
    advance until screen "choice"
    assert eval player["hp"] == 60 and not character_can_act("aurelia", "heal")
    run Function(renpy.save, "aurelia-library-visit-smoke")
    run SetDict(player, "hp", 18)
    run Function(renpy.load, "aurelia-library-visit-smoke")
    pause until screen "choice"
    assert eval player["hp"] == 60
    click "Поговорить"
    click "Пожертвовать храму 10 монет"
    assert eval inventory["gold"] == 0 and character_friendship("aurelia") == 23
    advance until id "aurelia_visit"
    assert eval game_calendar["hour"] == 11 and not character_can_act("aurelia", "temple_donation")

label aurelia_holy_model_test_start:
    $ day_01_completed = True
    $ day_02_aurelia_met = True
    $ calendar_start_day(4, 1)
    $ calendar_set_hour(12)
    $ aurelia_food_offer_day = calendar_elapsed_days()
    $ inventory_add("bread", 3)
    $ aurelia_satiety_before_donation = satiety_value()
    $ assert not aurelia_donate_food({"bread": 2}) and inventory_count("bread") == 3
    $ assert aurelia_donate_food({"bread": 3}) and not inventory_has("bread") and satiety_value() == aurelia_satiety_before_donation
    $ assert character_friendship("aurelia") == 20 and not aurelia_food_offer_available()
    $ assert not aurelia_toy_offer()
    $ character_change_friendship("aurelia", "test_bond", 30)
    $ aurelia_decline_toy()
    $ assert not aurelia_toy_offer()
    $ calendar_start_day(6, 1)
    $ assert aurelia_toy_offer()
    $ quest_begin_story(aurelia_toy_quest)
    $ assert aurelia_sewer_available() and quest_waypoint() == "academy_courtyard"
    $ test_room_clear("sewer",("slime",))
    $ test_room_clear("sewer",("sewer_weaver",))
    $ assert quest_status(aurelia_toy_quest) == "ready" and not aurelia_sewer_available()
    $ assert aurelia_complete_quest() and not aurelia_complete_quest()
    $ assert inventory_count("gear_quiet_prayer") == 1 and character_friendship("aurelia") == 65
    $ change_nyra_stat("control", 1)
    $ assert player_stat_value("control") == 6
    $ equipment_set("head", equipment_choices("head")[0][2])
    $ assert player_stat_value("control") == 7
    $ inventory_add("gear_azure_rapier")
    $ player["talents"]["physical"] = "medicine"
    $ aurelia_test_battle = SquadCombat("sewer_weaver", None, 1, None, (), roster=())
    $ aurelia_test_hero = aurelia_test_battle.units["nyra"]
    $ aurelia_test_enemy = aurelia_test_battle.units["enemy_0"]
    $ aurelia_miss_before = aurelia_test_battle.ally_attack_values(aurelia_test_hero, aurelia_test_enemy, "heavy")[1]
    $ gear_instances[equipment_choices("main_hand")[0][2]]["stats"]["accuracy"] = 8
    $ equipment_set("main_hand", equipment_choices("main_hand")[0][2])
    $ assert aurelia_test_battle.ally_attack_values(aurelia_test_hero, aurelia_test_enemy, "heavy")[1] == aurelia_miss_before - 8
    $ aurelia_test_hero["stats"]["eva"] = 0
    $ aurelia_test_battle.enemy_strike(aurelia_test_enemy, aurelia_test_hero, False)
    $ assert aurelia_test_hero["web_ward_used"] and "web" not in aurelia_test_hero["effects"]
    $ aurelia_test_battle.enemy_strike(aurelia_test_enemy, aurelia_test_hero, False)
    $ assert "web" in aurelia_test_hero["effects"]
    $ aurelia_test_hero["hp"] = 30
    $ aurelia_test_battle.actor = "nyra"
    $ recovery = aurelia_test_battle.turn_recovery(aurelia_test_hero)[0] + battle_bonus(aurelia_test_hero,"combat_hp_regen")
    $ assert aurelia_test_battle.ally_turn("talent")
    $ assert "web" not in aurelia_test_hero["effects"] and aurelia_test_battle.action_budget is None
    $ assert aurelia_test_hero["hp"] == 42 + recovery
    "Проверка Аурелии."
    return

testcase aurelia_holy_model_smoke:
    run Start("aurelia_holy_model_test_start")
    assert eval quest_completed(aurelia_toy_quest)

label aurelia_holy_search_test_start:
    $ day_01_completed = True
    $ day_02_aurelia_met = True
    $ calendar_start_day(5, 1)
    $ calendar_set_hour(10)
    $ world_state["current_location"] = "library"
    $ character_change_friendship("aurelia", "test_bond", 35)
    $ aurelia_decline_toy()
    $ calendar_start_day(7, 1)
    $ calendar_set_hour(10)
    jump academy_location

testcase aurelia_holy_search_smoke:
    run Language(None)
    run Start("aurelia_holy_search_test_start")
    click id "aurelia_visit"
    pause until eval renpy.get_screen("say") and "Она вчера пыталась" in renpy.get_screen_variable("what", "say")
    click pos (1280, 650)
    click "Я не могу помочь"
    advance until screen "say"
    assert eval aurelia_toy_refusals == 2
    keysym "K_PAGEUP"
    pause until screen "choice"
    assert eval aurelia_toy_refusals == 1 and not aurelia_journal_quest()
    click "Я не могу помочь"
    pause until eval renpy.get_screen("say") and "Я попробую найти" in renpy.get_screen_variable("what", "say")
    click pos (1280, 650)
    click "Попрощаться"
    click id "aurelia_visit"
    pause until eval renpy.get_screen("say") and "Она всё-таки спустилась" in renpy.get_screen_variable("what", "say")
    click pos (1280, 650)
    pause until eval renpy.get_screen("say") and "Караул осмотрел двор" in renpy.get_screen_variable("what", "say")
    click pos (1280, 650)
    pause until eval renpy.get_screen("say") and "Покажи, где люк" in renpy.get_screen_variable("what", "say")
    click pos (1280, 650)
    pause until "Попрощаться"
    assert eval quest_status(aurelia_search_quest) == "accepted" and aurelia_sewer_available()
    run Function(test_room_clear,"sewer",("sewer_weaver",))
    click "Попрощаться"
    click id "aurelia_visit"
    pause until eval renpy.get_screen("say") and "Я нашла её" in renpy.get_screen_variable("what", "say")
    click pos (1280, 650)
    pause until eval renpy.get_screen("say") and "Я обещала" in renpy.get_screen_variable("what", "say")
    click pos (1280, 650)
    pause until eval renpy.get_screen("say") and "Можно я отнесу" in renpy.get_screen_variable("what", "say")
    click pos (1280, 650)
    pause until screen "choice"
    assert eval quest_completed(aurelia_search_quest) and not inventory_has("gear_quiet_prayer")

label aurelia_sewer_route_test_start:
    $ day_01_completed = True
    $ day_02_aurelia_met = True
    $ dungeon_combat_taught = True
    $ player["stats"]["atk"] = 90
    $ world_state["current_location"] = "academy_courtyard"
    $ quest_begin_story(aurelia_toy_quest)
    jump academy_location

testcase aurelia_sewer_route_smoke:
    run Language("english")
    run Start("aurelia_sewer_route_test_start")
    click id "aurelia_sewer"
    advance until id "squad_menu_attack" timeout 15
    assert eval squad_battle.units["enemy_0"]["entity"] == "cave_rat" and squad_battle.units["enemy_1"]["entity"] == "cave_rat"
    run SetDict(squad_battle.units["enemy_1"], "hp", 0)
    click id "squad_menu_attack"
    click id "squad_action_normal"
    click id "squad_confirm"
    pause until eval aurelia_sewer_section == 1 timeout 15
    advance until id "squad_menu_attack" timeout 15
    assert eval squad_battle.units["enemy_0"]["entity"] == "slime"
    click id "squad_menu_attack"
    click id "squad_action_normal"
    click id "squad_confirm"
    pause until eval aurelia_sewer_section == 2 timeout 15
    pause until eval renpy.get_screen("say") and "rag rabbit hangs" in renpy.get_screen_variable("what", "say")
    advance until id "squad_menu_attack" timeout 15
    assert eval squad_battle.units["enemy_0"]["name"] == "Sewer Weaver"
    click id "squad_menu_attack"
    click id "squad_action_normal"
    click id "squad_confirm"
    advance until id "hud_inventory" timeout 15
    assert eval quest_status(aurelia_toy_quest) == "ready"
    assert eval monster_victories("cave_rat") == 2 and monster_victories("sewer_weaver") == 1

label aurelia_food_screen_test_start:
    $ day_01_completed = True
    $ day_02_aurelia_met = True
    $ day_02_aurelia_talked = True
    $ aurelia_cafeteria_followup_seen = True
    $ calendar_start_day(5, 1)
    $ calendar_set_hour(12)
    $ world_state["current_location"] = "dining_hall"
    $ aurelia_food_offer_day = calendar_elapsed_days()
    $ inventory_add("bread", 3)
    jump academy_location

testcase aurelia_food_screen_smoke:
    run Language("english")
    run Start("aurelia_food_screen_test_start")
    click id "academy_lunch_sit"
    click id "academy_lunch_talk"
    click "Donate food to the orphanage"
    advance until id "aurelia_food_more_bread" timeout 15
    click id "aurelia_food_more_bread"
    click id "aurelia_food_more_bread"
    assert eval aurelia_food_donation_points(renpy.get_screen_variable("portions", "aurelia_food_donation")) == 24
    click id "aurelia_food_more_bread"
    click id "aurelia_food_confirm"
    assert eval not inventory_has("bread") and character_friendship("aurelia") == 25
