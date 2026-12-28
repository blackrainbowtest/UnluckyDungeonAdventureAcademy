init python:
    def dungeon_reveal_capture(name):
        folder = "udaa-dungeon-reveal-touch" if renpy.variant("touch") else "udaa-dungeon-reveal"
        renpy.take_screenshot()
        renpy.screenshot(renpy.config.basedir + "/game/saves/" + folder + "/" + name + ".png")

label dungeon_reveal_smoke_start:
    $ day_01_completed = True
    $ player["name"] = "Найра"
    $ player["stats"]["atk"] = 100
    $ player["stats"]["matk"] = 100
    $ world_state["current_location"] = "training_grounds"
    $ training_permit = True
    $ training_navigation_taught = True
    $ dungeon_combat_taught = True
    $ calendar_start_day(3, 1)
    $ calendar_set_hour(11)
    jump academy_location

testcase dungeon_reveal_smoke:
    run Language(None)
    run Start("dungeon_reveal_smoke_start")
    run Function(quest_accept, "test_slimes")
    click id "academy_wait_until_noon"
    pause until id "training_entry"
    assert eval game_calendar["hour"] == 12
    click id "training_entry"
    click "Войти"
    assert not id "dungeon_room_enemy"
    click id "training_map_open"
    assert id "training_map_current_entrance"
    click id "floor_close"
    click id "training_move_forward"
    assert id "dungeon_room_enemy"
    assert eval training_room_enemy("slime_hall") == "slime"
    run Function(dungeon_reveal_capture, "slime")
    click id "training_room_encounter"
    advance until screen "choice"
    assert not id "dungeon_room_enemy"
    assert eval renpy.showing("training_slime_sprite")
    click "Сразиться"
    click id "squad_menu_attack"
    click id "squad_action_normal"
    click id "squad_confirm"
    advance until id "training_move_forward" timeout 18
    assert eval quest_status("test_slimes") == "ready"
    assert not id "dungeon_room_enemy"
    click id "training_move_forward"
    assert id "dungeon_room_enemy"
    assert eval training_room_enemy("fork") == "beetle"
    click id "training_move_back"
    assert not id "dungeon_room_enemy"
    click id "training_move_back"
    click id "training_room_exit"
    click id "expedition_accept"
    advance until id "starter_cave_entry"

    click id "starter_cave_entry"
    click "Обычная · 4 комн."
    assert not id "dungeon_room_enemy"
    click id "starter_cave_forward"
    assert id "dungeon_room_enemy"
    assert eval starter_cave_room_enemy("ore_corridor") == "cave_bat"
    run Function(dungeon_reveal_capture, "bat")
    click id "starter_cave_fight"
    assert eval squad_battle_sprite(squad_battle, squad_battle.units["enemy_0"]) == "starter_cave_bat flying"
    assert eval squad_battle.units["nyra"]["hp"] > 0
    assert not screen "say"
    assert id "squad_menu_attack"
    assert not id "dungeon_room_enemy"
    click id "squad_menu_magic"
    click id "squad_action_spell"
    click id "squad_confirm"
    advance until screen "say" timeout 18
    assert eval squad_battle is None
    advance until id "starter_cave_inspect"
    assert not id "dungeon_room_enemy"
    click id "starter_cave_forward"
    assert eval starter_cave_state["room"]=="inner_passage"
    run Function(lockpicking_unlock,starter_cave_state["locks"],"guardian_hall")
    assert not id "dungeon_room_enemy"
    click id ("starter_cave_"+starter_cave_opposite[starter_cave_current_rooms()["guardian_hall"]["retreat"]])
    click id "boss_enter"
    advance until id "dungeon_room_enemy"
    assert eval starter_cave_room_enemy("guardian_hall") == "stone_guardian"
    run Function(dungeon_reveal_capture, "guardian")
    click id "starter_cave_fight"
    click id "squad_menu_magic"
    click id "squad_action_spell"
    click id "squad_confirm"
    advance until id "starter_cave_completed" timeout 18
    assert not id "dungeon_room_enemy"
    click id ("starter_cave_"+starter_cave_current_rooms()["guardian_hall"]["retreat"])
    assert not id "dungeon_room_enemy"
    click id ("starter_cave_"+starter_cave_opposite[starter_cave_current_rooms()["guardian_hall"]["retreat"]])
    assert not id "dungeon_room_enemy"
