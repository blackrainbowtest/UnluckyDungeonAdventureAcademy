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
