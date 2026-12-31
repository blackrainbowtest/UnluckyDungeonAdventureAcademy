testcase magic_control_limits:
    assert eval safe_spell_mp(5,5,5,1,False) == 19
    assert eval safe_spell_mp(5,5,5,1,True) == 23
    assert eval safe_spell_mp(5,40,30,1,False) == 102
    assert eval safe_spell_mp(5,40,30,1,True) == 122
    assert eval squad_allied_stats("momo",gear={"control_percent":25},fed=False,pending={"control":3})["control"] == 10
    assert eval squad_allied_stats("nyra",gear={"max_mp":300},fed=False)["control"] == 5
    assert eval combat_symbol("stats","control") != missing_art
    python:
        original_loot = loot_equipment_chance("normal",1)
        player["stats"]["luck"] = player["stats"].pop("control") + 2
        companion_progress["momo"]["assigned"]["luck"] = 3
        daily_food_bonuses["luck"] = 2
        migrate_magic_control()
        migrate_magic_control()
    assert eval player_base_stat("control") == 7 and daily_food_bonuses["control"] == 2
    assert eval squad_allied_stats("momo",gear={},fed=False)["control"] == 8
    assert eval loot_equipment_chance("normal",1) == original_loot
