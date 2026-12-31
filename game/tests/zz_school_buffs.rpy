init python:
    def check_school_buffs():
        skills = growth_skills("nyra")
        for school, (_, _, names) in arcana.items():
            battle = SquadCombat("slime", None, 1, None, (), roster=())
            battle.actor = "nyra"
            battle.school = school
            hero = battle.units["nyra"]
            kinds = set()
            for index in range(len(names)):
                assert spell_key("nyra", school, index) in skills
                battle.spell_index = index
                kind = battle.support_kind("spell")
                if kind not in spell_buff_stats and kind != "barrier":
                    continue
                kinds.add(kind)
                hero["mp"] = hero["max_mp"]
                mp = hero["mp"]
                cost = battle.spell_data(hero)[0]
                assert hero in battle.targets("spell")
                amount = support_amount(battle, hero, kind)
                cast_support(battle, hero, hero, kind)
                assert hero["mp"] == mp-cost
                assert hero not in battle.targets("spell")
                if kind == "barrier":
                    assert hero["barrier"] == amount
                else:
                    assert hero["blessings"][kind] == (amount, 3)
            assert len(kinds) >= 4, school

testcase school_buffs:
    run Function(check_school_buffs)

init python:
    def check_spell_budget():
        b = SquadCombat("slime",None,1,None,(),roster=())
        b.actor = "nyra"
        b.prepare_actor()
        hero,foe = b.units["nyra"], b.units["enemy_0"]
        hero["mp"] = hero["max_mp"] = 80
        b.school,b.spell_index = "dark",7
        assert b.support_kind("spell")=="spd"
        before = b.stat(hero,"spd")
        start = b.gap(hero)
        b.charge_mp = 12
        low = spell_blessing(b,hero,"spd")
        b.charge_mp = 23
        high = spell_blessing(b,hero,"spd")
        assert high[0]>low[0] and high[1]>low[1]
        assert hero["mp"]==80 and not hero.get("blessings")
        assert b.ally_turn("spell","nyra")
        assert hero["blessings"]["spd"]==high
        assert b.stat(hero,"spd")==before+high[0] and b.gap(hero)<start
        b.charge_mp = 12
        assert hero not in b.targets("spell")
        b.charge_mp = 23
        assert hero not in b.targets("spell")
        b.charge_mp = 40
        assert hero in b.targets("spell")
        for turn in range(high[1]):
            assert hero["blessings"]["spd"][1]==high[1]-turn
            b.advance(hero,"guard")
        assert b.stat(hero,"spd")==before
        b.school,b.spell_index = "fire",2
        b.charge_mp = None
        _,chance,turns = spell_affliction(b,hero,foe)
        b.charge_mp = 30
        status,boosted,longer = spell_affliction(b,hero,foe)
        assert boosted>chance and longer>turns
        b.add_effect(foe,status,longer)
        assert foe["effects"][status]==longer
        immune = dict(foe,data=dict(foe["data"],immunities=(status,)))
        assert spell_affliction(b,hero,immune)[1]==0
        for school,(_,_,names) in arcana.items():
            b.school = school
            for i in range(len(names)):
                b.spell_index = i
                kind = b.support_kind("spell")
                if kind not in spell_buff_stats:
                    continue
                last = (0,0)
                for cost in range(1,hero["mp"]+1):
                    b.charge_mp = cost
                    current = spell_blessing(b,hero,kind)
                    assert current[0]>=last[0] and current[1]>=last[1]
                    last = current

testcase spell_budget_check:
    run Function(check_school_buffs)
    run Function(check_spell_budget)

init python:
    def check_caster_profiles():
        b = SquadCombat("slime",None,1,None,(),roster=())
        b.actor = "nyra"
        a,enemy = b.units["nyra"],b.units["enemy_0"]
        enemy["stats"]["mdef"] = 0
        original = player["role"]
        results = {}
        try:
            for role in ("fighter","mage"):
                player["role"] = role
                a["stats"] = role_stats(role,1)
                a["mp"] = a["max_mp"] = 50
                b.school,b.spell_index = "fire",0
                hits = []
                for mp in (8,23,50):
                    b.charge_mp = mp
                    hits.append(b.ally_attack_values(a,enemy,"spell")[0])
                b.school,b.spell_index = "dark",8
                b.charge_mp = 23
                buff = spell_blessing(b,a,"atk")
                results[role] = hits,buff
                print("CasterBalance",role,hits,buff)
            physical,magical = results["fighter"][0],results["mage"][0]
            assert magical[-1]>=2*physical[-1]
            assert magical[-1]-magical[0]>=2*(physical[-1]-physical[0])
            assert results["mage"][1][0]>results["fighter"][1][0]
        finally:
            player["role"] = original
        assert member_role("aurelia")=="paladin"
        first,last = role_stats("keeper",1,"aurelia"),role_stats("keeper",10,"aurelia")
        assert last["matk"]-first["matk"]==18 and all(last[k]-first[k]==9 for k in ("def","mdef"))
        assert sum(last.values())==sum(role_stats("mage",10).values())
        assert spell_role_factor("aurelia","ward")>spell_role_factor("lirissa","ward")
        assert spell_role_factor("aurelia","attack")<spell_role_factor("lirissa","attack")
        assert spell_efficiency("aurelia",[0,0,0,10],"ward")>spell_efficiency("aurelia",[0,0,0,0],"ward")
        assert spell_efficiency("momo",[0,0,0,0],"attack")==1.

testcase caster_profiles:
    run Function(check_caster_profiles)
    run Function(check_school_buffs)
    run Function(check_spell_budget)
