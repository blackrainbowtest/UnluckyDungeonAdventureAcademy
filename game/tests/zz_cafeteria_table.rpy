label cafeteria_table_check:
    $ game_calendar.update(month=1,day=2,hour=12)
    $ day_01_completed = True
    call screen academy_cafeteria_table
    $ assert _return=="profile"
    $ game_calendar["hour"] = 10
    call screen academy_cafeteria_table
    $ assert _return=="talk"
    $ game_calendar.update(day=3,hour=13)
    $ day_01_completed = False
    call screen academy_cafeteria_table
    $ assert _return=="wait"
    call screen academy_cafeteria_table
    $ table_closed = _return
    pause

testcase cafeteria_table_options:
    run Start("cafeteria_table_check")
    pause until id "academy_lunch_profile" timeout 15
    assert id "academy_lunch_gift"
    assert id "academy_lunch_snack"
    pause 0.5
    click id "academy_lunch_profile"
    assert not id "academy_lunch_wait"
    click id "academy_lunch_talk"
    pause until id "academy_lunch_wait"
    assert not id "academy_lunch_profile"
    assert not id "academy_lunch_gift"
    pause 0.5
    click id "academy_lunch_wait"
    click id "academy_lunch_stand"
    assert eval table_closed is False
