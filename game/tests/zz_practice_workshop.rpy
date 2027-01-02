testcase practice_workshop:
    python:
        blade = "gear_iron_sword"
        brew = "health_potion"
        practice_assign(blade)
        stock = inventory_count("iron_ingot")
        practice_assign(blade)
        assert stock == inventory_count("iron_ingot") and stock >= 2
        assert quest_status("practice_blade") == "accepted"
        bench = {}
        forge_select_work(bench, blade)
        forge_quick_fill(bench)
        problem = forge_start_problem(blade,None,bench["materials"],bench["fuel"])
        assert not problem, problem
        job = forge_begin(blade,None,bench["materials"],bench["fuel"])
        forge_resolve(job)
        assert quest_status("practice_blade") == "accepted" and inventory_count("iron_ingot") == stock
        job = forge_begin(blade,None,bench["materials"],bench["fuel"])
        job.score = job.target * 3 // 4
        result = forge_resolve(job)
        assert quest_completed("practice_blade") and inventory_count(blade), result
        practice_assign(brew)
        assert not alchemy_brew(brew)
        assert quest_status("practice_brew") == "accepted"
        assert alchemy_brew(brew,shape=(80,0))
        assert quest_completed("practice_brew") and inventory_count(brew)
    run Start("test_practice_dialogues")
    advance until "Конец" timeout 12

label test_practice_dialogues:
    scene academy_classroom_bg
    call practice_blade_offer
    show ironclad neutral at partner_position
    call practice_workshop_intro("gear_iron_sword")
    hide ironclad
    call practice_brew_offer
    show morvel neutral at partner_position
    call practice_workshop_intro("health_potion")
    "Конец"
    return
