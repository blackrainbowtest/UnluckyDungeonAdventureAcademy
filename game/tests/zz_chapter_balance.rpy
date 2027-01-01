# Fresh starting characters, full enemy HP. No items, skills or boss reaction.
# This measures the normal-attack baseline, not a recommended play style.
init python:
    def chapter_trial(enemy, roster, difficulty):
        fight = SquadCombat(enemy, None, difficulty, None, (), roster=roster)
        return chapter_auto_battle(fight)

    def chapter_auto_battle(fight):
        initial = sum(u["hp"] for u in fight.living("ally"))
        for turn in range(240):
            actor = fight.units[fight.actor]
            if actor["side"] == "ally":
                fight.prepare_actor()
                move = "normal" if fight.available("normal") else "end_turn"
                assert fight.ally_turn(move, fight.living("enemy")[0]["key"])
            else:
                fight.enemy_turn()
            result = fight.result()
            if result:
                return result, turn+1, 100*sum(u["hp"] for u in fight.living("ally"))/initial
            fight.update_actor()
        raise AssertionError("Unresolved fight: %s %s" % (fight.units["enemy_0"]["entity"], fight.roster))

testcase chapter_balance_baseline:
    python:
        original_timeout = _test.timeout
    run SetField(_test, "timeout", 90)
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
    run SetField(_test, "timeout", original_timeout)

# Sweep all generated combat rooms by depth, boss last. No loot, XP, traps or rests.
init python:
    def chapter_sweep(rooms, roster, difficulty):
        carry = {}
        for room in sorted(rooms.values(), key=lambda r: (bool(r.get("boss")), r["depth"])):
            if not room.get("enemy"):
                continue
            fight = SquadCombat(room["enemy"], None, difficulty, room.get("route_risk"),
                                room.get("group_support",()), roster=roster)
            fight.background_kind = "boss_room" if room.get("boss") else "cave"
            for key,(hp,mp) in carry.items():
                fight.units[key].update(hp=hp, mp=mp)
            fight.update_actor()
            if chapter_auto_battle(fight)[0] != "victory":
                return False
            carry = {key:(u["hp"],u["mp"]) for key,u in fight.units.items() if u["side"]=="ally"}
            carry["nyra"] = (max(1,carry["nyra"][0]),carry["nyra"][1])
        return True

testcase chapter_cave_sweep:
    python:
        original_timeout = _test.timeout
    run SetField(_test, "timeout", 90)
    python:
        for difficulty in (1,2,3):
            maps = [starter_cave_generate_rooms(difficulty,player["level"]) for sample in range(10)]
            for rooms in maps:
                squad_generate_cave_packs(rooms,difficulty)
            for roster in ((), ("momo",), ("momo","aurelia")):
                clears = sum([chapter_sweep(rooms,roster,difficulty) for rooms in maps])
                print("CaveSweep difficulty=%d party=%d clears=%d/10" % (difficulty,1+len(roster),clears))
    run SetField(_test, "timeout", original_timeout)

testcase chapter_boss_growth:
    python:
        original_timeout = _test.timeout
    run SetField(_test,"timeout",90)
    python:
        party = ("momo","aurelia")
        for level in (5,9,12,15):
            target_xp = player_exp_for_level(level)
            gain_player_exp(target_xp-player["exp"])
            for owner in party:
                companion_gain((owner,),target_xp-companion_progress[owner]["exp"])
            assert all([member_level(k)==level for k in party])
            for foe in ("stone_guardian","forest_queen","vishap"):
                difficulty = 2 if foe=="vishap" else 1
                wins = 0
                for attempt in range(5):
                    fight = SquadCombat(foe,None,difficulty,None,(),roster=party)
                    fight.background_kind = "boss_room"
                    wins += chapter_auto_battle(fight)[0]=="victory"
                print("ChapterGrowth level=%d enemy=%s wins=%d/5" % (level,foe,wins))
    run SetField(_test,"timeout",original_timeout)

testcase chapter_gear_comparison:
    python:
        original_timeout = _test.timeout
    run SetField(_test,"timeout",90)
    python:
        party = ("momo","aurelia")
        for level, enemies, difficulty in ((5,("stone_guardian",),1),(9,web_waves[2],1),
                                           (11,bus_packs["roof_beam"],2),(15,("vishap",),2)):
            target_xp = player_exp_for_level(level)
            gain_player_exp(target_xp-player["exp"])
            for owner in party:
                companion_gain((owner,),target_xp-companion_progress[owner]["exp"])
            gear = {}
            for index, item in enumerate(("gear_leather_helm","gear_padded_shoulders","gear_grip_gloves",
                                          "gear_training_vest","gear_travel_trousers","gear_soft_boots","gear_iron_sword")):
                data = power_generate(item,"grant",level=level,quality=75,seed=100+index)
                assert data and inventory_add(item,instance=data), item
                gear[item_database[item]["slot"]] = equipment_serial
            for dressed in (False,True):
                wins = actions = 0
                for attempt in range(5):
                    nyra_equipped.clear()
                    if dressed:
                        nyra_equipped.update(gear)
                        for serial in gear.values():
                            piece = gear_instances[serial]
                            piece["durability_current"] = piece["durability_max"]
                    fight = SquadCombat(enemies[0],None,difficulty,None,enemies[1:],roster=party,adaptive=level==5)
                    outcome, turns, health = chapter_auto_battle(fight)
                    wins += outcome=="victory"
                    actions += turns
                print("ChapterKit level=%d geared=%s wins=%d/5 actions=%.1f" % (level,dressed,wins,actions/5.0))
    run SetField(_test,"timeout",original_timeout)
