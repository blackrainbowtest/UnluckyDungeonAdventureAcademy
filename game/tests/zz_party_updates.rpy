init python:
    def party_updates_check():
        global training_run, squad_members
        shelf_order.extend(shelf_titles)
        for book in shelf_titles:
            shelf_place(book,1)
        assert all(shelf_row(book)==1 for book in shelf_titles)
        shelf_place("stance",2)
        assert shelf_row("stance")==2 and shelf_row("silk")==1

        assert inventory_add("walnut_porridge")
        assert inventory_eat_food("walnut_porridge",True)
        assert not inventory_has("walnut_porridge")
        assert quest_remote_claim(quest_definitions["academy_slime_order"])
        assert not quest_remote_claim(quest_definitions["guild_web_nest"])
        quest_runs["test_visit"] = [dict(state="accepted",period=0,progress={0:1},deadline=None)]
        assert quest_status("test_visit") == "ready"
        if config.developer:
            for remote in (None,"liriel"):
                assert any(row[0]=="test_visit" for row in quest_rows("active",True,claim_at=remote))
        gold = inventory["gold"]
        quest_claim("test_visit")
        quest_claim("test_visit")
        assert inventory["gold"] == gold+2
        squad_members = ("momo",None,None,None)
        player["exp"] = 240
        companion_daily_training(1)
        assert squad_growth_pending() and member_level("momo")>1
        assert companion_progress["momo"]["exp"]<=player["exp"]
        training_run = {"pressure":0}
        easy = dungeon_enemy_stats("slime")
        training_run = None
        solo = dungeon_enemy_stats("slime",roster=())
        party = dungeon_enemy_stats("slime")
        assert easy["hp"]<solo["hp"]<party["hp"]
        battle = SquadCombat("slime",None,1,None,())
        ally = battle.units["momo"]
        assert ally["max_hp"]>=100
        battle.change(ally,"hp",-1)
        battle.units["enemy_0"]["hp"] = 0
        before = companion_progress["momo"]["exp"]
        battle.finish("victory")
        paid = companion_progress["momo"]["exp"]
        assert paid-before>party["xp"]
        battle.finish("victory")
        assert companion_progress["momo"]["exp"]==paid

label party_updates_start:
    $ party_updates_check()
    return

testcase party_updates:
    run Start("party_updates_start")
    advance until screen "main_menu"

label party_profile_start:
    $ day_01_completed = True
    $ add_momo_contact()
    $ squad_members = ("momo",None,None,None)
    $ inventory_add("gear_iron_sword")
    show screen character_profile("momo")
    pause
    return

testcase party_profile_controls:
    run Start("party_profile_start")
    click id "profile_open_skills"
    assert screen "member_growth"
    keysym "K_ESCAPE"
    click id "profile_open_stats"
    assert id "stat_plus_atk"
    keysym "K_ESCAPE"
    click id "profile_open_gear"
    click id "equipment_slot_main_hand"
    click id "equipment_candidate_1"
    click id "equipment_apply"
    assert eval equipment_loadout("momo")["main_hand"]==1

label party_claim_start:
    $ day_01_completed = guild_registered = True
    $ web_stage = "books"
    $ world_state["current_location"] = "academy_guild"
    $ location_title = location_database["academy_guild"]["name"]
    $ quest_runs["test_visit"] = [dict(state="accepted",period=0,progress={0:1},deadline=None)]
    $ quest_runs["test_momo"] = [dict(state="accepted",period=0,progress={0:1},deadline=None)]
    show screen nyra_character_sheet(initial_tab="quests")
    pause
    jump guild_liriel_visit

testcase party_claim_controls:
    run Start("party_claim_start")
    click id "quest_row_test_visit"
    click id "quest_claim"
    assert eval quest_completed("test_visit")
    click id "player_panel_close"
    run Jump("guild_liriel_visit")
    advance until screen "academy_quests"
    click id "quest_claim"
    assert eval quest_completed("test_momo")
