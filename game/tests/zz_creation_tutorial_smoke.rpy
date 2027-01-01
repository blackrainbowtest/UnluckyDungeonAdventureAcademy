testcase creation_tutorial_smoke:
    run Language(None)
    run Start("start")
    python:
        previous_timeout = _test.timeout
    run SetField(_test, "timeout", 35)
    pause until id "creation_tutorial_begin"
    click id "creation_tutorial_skip"
    assert not screen "create_nyra_tutorial"
    assert screen "create_nyra"
    assert eval player["free_points"] == 6 and player["name"] == ""
    assert eval player_talent("physical") == "damage"

    click id "create_nyra_tutorial_open"
    click id "creation_tutorial_begin"
    click pos (545, 650)
    assert eval player["avatar"] == "nyra_01"
    click id "creation_tutorial_next"
    click id "creation_tutorial_next"
    assert id "creation_tutorial_explanation"
    click id "creation_tutorial_next"
    assert id "creation_tutorial_stat_atk"
    assert not id "creation_tutorial_stat_mdef"
    click id "creation_tutorial_back"
    assert not id "creation_tutorial_stat_atk"
    click id "creation_tutorial_next"
    assert id "creation_tutorial_stat_atk"
    click id "creation_tutorial_next"
    assert id "creation_tutorial_stat_def"
    click id "creation_tutorial_next"
    assert id "creation_tutorial_stat_matk"
    click id "creation_tutorial_next"
    assert id "creation_tutorial_stat_mdef"
    pause 0.1
    click id "creation_tutorial_next"
    assert id "creation_tutorial_stat_eva"
    click id "creation_tutorial_next"
    assert id "creation_tutorial_stat_spd"
    click id "creation_tutorial_next"
    assert id "creation_tutorial_stat_vit"
    click id "creation_tutorial_next"
    assert id "creation_tutorial_stat_mana"
    click id "creation_tutorial_next"
    assert id "creation_tutorial_stat_control"
    pause 0.1
    click id "creation_tutorial_next"
    assert id "creation_tutorial_stat_class"
    assert id "create_class"
    click id "creation_tutorial_next"
    assert id "creation_tutorial_stat_subclass"
    click id "creation_tutorial_next"
    click id "creation_tutorial_next"
    assert not screen "create_nyra_tutorial"

    click id "create_class"
    assert screen "nyra_role_picker"
    click "Боевой маг"
    assert eval player["role"] == "mage"
    click id "create_avatar_nyra_02"
    assert eval player["avatar"] == "nyra_02"
    click id "create_talent_physical"
    click id "create_select_endurance"
    assert eval player_talent("physical") == "endurance"
    click id "create_select_damage"
    click id "create_talent_done"
    assert eval player_talent("physical") == "damage"
    click id "create_talent_passive"
    click id "create_select_pickpocket"
    click id "create_talent_done"
    assert eval player_talent("passive") == "pickpocket" and "cat" not in player["talents"]
    assert eval valid_nyra_name("Анна-Мария") and not valid_nyra_name("Найра2")
    run SetDict(player, "free_points", 1)
    click id "stat_plus_atk"
    assert eval player["free_points"] == 0 and player["stats"]["atk"] == role_stats(player["role"])["atk"]+1
    click id "create_nyra_confirm"
    assert eval player["name"] == "Найра"
    run SetField(_test, "timeout", previous_timeout)

label skills_allocation_smoke_start:
    $ generated_equipment_save = True
    $ day_01_completed = True
    $ player["free_points"] = 2
    jump academy_location

testcase skills_allocation_smoke:
    run Language(None)
    run Start("skills_allocation_smoke_start")
    click id "hud_skills"
    click id "stat_plus_atk"
    assert eval player["free_points"] == 2 and player_base_stat("atk") == 5
    click id "stat_minus_atk"
    click id "stat_plus_mana"
    click id "player_panel_close"
    assert eval player["free_points"] == 2 and player_base_stat("mana") == 5
    click id "hud_skills"
    click id "stat_plus_atk"
    click id "stat_plus_mana"
    click id "skills_save_allocation"
    assert eval player["free_points"] == 0 and player_base_stat("atk") == 6 and player_base_stat("mana") == 6
    assert eval player["max_mp"] == player_start_max_mp + 4
    run Function(renpy.save, "skills-allocation")
    run Function(renpy.load, "skills-allocation")
    pause until id "hud_skills"
    assert eval player["free_points"] == 0 and player_base_stat("atk") == 6 and player_base_stat("mana") == 6
