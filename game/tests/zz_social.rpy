label social_smoke_start:
    $ generated_equipment_save = True
    $ nyra_meet_character("director")
    call screen nyra_character_sheet(initial_tab="contacts")
    return

label social_treat_start:
    $ calendar_start_day(5, 1)
    $ calendar_set_hour(13)
    $ day_01_completed = True
    $ alive_base_chance = 100
    $ alive_max_chance = 100
    $ assert alive_pick_event("academy_hall") == "social_meeting"
    $ assert alive_pick_event("academy_hall") is None
    $ character_satiety["nyra"] = 50
    call screen social_dialogue("director", encounter=True, dish="spiced_pear")
    call screen social_dialogue("director", encounter=True, dish="spiced_pear")
    call screen academy_quests(journal=True)
    return

testcase social_smoke:
    run Language(None)
    run Start("social_smoke_start")
    assert eval set(social_topics) == set(character_profiles)
    assert eval set(social_topics) == set(social_visits)
    assert eval all(len(pair) == 2 and all(pair) for pair in social_visits.values())
    assert eval all(social_visit_line(npc, end) for npc in social_topics for end in (False, True))
    assert eval all(len(rows) >= 2 and all(len(row) == 6 for row in rows) for rows in social_topics.values())
    click id "nyra_contact_director"
    click id "character_contact_profile_close"
    run Show("social_dialogue", npc_id="director")
    click id "social_accept"
    click id "social_answer_0"
    assert id "social_reply"
    assert eval character_friendship("director") == 3 and not character_can_act("director", "chat")
    assert eval social_previous["director"] in social_read["director"]
    assert eval social_previous["director"] not in social_remaining("director")
    click id "social_close"
    run Jump("social_treat_start")
    click id "social_decline"
    assert eval satiety_value() == 50
    click id "social_taste"
    click id "social_answer_1"
    assert eval satiety_value() > 50 and not nyra_treat_opinions["spiced_pear"]
    assert eval character_friendship("director") == 3
    run Function(quest_accept, "test_visit")
    run Function(quest_track, "test_visit")
    run Function(quest_begin_story, "academy_story_magic", False)
    click id "social_close"
    click id "quest_row_academy_story_magic"
    assert not id "quest_cancel"
    run Function(quest_cancel, "academy_story_magic")
    assert eval quest_status("academy_story_magic") == "accepted"
    click id "quest_row_test_visit"
    click id "quest_cancel"
    click "Да"
    assert eval quest_status("test_visit") == "cancelled" and quest_tracked is None and quest_can_accept("test_visit")
    run Function(renpy.save, "social-smoke")
    run Function(quest_accept, "test_visit")
    run SetDict(nyra_treat_opinions, "spiced_pear", True)
    run Function(renpy.load, "social-smoke")
    pause until screen "academy_quests"
    assert eval quest_status("test_visit") == "cancelled" and not nyra_treat_opinions["spiced_pear"]
    run Function(renpy.unlink_save, "social-smoke")

label social_lirissa_encounter_start:
    $ nyra_meet_character("lirissa")
    $ location_id = "academy_classroom"
    call screen social_dialogue("lirissa", encounter=True)
    return

testcase social_lirissa_encounter:
    run Start("social_lirissa_encounter_start")
    click id "social_accept"
    click id "social_answer_0"
    assert id "social_reply"
    click id "social_close"
