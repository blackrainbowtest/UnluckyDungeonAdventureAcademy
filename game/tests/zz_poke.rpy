testcase poke_cave:
    run Start("starter_cave_random_smoke_start")
    click id "poke_nyra"
    click id "poke_nyra"
    click id "poke_nyra"
    click id "poke_nyra"
    assert eval poke_counts.get("nyra")==4 and renpy.showing("nyra holding_map")
    click id "poke_nyra"
    click id "poke_nyra"
    click id "poke_nyra"
    click id "poke_nyra"
    assert not id "poke_nyra"
    assert eval not renpy.showing("nyra")
    click id "starter_cave_forward"
    assert id "poke_nyra"
    assert eval not poke_counts and renpy.showing("nyra holding_map")

testcase poke_guest:
    run Start("momo_rps_smoke_start")
    click id "momo_in_room"
    assert eval poke_counts.get("momo")==1
    assert id "momo_visit"
