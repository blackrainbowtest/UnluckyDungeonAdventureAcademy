init python:
    def dialogue_skip_test_position(screen_name):
        return renpy.get_widget(screen_name, "dialogue_skip_position").get_placement()[:6]

label dialogue_skip_smoke_start:
    $ quick_menu = True
    $ player["name"] = "Найра"
    nyra "Проверка реплики Найры."
    momo "Проверка реплики Момо."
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
    assert id "dialogue_quick_back"
    assert id "dialogue_quick_save"
    assert id "dialogue_quick_quick_save"
    assert not id "dialogue_quick_history"
    assert not id "dialogue_quick_auto"
    assert not id "dialogue_quick_quick_load"
    assert not id "dialogue_quick_options"
    click id "dialogue_quick_quick_save"
    assert eval renpy.can_load("quick-1")
    click id "dialogue_quick_save"
    assert screen "save"
    click "История"
    assert screen "history"
    click "Настройки"
    assert id "preferences_auto_forward"
    keysym "K_ESCAPE"
    assert screen "say"
    advance
    assert eval dialogue_skip_test_position("say") == renpy.session["dialogue_skip_test_placement"]
    advance until eval renpy.get_widget("quick_menu", "dialogue_quick_skip") is not None
    assert eval dialogue_skip_test_position("quick_menu") == renpy.session["dialogue_skip_test_placement"]
    exit
label redesign_choice_smoke_start:
    $ hud_collapsed = True
    show screen hud(story_mode=True)
    scene training_dungeon_bg
    show momo happy at partner_position
    $ squad_battle = SquadCombat("slime", None, 1, None, ())
    show screen squad_battle_scene(squad_battle)
    momo "Проверка реплики Момо."
    $ redesign_long_option = ("I'd like to double-check the map and talk to everyone before we leave the academy for the lower caves. " * 4 if _preferences.language == "english" else "Я хочу свериться с картой и поговорить со всеми, прежде чем мы уйдём из академии в нижние пещеры. " * 4)
    menu:
        "[redesign_long_option]":
            $ redesign_choice_result = "first"
        "Остаться":
            $ redesign_choice_result = "second"
        "Спросить":
            $ redesign_choice_result = "third"
        "Продолжить":
            $ redesign_choice_result = "fourth"
        "Вернуться":
            $ redesign_choice_result = "last"
    $ squad_battle.actor = "nyra"
    call screen squad_battle_controls(squad_battle)
    hide screen squad_battle_scene
    $ squad_battle = None
    jump academy_location

testcase redesign_choice_modes_smoke:
    run Language("english")
    run Start("redesign_choice_smoke_start")
    assert screen "say"
    assert not id "hud_inventory"
    assert not id "combat_turn_order"
    advance until screen "choice"
    assert id "choice_scroll"
    assert not id "hud_inventory"
    assert not id "combat_turn_order"
    assert eval renpy.translate_string("Выбери ответ") == "Choose a response"
    scroll pos (450, 430) amount 9
    click id "choice_option_4"
    pause until id "squad_menu_attack"
    assert eval redesign_choice_result == "last" and hud_collapsed
    assert not id "hud_inventory"
    click id "squad_menu_defense"
    click id "squad_action_retreat"
    click id "squad_confirm"
    advance until eval squad_battle is None
    assert eval hud_collapsed
    assert not id "hud_inventory"
    exit

label dialogue_skip_unread_start:
    $ quick_menu = True
    "Начало проверки пропуска."
    "Вторая реплика проверки пропуска."
    "Третья реплика проверки пропуска."
    menu:
        "Остановиться у выбора":
            return

testcase dialogue_skip_unread:
    run Language(None)
    run Preference("skip", "seen")
    run Preference("after choices", "stop")
    run Start("dialogue_skip_unread_start")
    pause until id "dialogue_quick_skip"
    if eval Skip().get_sensitive():
        # При повторном запуске Ren’Py уже помнит прочитанные реплики.
        run Preference("skip", "all")
        click id "dialogue_quick_skip"
    else:
        click id "dialogue_quick_skip"
        assert screen "confirm"
        click "Нет"
        assert screen "say"
        assert eval not preferences.skip_unseen
        click id "dialogue_quick_skip"
        click "Да"
    pause until screen "choice" timeout 10
    assert eval preferences.skip_unseen and not renpy.is_skipping()
    run Preference("skip", "seen")
    exit
