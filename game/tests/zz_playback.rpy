label speed_nested:
    $ normal_scene_speed()
    python:
        assert not _skipping and not renpy.is_skipping()
        assert not Skip().get_sensitive() and not Skip(fast=True).get_sensitive()
    call chapter1_cg("d14_flight")
    $ assert not _skipping
    return

label speed_start:
    $ assert _skipping
    $ config.skipping = "fast"
    call speed_nested
    $ assert _skipping and not renpy.is_skipping()
    $ config.skipping = "slow"
    call chapter1_intro
    $ assert _skipping and not renpy.is_skipping()
    "Speed OK"
    return

testcase speed_check:
    run Start("speed_start")
    pause until screen "c7_title" timeout 20
    assert eval not _skipping and not renpy.is_skipping()
    pause until "Speed OK" timeout 15
    assert eval _skipping

label speed_fight_start:
    $ quick_menu = True
    $ dungeon_combat_taught = True
    $ player["stats"]["spd"] = 100
    scene training_dungeon_bg
    $ config.skipping = "fast"
    call dungeon_combat("slime", background_kind="cave")
    "Playback restored"
    return

testcase speed_fight:
    run Start("speed_fight_start")
    pause until screen "squad_battle_controls" timeout 30
    assert eval not _skipping and not renpy.is_skipping()
    assert eval not Skip().get_sensitive() and not Skip(fast=True).get_sensitive()
    assert screen "quick_menu"
    assert not id "dialogue_quick_skip"
    keysym "K_TAB"
    assert eval not renpy.is_skipping()
    assert id "squad_end_turn"
    keysym "K_LCTRL"
    assert eval config.skipping is None
    click id "squad_menu_physical"
    pause .4
    click id "squad_sector_defense"
    click pos (1280,900)
    click id "squad_confirm"
    pause until "Playback restored" timeout 20
    assert eval _skipping and config.skipping is None
    assert id "dialogue_quick_skip"

testcase speed_preview:
    run Start("mask_test_scene")
    pause until id "squad_end_turn" timeout 20
    assert not id "dialogue_quick_skip"
    assert eval not _skipping and not Skip().get_sensitive()
    keysym "K_TAB"
    assert eval config.skipping is None
