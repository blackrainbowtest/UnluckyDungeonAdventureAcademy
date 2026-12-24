label satiety_smoke_start:
    $ generated_equipment_save = True
    $ day_01_completed = True
    $ squad_members = ("momo", None, None, None)
    $ inventory_add("bread", 2)
    $ inventory_add("hunter_pita", 2)
    jump academy_location

testcase satiety_smoke:
    run Language(None)
    run Start("satiety_smoke_start")
    advance until id "hud_satiety"
    assert eval satiety_value() == 100 and player_stat_value("atk") == player["stats"]["atk"] + 2
    run Function(satiety_change, "nyra", -50)
    assert eval food_satiety_points("bread") < food_satiety_points("hunter_pita")
    click id "hud_inventory"
    click id "nyra_sheet_tab_squad"
    click id "squad_roster_1"
    click id "squad_feed_member"
    click id "squad_feed_bread"
    assert eval satiety_value("momo") == 62 and satiety_value() == 50 and not daily_food_bonuses
    click id "squad_feed_hunter_pita"
    assert eval satiety_value("momo") == 110 and satiety_bonus("momo", "spd") == 2 and satiety_bonus("momo", "matk") == 0
    click id "squad_feed_close"
    click id "player_panel_close"
    run Function(inventory_consume_food, "hunter_pita")
    assert eval satiety_value() == 98 and satiety_bonus("nyra", "atk") == 0
    run Function(inventory_consume_food, "bread")
    assert eval satiety_value() == 110 and satiety_bonus("nyra", "atk") == 2
    run Function(satiety_change, "nyra", 100)
    assert eval satiety_value() == 125 and satiety_bonus("nyra", "atk") == 4
    run Function(renpy.save, "satiety-smoke")
    run Function(calendar_start_day, 2, 1)
    assert eval satiety_value() == 75 and satiety_value("momo") == 60
    run Function(_clear_notifications)
    run Function(calendar_start_day, 4, 1)
    assert eval satiety_value() == 0 and satiety_value("momo") == 0
    assert id "hunger_toast"
    run Function(renpy.load, "satiety-smoke")
    advance until id "hud_satiety"
    assert eval satiety_value() == 125 and satiety_value("momo") == 110
    run Function(calendar_set_hour, 12)
    run SetVariable("training_run", {})
    run Function(calendar_start_day, 2, 1)
    assert eval satiety_value() == 65 and satiety_value("momo") == 50
    run Language("english")
    assert eval renpy.translate_string(_("Сытость: {value}%")) == "Fullness: {value}%"

label satiety_rollback_start:
    $ inventory_add("bread")
    menu:
        "Съесть хлеб":
            $ inventory_consume_food("bread")
    "Найра съела хлеб."
    return

testcase satiety_rollback_smoke:
    run Language(None)
    run Start("satiety_rollback_start")
    advance until screen "choice"
    click "Съесть хлеб"
    advance until screen "say"
    assert eval satiety_value() == 112 and not inventory_has("bread")
    keysym "K_PAGEUP"
    pause until screen "choice"
    assert eval satiety_value() == 100 and inventory_has("bread")
