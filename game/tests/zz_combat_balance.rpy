testcase combat_recovery_and_defense:
    python:
        balance_fight = SquadCombat("stone_guardian", None, 1, None, (), roster=())
        balance_hero = balance_fight.units["nyra"]
        balance_hero["stats"].update({"vit":5, "mana":5, "atk":5, "def":5, "matk":5})
        balance_hero.update(hp=20, mp=0)
        balance_fight.advance(balance_hero, "guard")
    assert eval (balance_hero["hp"], balance_hero["mp"]) == (27, 6)
    python:
        balance_hero["stats"].update({"vit":6, "mana":6, "atk":9, "def":9, "matk":9})
        old_weight = balance_fight.target_weight(balance_hero)
    assert eval balance_fight.turn_recovery(balance_hero) == (8,7)
    assert eval balance_fight.counter_chance(balance_hero) == 9
    python:
        balance_hero["stats"].update({"atk":10, "def":10, "matk":10})
    assert eval balance_fight.turn_recovery(balance_hero) == (10,8)
    assert eval balance_fight.target_weight(balance_hero) > old_weight
    assert eval balance_fight.counter_chance(balance_hero) == 10
    run SetDict(balance_hero["effects"],"armor_break",1)
    assert eval balance_fight.counter_chance(balance_hero) == 8
    run SetDict(balance_hero["effects"],"stun",1)
    assert eval balance_fight.counter_chance(balance_hero) == 0

testcase combat_stationary_actions:
    python:
        for move in ("spell", "heal", "normal"):
            cast_fight = SquadCombat("stone_guardian", None, 1, None, (), roster=())
            cast_fight.actor = "nyra"
            caster = cast_fight.units["nyra"]
            caster["hp"] -= 20
            cast_fight.prepare_actor()
            cast_target = "nyra" if move == "heal" else "enemy_0"
            assert squad_resolve_visual(cast_fight, (move, cast_target, False))
            sequence = cast_fight.visual
            if move == "normal":
                assert sequence["approach"] > 0
            else:
                assert combat_pose(sequence, caster) == "combat_cast_magic"
                assert not (sequence["approach"] or sequence["dx"] or sequence["dy"] or sequence["contact"])
        shot = SquadCombat("stone_guardian", None, 1, None, (), roster=("riot",))
        shot.actor = "riot"
        shot.prepare_actor()
        assert squad_resolve_visual(shot, ("heavy", "enemy_0", False))
        assert not shot.visual["approach"] and not shot.visual["contact"]
        for enemy in ("cultist_archer", "rootling"):
            cast_fight = SquadCombat(enemy, None, 3, None, (), roster=())
            cast_fight.actor = "enemy_0"
            caster = cast_fight.units["enemy_0"]
            if enemy == "rootling":
                caster["hp"] = 1
            assert squad_resolve_visual(cast_fight)
            assert not cast_fight.visual["approach"]
    assert eval combat_pose(cast_fight.visual, caster) == "combat_cast_magic"
    assert eval all(enemy_combat_art(k, "combat_cast_magic") for k in dungeon_hard_spellbooks)
    assert eval all(character_has_sprite(k,"combat_cast_magic") for k in ("nyra",)+tuple(companion_roles))
    assert eval all(enemy_combat_art(k, "combat_"+reaction_options[1][2]) for k in ("nyra",)+tuple(companion_roles))

testcase combat_defense_riposte:
    python:
        riposte_fight = SquadCombat("beetle", None, 1, None, (), roster=())
        defender = riposte_fight.units["nyra"]
        attacker = riposte_fight.units["enemy_0"]
        riposte_fight.actor = attacker["key"]
        defender["stats"].update({"def":50, "eva":0, "atk":20})
        attacker["stats"]["atk"] = 60
        attacker_hp = attacker["hp"]
    assert eval riposte_fight.counter_chance(defender) == 40
    python:
        renpy.random.pushback([0.0,0.0])
        riposte_fight.enemy_strike(attacker, defender, False)
    assert eval attacker["hp"] < attacker_hp
    python:
        defender["barrier"] = 500
        attacker_hp = attacker["hp"]
        riposte_fight.enemy_strike(attacker, defender, False)
    assert eval attacker["hp"] == attacker_hp
