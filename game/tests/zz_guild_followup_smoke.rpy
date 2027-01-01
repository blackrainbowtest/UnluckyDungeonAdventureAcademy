label guild_followup_smoke_start:
    $ day_01_completed = True
    $ dungeon_combat_taught = True
    $ calendar_start_day(4, 1)
    $ calendar_set_hour(12)
    $ guild_test_unlock("D")
    $ quest_runs[guild_beetle_order] = [{"state": "claimed", "period": 0, "progress": {0: 1}, "deadline": None}]
    $ momo_forest_compass_seen = True
    $ inventory_add("momo_magic_compass")
    $ inventory_gain_gold(20)
    $ player["stats"].update(atk=100, spd=100)
    $ world_state["current_location"] = "academy_guild"
    jump academy_location

testcase guild_spider_reroute_smoke:
    run Language(None)
    run Start("guild_followup_smoke_start")
    click id "guild_board"
    click id "quest_row_guild_missing_signs"
    click id "quest_accept"
    click id "quest_board_close"
    assert eval quest_status(guild_spider_order) == "accepted"
    run SetDict(world_state, "current_location", "main_gate")
    run Jump("academy_location")
    click id "guild_forest_entry"
    click pos (1280, 650) until id "guild_stop_forest" timeout 15
    click id "guild_stop_forest"
    click "Купить билет в Лес новичков за 20 золота"
    click pos (1280, 650) until id "guild_spider_hollow" timeout 15
    click id "guild_spider_hollow"
    click pos (1280, 650) until "Оставить гнездо в покое и отметить обход" timeout 15
    click "Оставить гнездо в покое и отметить обход"
    click pos (1280, 650) until id "hud_inventory" timeout 15
    assert eval beginner_spider_signs_outcome == "rerouted" and not monster_victories("venom_spider")
    assert eval quest_status(guild_spider_order) == "ready"
    run SetDict(world_state, "current_location", "academy_guild")
    run Jump("academy_location")
    python:
        contract = quest_current(guild_spider_order)
        payout = quest_reward(guild_spider_order, contract)
        expected_gold = inventory["gold"] + payout["gold"]
        for index, offer in enumerate(payout.get("bonus", ())):
            if contract.get("bonus_counts", {}).get(index, 0) >= offer["required"]:
                expected_gold += offer["reward"]["gold"]
    click id "guild_liriel"
    advance until id "guild_board" timeout 45
    assert eval quest_completed(guild_spider_order)
    assert eval inventory["gold"] == expected_gold
    click id "guild_routes"
    click pos (1280, 650) until eval renpy.get_screen("say") and "теперь это его дом" in renpy.get_screen_variable("what", "say") timeout 15

testcase guild_spider_fight_smoke:
    run Language(None)
    run Start("guild_followup_smoke_start")
    run Function(quest_begin_story, guild_spider_order)
    run SetDict(world_state, "current_location", "beginner_forest")
    run Jump("academy_location")
    click id "guild_spider_hollow"
    click pos (1280, 650) until "Забрать таблички и сразиться с пауком" timeout 15
    click "Забрать таблички и сразиться с пауком"
    pause until id "squad_menu_attack"
    click id "squad_menu_attack"
    click id "squad_action_normal"
    click id "squad_confirm"
    click pos (1280, 650) until id "hud_inventory" timeout 15
    assert eval beginner_spider_signs_outcome == "recovered" and monster_victories("venom_spider") == 1
    assert eval quest_status(guild_spider_order) == "ready"

label guild_evening_chat_smoke_start:
    $ day_01_completed = True
    $ calendar_start_day(3, 1)
    $ calendar_set_hour(18)
    $ guild_test_unlock("D")
    $ beginner_forest_stream_fought = True
    $ world_state["current_location"] = "dormitory_5_corridor"
    jump academy_location

testcase guild_evening_chat_smoke:
    run Language(None)
    run Start("guild_evening_chat_smoke_start")
    pause until id "story_phone_reply_A"
    assert eval "Слизень от комментариев отказался." in renpy.get_screen_variable("messages", "story_phone_chat")[0][1]
    click id "story_phone_reply_B"
    assert eval guild_evening_answer == "B" and "пожелавшая остаться буквой" in renpy.get_screen_variable("messages", "story_phone_chat")[-1][1]
    click id "story_phone_next"
    assert eval guild_herb_evening_seen
