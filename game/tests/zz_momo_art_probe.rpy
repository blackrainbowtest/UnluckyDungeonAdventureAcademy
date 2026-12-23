label momo_art_probe_start:
    scene forest_bus_interior
    call forest_bus_with_momo(False)
    return

testcase momo_art_probe:
    run Language(None)
    run Start("momo_art_probe_start")
    pause until id "what"
    assert eval renpy.get_attributes("day01_momo_sprite") == ("showing_compass",)
    assert eval renpy.get_screen_variable("momo_portrait", "say")
    assert eval isinstance(momo_dialogue_portrait(), Transform)
    run Function(renpy.screenshot, __import__("os").path.join(__import__("os").environ["TEMP"], "udaa-momo-dialogue.png"))
    exit
