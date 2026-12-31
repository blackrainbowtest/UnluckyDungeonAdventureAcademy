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
testcase spell_wheel_charge:
    run Start("mask_test_scene")
    pause until id "squad_end_turn" timeout 30
    python:
        for u in squad_battle.units.values():
            u["effects"].clear()
            u.get("blessings",{}).clear()
        assert [spell_heat(m,20) for m in (20,25,30,40,50,60)]==[0,10,25,60,90,100]
        assert effective_mp(60,20)==37.5
        assert wheel_schools({"spell_slots":{"light":[1]}},False)=={}
        assert wheel_schools({"spell_slots":{"light":[1]}},True)=={"light":[1]}
    run Function(renpy.restart_interaction)
    click id "squad_menu_arcane"
    pause .4
    click id "squad_sector_offense"
    pause .5
    click pos (1431,833)
    assert eval squad_battle.school=="fire"
    click pos (770,468)
    assert eval squad_battle.target_mode=="spell"
    click pos (927,1011)
    assert eval squad_battle.charge_mp==spell_details(squad_battle.units["nyra"],"fire",0)[0]
    drag pos (1034,934) to pos (1034,429) steps 5
    pause .3
    pause .5
    assert eval squad_battle.charge_mp==42
    drag pos (405,682) to pos (506,429) steps 4
    assert eval squad_battle.charge_mp==42
    assert eval squad_battle.target_mode=="spell"
    assert eval squad_battle.units["nyra"]["mp"]==50
    run SetField(squad_battle,"support_filter",True)
    run SetField(squad_battle,"school","light")
    run Function(pick_spell,squad_battle,3)
    pause .5
    pause .4
    python:
        b = squad_battle
        a = b.units["nyra"]
        assert b.ally_turn("spell","nyra")
        assert a.get("barrier",0)>0
        b = SquadCombat("stone_guardian",None,1,None,(),roster=())
        b.actor = "nyra"
        b.prepare_actor()
        a = b.units["nyra"]
        a["spell_slots"] = {"fire":[0]}
        open_spell_branch(b,False)
        assert b.school=="fire"
        pick_spell(b,0)
        a["mp"] = a["max_mp"] = 120
        b.charge_mp = 120
        assert charged_spell(b,a)[3]==100
        assert b.ally_turn("spell","enemy_0")
        assert a["mp"]==0 and a["effects"]["stun"]>=1
        assert a["spell_memory"][("fire",0)]==120
        pick_spell(b,0)
        assert b.charge_mp is None
