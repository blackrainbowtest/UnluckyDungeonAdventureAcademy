label league_progress_start:
    $ day_01_completed = True
    call screen campus_board
    return

testcase league_progress:
    run Start("league_progress_start")
    pause until id "league_fresh" timeout 15
    click id "league_fresh"
    assert eval renpy.get_screen_variable("fresh","campus_board")
    assert eval "tessa" in league_order(True) and "odelle" not in league_order(True)
    assert eval campus_level("odelle")>=30 and campus_level("tessa")==1
    python:
        for day in range(1,9):
            league_tick(day)
        snapshot = dict(league_jobs)
        league_tick(8)
    assert eval snapshot == league_jobs and league_jobs["tessa"]>=8
    assert eval league_gear["tessa"]>0 and campus_level("tessa")>1
    assert eval len(league_archive[1])==11 and len(freshman_archive[1])==4
    click id "league_all"
    assert eval not renpy.get_screen_variable("fresh","campus_board")
    run Show("campus_portrait",student="tessa")
    pause until screen "campus_portrait"
