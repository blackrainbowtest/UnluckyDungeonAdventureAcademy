label shelter_search_check:
    $ shelter = {}
    $ inspected = []
    while not all(shelter.get(k) for k in shelter_spots):
        call screen shelter_search
        $ inspected.append(_return[0])
        if _return[0] in shelter_spots:
            $ shelter[_return[0]] = True
        $ shelter["light"] = _return[1]
    show screen shelter_inspection
    pause
    hide screen shelter_inspection
    call screen shelter_search
    $ shelter_exit = _return
    pause

testcase shelter_search_controls:
    run Start("shelter_search_check")
    pause until id "shelter_hint" timeout 15
    drag pos (1200,740) to pos (320,1070) steps 8
    assert eval not inspected
    click id "shelter_hint"
    assert eval inspected==["hint"] and shelter_clue(*shelter["light"])=="bucket"
    click pos (320,1070)
    click pos (320,1070)
    assert eval inspected==["hint","bucket","bucket"] and sum(bool(shelter.get(k)) for k in shelter_spots)==1
    click pos (1750,550)
    click pos (2120,485)
    pause 0.4
    click pos (2060,1100)
    assert eval all(shelter.get(k) for k in shelter_spots)
    pause until screen "shelter_inspection"
    click pos (1400,720)
    pause until id "shelter_exit"
    click id "shelter_exit"
    assert eval shelter_exit[0]=="exit"
