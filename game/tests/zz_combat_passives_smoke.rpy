label combat_passives_smoke_start:
    $ squad_members = ("momo", "aurelia", "ironclad", None)
    $ passives_test_battle = SquadCombat("beetle", None, 3, None, ("beetle", "beetle"))
    python:
        fight = passives_test_battle
        hero = fight.units["nyra"]
        momo_unit = fight.units["momo"]
        aurelia_unit = fight.units["aurelia"]
        ironclad_unit = fight.units["ironclad"]
        target = fight.units["enemy_0"]
        neighbor = fight.units["enemy_1"]
        distant = fight.units["enemy_2"]
        target.update(cell=(1, 1), hp=30)
        neighbor.update(cell=(0, 1), hp=24)
        distant.update(cell=(0, 0), hp=20)
        for placed in (target, neighbor, distant):
            placed["cells"] = (placed["cell"],)

        renpy.random.pushback([0.0])
        fight.attack_passive(hero, target, 12, "finisher")
        assert (target["hp"], neighbor["hp"], distant["hp"]) == (30, 24, 14)

        renpy.random.pushback([0.0, 0.0])
        fight.attack_passive(momo_unit, target, 12, "momo_sweep")
        fight.attack_passive(ironclad_unit, target, 12, "ironclad_sweep")
        assert (neighbor["hp"], distant["hp"]) == (12, 14)

        renpy.random.pushback([0.0, 0.0, 0.0, 0.0, 0.0])
        fight.attack_passive(momo_unit, target, 12, "momo_stun")
        fight.attack_passive(ironclad_unit, neighbor, 12, "ironclad_stun")
        fight.attack_passive(ironclad_unit, distant, 12, "ironclad_fear")
        fight.attack_passive(aurelia_unit, distant, 12, "aurelia_blind")
        fight.attack_passive(aurelia_unit, target, 12, "aurelia_holy")
        assert target["hp"] == 27
        assert target["effects"]["stun"] == neighbor["effects"]["stun"] == 1
        assert distant["effects"]["fear"] == 2 and distant["effects"]["blind"] == 1
        assert fight.enemy_damage(distant, 20) == 15

        fight.actor = distant["key"]
        all_hp = [unit["hp"] for unit in fight.living("ally")]
        fight.enemy_turn()
        assert [unit["hp"] for unit in fight.living("ally")] == all_hp
        assert "blind" not in distant["effects"] and distant["effects"]["fear"] == 1
        fight.actor = target["key"]
        fight.enemy_turn()
        assert "stun" not in target["effects"]
        assert [unit["hp"] for unit in fight.living("ally")] == all_hp

        hero["hp"] = 10
        ironclad_unit["stats"]["atk"] = 50
        renpy.random.pushback([0.0, 0.0])
        fight.attack_passive(aurelia_unit, target, 12, "aurelia_mend")
        fight.attack_passive(momo_unit, target, 12, "momo_rally")
        assert hero["hp"] == 13 and fight.stat(ironclad_unit, "atk") == 53

        combat_passive_practice["pickpocket"] = 11
        renpy.random.pushback([0.0])
        fight.attack_passive(hero, target, 12, "pickpocket")
        fight.attack_passive(hero, target, 12, "pickpocket")
        assert inventory["gold"] == target["level"] * 3
        assert combat_passive_rank("pickpocket") == 2 and combat_passive_practice["pickpocket"] == 12
        assert combat_passive_chance("nyra", "pickpocket") == 16

        duel = SquadCombat("beetle", None, 1, None, (), roster=())
        hero, target = duel.units["nyra"], duel.units["enemy_0"]
        hero["first_strike"] = False
        base_damage = duel.ally_attack_values(hero, target, "spell")[0]
        renpy.random.pushback([0.0])
        duel.ally_attack(hero, target, "spell")
        assert target["max_hp"] - target["hp"] == min(target["max_hp"], base_damage * 3 // 2 + 1)
    jump academy_location

testcase combat_passives_smoke:
    run Language(None)
    run Start("combat_passives_smoke_start")
    assert id "hud_inventory"
