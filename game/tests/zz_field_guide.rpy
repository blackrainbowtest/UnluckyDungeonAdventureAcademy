label field_guide_checks:
    $ calendar_start_day(6,1)
    $ alive_event_day = calendar_elapsed_days()
    $ calendar_set_hour(12)
    $ guild_test_unlock("F")
    $ day_01_completed = True
    $ world_state["current_location"] = "academy_guild"
    $ web_stage = "done"
    $ bus_due = calendar_elapsed_days()+1
    python:
        assert set(dungeon_enemies)==set(dungeon_material_groups)==set(encyclopedia_monsters)
        for species in dungeon_enemies:
            assert guide_records(species), species
            assert field_search_text(species)
            for site,depth,mode in guide_records(species):
                assert guide_odds(species,depth,mode), (species,site)
        for npc,route in field_routes.items():
            assert route[3] in item_database
            assert len(set(route[2]))==3
        assert len(material_table("silk_spider",1)[0])==3
        encyclopedia_learn("silk_spider","basic")
        assert "silk_spider" in encyclopedia_matches("шёлк")
        assert "silk_spider" in encyclopedia_matches("логово")
    show screen monster_encyclopedia
    jump academy_location

testcase field_guide_patrol:
    run Language(None)
    run Start("field_guide_checks")
    click id "encyclopedia_card_silk_spider"
    assert id "field_guide_title"
    click id "encyclopedia_close"
    click id "field_patrol"
    click id "patrol_momo"
    advance until id "squad_menu_attack" timeout 20
    run Function(bus_test_weaken)
    click id "squad_menu_attack"
    click id "squad_action_normal"
    click id "squad_confirm"
    advance until "Дважды стукнуть по столу" timeout 20
    click "Дважды стукнуть по столу"
    advance until id "field_patrol" timeout 15
    assert eval patrol_choices["momo"]=="knock" and patrol_pack("momo")==("cave_mimic","cave_rat")
    run SetDict(patrol_wins,"momo",2)
    run SetDict(patrol_letters,"liriel",True)
    run SetDict(patrol_letters,"aurelia",True)
    click id "field_patrol"
    click id "patrol_momo"
    advance until id "squad_menu_attack" timeout 20
    run Function(bus_test_weaken)
    click id "squad_menu_attack"
    click id "squad_action_normal"
    click id "squad_confirm"
    advance until id "field_patrol" timeout 20
    assert eval patrol_letters["momo"] and inventory_has("mimic_tooth")
    click id "field_patrol"
    click id "patrol_open"
    advance until id "field_patrol" timeout 20
    assert eval patrol_reunion
