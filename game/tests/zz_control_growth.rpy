init python:
    def check_class_control():
        for owner,(_,growth) in hero_classes.items():
            assert sum(growth.values())==3
            assert "control" in squad_allied_stats(owner,gear={},fed=False)
            for sub,(_,key,_,_) in growth_roles.items():
                one = role_stats(sub,1,owner)
                ten = role_stats(sub,10,owner)
                for stat in one:
                    assert ten[stat]-one[stat]==9*(growth.get(stat,0)+int(stat==key))
        b = SquadCombat("slime",None,1,None,(),roster=())
        a,t = b.units["nyra"], b.units["enemy_0"]
        assert t["stats"]["control"]>=1
        a["stats"]["control"] = t["stats"]["control"]+5
        assert control_chance(b,a,t,"daze",45)==55
        assert control_chance(b,t,a,"daze",45)==35
        assert control_chance(b,a,t,"stun",90)==90
        assert control_chance(b,a,dict(t,data=dict(immunities=("fear",))),"fear",70)==0
        for effect in ("poison","bleed","burn"):
            assert control_chance(b,a,t,effect,42)==42
        assert control_chance(b,t,dict(a,key="aurelia"),"web",80)==0
        assert control_chance(b,dict(a,key="ironclad"),t,"taunt",75)==90

testcase class_control:
    run Function(check_class_control)
    run Function(check_caster_profiles)
    run Function(check_school_buffs)
    run Function(check_spell_budget)
    run Start("mask_test_scene")
    pause until id "squad_menu_inspect" timeout 25
    click id "squad_menu_inspect"
    pause until id "inspection_panel"
    pause .5
    click id "inspect_tab_enemy"
    pause .4
    assert id "inspection_panel"

label subclass_scene_test:
    scene training_dungeon_bg
    $ player["stats"]["atk"] += 2
    call screen member_growth("nyra",lesson=True)
    return

testcase subclass_flow:
    run Start("subclass_scene_test")
    pause until id "subclass_open" timeout 20
    click id "subclass_open"
    pause .5
    click id "subclass_mystic"
    pause .4
    assert eval player["role"]=="mystic" and player["stats"]["atk"]==role_stats("mystic")["atk"]+2
