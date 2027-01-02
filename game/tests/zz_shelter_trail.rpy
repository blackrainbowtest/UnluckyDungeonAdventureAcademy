testcase shelter_trail_test:
    python:
        renpy.store.day_01_completed = True
        renpy.store.training_permit = True
        assert trail_encounter("training_grounds") == "help"
        assert trail_encounter("beginner_forest") is None
        assert not trail_help and not trail_available()
        trail_rescue()
        trail_rescue()
        assert quest_progress("shelter_errands",0)==2
        assert not trail_available()
        assert not trail_encounter("dormitory_5")
        trail_rescue()
        assert quest_completed("shelter_errands")
        assert trail_available() and quest_waypoint()=="beginner_forest"
        for group in trail_packs:
            trial = SquadCombat(group[0],None,1,None,group[1:])
            assert len(trial.living("enemy"))==len(group)
        trail_unlock_cache()
        assert len(trail_chests)==4 and quest_completed("shelter_hideout")
        assert trail_chests[-1]["gear"]["gear_smuggler_pack"][0]
        assert all(key in item_database for box in trail_chests for key in box["items"])
    run Show("shelter_treasure")
    assert id "shelter_chest_3"
    run Hide("shelter_treasure")
    python:
        old_gold = inventory["gold"]
        saved_slots = inventory["slots"]["equipment"]
        inventory["slots"]["equipment"] = [("gear_canvas_bag",1)] * inventory_category_limit
        assert "gear_smuggler_pack" not in trail_take(3)
        assert trail_contents(trail_chests[3]) == {"gear_smuggler_pack":1}
        inventory["slots"]["equipment"] = saved_slots
        assert trail_take(3)=={"gear_smuggler_pack":1}
        for idx in range(3):
            assert trail_take(idx)["gold"]>=95
            assert not trail_take(idx)
        assert inventory["gold"]>=old_gold+380
        assert inventory_count("gear_smuggler_pack")==1
        trail_unlock_cache()
        assert not trail_available()
