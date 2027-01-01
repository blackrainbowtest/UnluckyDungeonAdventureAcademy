label timetable_check_flow:
    $ game_calendar.update(month=1, day=6, hour=15)
    show screen academy_timetable_panel
    pause

testcase timetable_weekend:
    run Start("timetable_check_flow")
    pause until id "timetable_next" timeout 15
    assert eval calendar_weekday()==4 and academy_next_lesson()==(0,9,10,"orientation")
    run SetDict(game_calendar,"day",7)
    pause 0.5
    assert eval calendar_weekday()==5 and not academy_current_lesson() and academy_next_lesson()==(0,9,10,"orientation")
    run SetDict(game_calendar,"day",8)
    assert eval calendar_weekday()==6 and academy_next_lesson()==(0,9,10,"orientation")
    run SetDict(game_calendar,"day",9)
    run SetDict(game_calendar,"hour",9)
    pause 0.5
    assert eval academy_current_lesson()==(9,10,"orientation") and academy_next_lesson()==(0,11,12,"magic")
    click id "timetable_close"
    assert not screen "academy_timetable_panel"
