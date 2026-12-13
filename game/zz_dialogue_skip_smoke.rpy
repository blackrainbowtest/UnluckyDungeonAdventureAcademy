init python:
    def dialogue_skip_test_position(screen_name):
        return renpy.get_widget(screen_name, "dialogue_skip_position").get_placement()[:6]

label dialogue_skip_smoke_start:
    $ quick_menu = True
    $ player["name"] = "Найра"
    nyra "Проверка реплики Найры."
    day01_momo "Проверка реплики Момо."
    "Проверка текста без говорящего."
    jump academy_location

testcase dialogue_skip_smoke:
    run Language(None)
    run Start("dialogue_skip_smoke_start")
    pause until eval renpy.get_widget("say", "dialogue_quick_skip") is not None
    run SetDict(renpy.session, "dialogue_skip_test_placement", dialogue_skip_test_position("say"))
    assert eval renpy.session["dialogue_skip_test_placement"] == ((1.0, 1.0, 1.0, 1.0, -96, -80) if renpy.variant("touch") else (1.0, 1.0, 1.0, 1.0, -56, -52))
    advance
    assert eval dialogue_skip_test_position("say") == renpy.session["dialogue_skip_test_placement"]
    advance
    assert eval dialogue_skip_test_position("say") == renpy.session["dialogue_skip_test_placement"]
    advance until eval renpy.get_widget("quick_menu", "dialogue_quick_skip") is not None
    assert eval dialogue_skip_test_position("quick_menu") == renpy.session["dialogue_skip_test_placement"]
    exit
