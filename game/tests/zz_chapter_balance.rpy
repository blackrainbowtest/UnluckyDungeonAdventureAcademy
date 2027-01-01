# Fresh starting characters, full enemy HP. No items, skills or boss reaction.
# This measures the normal-attack baseline, not a recommended play style.
init python:
    def chapter_trial(enemy, roster, difficulty):
        fight = SquadCombat(enemy, None, difficulty, None, (), roster=roster)
        initial = sum(u["hp"] for u in fight.living("ally"))
        for turn in range(120):
            actor = fight.units[fight.actor]
            if actor["side"] == "ally":
                fight.prepare_actor()
                move = "normal" if fight.available("normal") else "end_turn"
                assert fight.ally_turn(move, "enemy_0")
            else:
                fight.enemy_turn()
            result = fight.result()
            if result:
                return result, turn+1, 100*sum(u["hp"] for u in fight.living("ally"))/initial
            fight.update_actor()
        raise AssertionError("Unresolved fight: %s %s" % (enemy, roster))

testcase chapter_balance_baseline:
    python:
        for enemy in ("slime","cave_rat","stone_guardian"):
            for roster in ((), ("momo",), ("momo","aurelia")):
                for difficulty in ((1,2,3) if enemy=="stone_guardian" else (1,)):
                    trials = [chapter_trial(enemy, roster, difficulty) for sample in range(20)]
                    wins = sum(row[0]=="victory" for row in trials)
                    actions = sum(row[1] for row in trials)/len(trials)
                    remaining = sum(row[2] for row in trials)/len(trials)
                    print("ChapterBalance %s difficulty=%d party=%d wins=%d/20 actions=%.1f HP=%.1f%%" %
                          (enemy,difficulty,1+len(roster),wins,actions,remaining))
