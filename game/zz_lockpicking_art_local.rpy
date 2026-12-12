testcase lockpicking_art_local:
    run Language(None)
    run Start("lockpicking_smoke_start")
    click id "starter_cave_lockpick"
    pause 0.1
    run Function(dungeon_reveal_capture, "lockpicking_search_local")
    drag pos (1280, 650) to pos (1510, 650)
    pause 0.08
    run Function(dungeon_reveal_capture, "lockpicking_drag_local")
    run Function(lockpicking_session.set_angle, lockpicking_session.record["target_angle"])
    click id "lockpicking_turn"
    pause 0.15
    assert eval lockpicking_session.phase == "attempting"
    assert eval renpy.get_screen("lockpicking_screen").transforms["lockpicking_core_art"].rotate > 5
    assert eval abs(renpy.get_screen("lockpicking_screen").transforms["lockpicking_core_art"].rotate - renpy.get_screen("lockpicking_screen").transforms["lockpicking_wrench_art"].rotate) < 4
    run Function(dungeon_reveal_capture, "lockpicking_turn_local")
    exit
