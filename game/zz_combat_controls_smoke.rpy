label combat_controls_smoke_start:
    $ training_permit = True
    $ calendar_start_day(3, 1)
    $ calendar_set_hour(12)
    $ starter_cave_enter()
    scene expression starter_cave_backdrop("guardian_hall")
    show screen hud(story_mode=True, location_title=_("Начальная пещера"))
    $ starter_cave_state["room"] = "guardian_hall"
    $ cave_target = "stone_guardian"
    jump starter_cave_fight

testcase combat_enemy_inspection:
    run Language(None)
    run Start("combat_controls_smoke_start")
    advance until id "combat_attack"
    run Function(setattr, renpy.store, "guardian_initial_size", renpy.get_image_bounds("starter_cave_guardian")[2:])
    run Function(setattr, renpy.store, "nyra_initial_size", renpy.get_image_bounds("dungeon_nyra")[2:])
    click pos (1870, 635)
    assert eval renpy.get_widget("dungeon_enemy_hp_labels", "combat_inspect_hp", layer="master").text == ["60/60"]
    assert eval renpy.get_widget("dungeon_enemy_hp_labels", "combat_inspect_arm", layer="master").text == ["8/8"]
    assert eval combat_turn == 1
    pause 0.65
    click pos (1870, 635)
    pause 0.5
    assert eval renpy.get_screen("dungeon_enemy_hp_labels", layer="master") is not None
    pause 0.6
    assert eval renpy.get_screen("dungeon_enemy_hp_labels", layer="master") is None
    run Function(renpy.random.seed, 0)
    click id "combat_attack"
    click id "combat_normal"
    click id "combat_body"
    advance until id "combat_attack"
    assert eval renpy.get_image_bounds("starter_cave_guardian")[2:] == guardian_initial_size
    assert eval renpy.get_image_bounds("dungeon_nyra")[2:] == nyra_initial_size
    click pos (1870, 635)
    assert eval renpy.get_widget("dungeon_enemy_hp_labels", "combat_inspect_hp", layer="master").text == ["53/60"]
    click id "combat_attack"
    click id "combat_normal"
    click id "combat_arm"
    advance until id "combat_attack"
    click pos (1870, 635)
    assert eval renpy.get_widget("dungeon_enemy_hp_labels", "combat_inspect_arm", layer="master").text == ["4/8"]
    exit

testcase combat_controls_desktop:
    if eval not renpy.variant("touch"):
        run Language(None)
        run Start("combat_controls_smoke_start")
        assert screen "say"
        advance until id "combat_attack"
        assert not screen "say"
        assert id "combat_turn_order"
        move id "combat_attack"
        assert id "combat_tooltip"
        move pos (1280, 750)
        assert not id "combat_tooltip"
        move id "combat_guard"
        assert id "combat_tooltip"
        click id "combat_attack"
        click id "combat_normal"
        assert id "combat_body"
        assert not screen "say"
        click id "combat_back"
        assert eval combat_turn == 1 and combat_hp == 60 and combat_arm_hp == 8
        click id "combat_attack"
        click id "combat_normal"
        click id "combat_body"
        advance until id "combat_attack"
        assert eval combat_turn == 2 and combat_hp == 53
        click id "combat_attack"
        click id "combat_normal"
        click id "combat_arm"
        advance until id "combat_warning"
        assert not screen "say"
        assert id "combat_guard"
        assert eval renpy.get_widget("dungeon_battle_controls", "combat_guard").is_sensitive()
        click id "combat_attack"
        click id "combat_normal"
        assert id "combat_warning"
        click id "combat_arm"
        advance until id "combat_attack"
        assert eval combat_turn == 4 and not combat_charging and combat_arm_hp == 0
        assert eval renpy.showing("starter_cave_guardian arm_broken")
        assert id "combat_feedback"
        click id "combat_attack"
        click id "combat_normal"
        assert not id "combat_arm"
        exit

testcase combat_controls_touch:
    if eval renpy.variant("touch"):
        run Language(None)
        run Start("combat_controls_smoke_start")
        advance until id "combat_attack"
        assert not screen "say"
        click id "combat_attack"
        click id "combat_normal"
        move id "combat_body"
        run Function(renpy.test.testmouse.press_mouse, 1)
        pause 0.6
        assert id "combat_tooltip"
        run Function(renpy.test.testmouse.release_mouse, 1)
        pause 0.1
        assert id "combat_tooltip"
        assert eval combat_turn == 1 and combat_hp == 60
        click pos (1280, 750)
        assert not id "combat_tooltip"
        move id "combat_body"
        run Function(renpy.test.testmouse.press_mouse, 1)
        pause 0.6
        assert id "combat_tooltip"
        run Function(renpy.test.testmouse.release_mouse, 1)
        pause 0.1
        assert id "combat_tooltip"
        click id "combat_body"
        advance until id "combat_attack"
        assert not id "combat_tooltip"
        assert eval combat_turn == 2 and combat_hp == 53
        click id "combat_attack"
        click id "combat_normal"
        move id "combat_body"
        run Function(renpy.test.testmouse.press_mouse, 1)
        move pos (1280, 750)
        move id "combat_body"
        run Function(renpy.test.testmouse.release_mouse, 1)
        pause 0.1
        assert not id "combat_tooltip"
        assert eval combat_turn == 2 and combat_hp == 53
        click id "combat_body"
        advance until id "combat_warning"
        assert eval combat_turn == 3 and combat_hp == 49
        assert not screen "say"
        click id "combat_guard"
        if eval stone_guardian_heavy_attack_available:
            pause until eval renpy.showing("starter_cave_guardian heavy_attack")
        advance until id "combat_attack"
        assert eval combat_turn == 4 and not combat_charging
        assert eval renpy.showing("starter_cave_guardian neutral")
        move id "combat_attack"
        run Function(renpy.test.testmouse.press_mouse, 1)
        pause 0.6
        assert id "combat_tooltip"
        move pos (1280, 750)
        run Function(renpy.test.testmouse.release_mouse, 1)
        assert not id "combat_tooltip"
        assert eval combat_turn == 4 and combat_hp == 49
        assert not id "combat_body"
        exit
