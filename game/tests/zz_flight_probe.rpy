# Run independently with "test flight_probe". Isolates rendering from battle AI.
init python:
    def flight_probe_tick(st, at):
        import time
        samples = renpy.session.get("flight_samples")
        if samples is not None:
            samples.append(time.perf_counter())
        return Null(), .001

screen flight_probe_screen(count, impact):
    add Solid("#231936")
    for i in range(count):
        $ source = (260 if i%2==0 else 2300, 250+i*110)
        $ dest = (2560-source[0], source[1])
        $ element = ("arrow","fire","water","earth","wind","dark","lightning","ice","light")[i]
        $ probe = dict(stone=element=="earth", origin=source, destinations=(dest,), school=element, color="#ffbb88", friendly=False, missed=False, blocked=i==0)
        use cast_animation(probe,impact)
    add DynamicDisplayable(flight_probe_tick)
    timer .52 action Return()

label flight_probe_start:
    python hide:
        for count in (1,9):
            renpy.session["flight_samples"] = []
            for cycle in range(4):
                for impact in (False, True):
                    renpy.call_screen("flight_probe_screen", count, impact)
            times = renpy.session.pop("flight_samples")
            gaps = sorted((b-a)*1000 for a,b in zip(times,times[1:]) if b>a)
            assert gaps, "No redraw samples"
            if gaps:
                print("FlightProbe count=%d samples=%d mean_ms=%.1f p95_ms=%.1f" % (count,len(gaps),sum(gaps)/len(gaps),gaps[int(.95*len(gaps))]))
    $ renpy.session["flight_done"] = True
    pause
    return

testcase flight_probe:
    run SetDict(renpy.session,"flight_done",False)
    python:
        fight = SquadCombat("cultist_archer", None, 3, None, (), roster=("riot",))
        for shooter, victim in (("riot","enemy_0"), ("enemy_0","riot")):
            fight.actor = shooter
            shot = squad_ranged_weapon(fight.units[shooter])
            assert shot == "arrow"
            hit = cast_plan(fight,"normal",victim,None,(),"block",shot)
            miss = cast_plan(fight,"normal",victim,None,(),"evade",shot)
            assert hit["blocked"] and not hit["missed"]
            assert miss["missed"] and miss["destinations"] != hit["destinations"]
            assert hit["travel"] > 0 and hit["school"] == "arrow"
        fight.actor = "nyra"
        assert not cast_plan(fight,"heal","nyra","light",(),None)["travel"]
        team = cast_plan(fight,"heal","nyra","light",("nyra","riot"),None)
        assert team["friendly"] and len(team["destinations"]) == 2
    run Start("flight_probe_start")
    pause until eval renpy.session["flight_done"] timeout 70
