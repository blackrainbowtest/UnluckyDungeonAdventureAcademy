label momo_rps_smoke_start:
    $ day_01_completed = True
    $ player["name"] = "Найра"
    $ calendar_start_day(4, 1)
    $ calendar_set_hour(12)
    $ world_state["current_location"] = "dormitory_5_lounge"
    jump academy_location

testcase momo_rps_smoke:
    run Language(None)
    run Start("momo_rps_smoke_start")
    assert eval momo_is_present() and momo_can_act("rps")
    click id "momo_visit"
    click "Сыграть в «Камень, ножницы, бумага»"
    click "Камень"
    advance until screen "choice"
    click "Камень"
    advance until screen "choice"
    click "Камень"
    advance until id "momo_visit"
    assert eval not momo_can_act("rps") and momo_can_act("bowls")
    assert eval 43 <= momo_friendship() <= 45
    click id "momo_visit"
    assert not "Сыграть в «Камень, ножницы, бумага»"
    assert "Сыграть в три миски"
    exit
