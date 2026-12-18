testcase creation_tutorial_smoke:
    run Language(None)
    run Start("start")
    pause until id "creation_tutorial_begin"
    click id "creation_tutorial_skip"
    assert not screen "create_nyra_tutorial"
    assert screen "create_nyra"
    assert eval player["free_points"] == 6 and player["name"] == ""

    click id "create_nyra_tutorial_open"
    click id "creation_tutorial_begin"
    click pos (545, 650)
    assert eval player["avatar"] == "nyra_01"
    click id "creation_tutorial_next"
    click id "creation_tutorial_next"
    assert id "creation_tutorial_stat_atk"
    assert id "creation_tutorial_stat_mdef"
    assert id "creation_tutorial_stat_mana"
    click id "creation_tutorial_back"
    assert not id "creation_tutorial_stat_atk"
    click id "creation_tutorial_next"
    click id "creation_tutorial_next"
    click id "creation_tutorial_next"
    assert not screen "create_nyra_tutorial"

    click id "create_avatar_nyra_02"
    assert eval player["avatar"] == "nyra_02"
    click id "create_talent_physical"
    click id "create_select_damage"
    click "Готово"
    assert eval player_talent("physical") == "damage"
    click id "create_talent_passive"
    click id "create_select_pickpocket"
    click "Готово"
    assert eval player_talent("passive") == "pickpocket" and "cat" not in player["talents"]
    assert eval valid_nyra_name("Анна-Мария") and not valid_nyra_name("Найра2")
    run SetDict(player, "free_points", 1)
    click id "stat_plus_atk"
    assert eval player["free_points"] == 0 and player["stats"]["atk"] == 6
    click id "create_nyra_confirm"
    assert eval player["name"] == "Найра"
    exit
