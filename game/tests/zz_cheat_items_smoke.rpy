testcase cheat_items_smoke:
    run Language(None)
    run Start("equipment_smoke_start")
    run SetVariable("tester_enabled", True)
    run Show("academy_cheat_menu")
    click id "cheat_items_page"
    assert id "cheat_item_search_input"
    click id "cheat_item_search"
    type "gear_iron_sword"
    assert not id "cheat_select_item_gear_light_rapier"
    click id "cheat_select_item_gear_iron_sword"
    click id "cheat_item_amount"
    keysym "K_BACKSPACE"
    type "3"
    click id "cheat_grant_item"
    assert eval inventory_count("gear_iron_sword") == 5 and equipment_durability(equipment_stack(7)) == equipment_max_durability(equipment_stack(7))
    run Function(renpy.set_screen_variable, "item_search", "кирка", screen="academy_cheat_menu")
    click id "cheat_select_item_pickaxe"
    run Function(renpy.set_screen_variable, "item_amount", "1", screen="academy_cheat_menu")
    click id "cheat_grant_item"
    assert eval inventory_count("pickaxe") == 1 and any(stack == ("pickaxe", 1, 8) for stack in inventory["slots"]["resources"])
    click id "cheat_general_page"
    assert id "cheat_add_gold"
    click id "cheat_unlock_contacts"
    assert eval all(nyra_character_has_met(npc_id) for npc_id in character_profiles)
    assert eval character_friendship("momo") == 40 and character_friendship("aurelia") == 15
    click id "cheat_raise_contacts"
    assert eval character_friendship("momo") == 50 and character_friendship("aurelia") == 25
    run SetDict(player_contacts["aurelia"], "friendship", 97)
    click id "cheat_raise_contacts"
    assert eval character_friendship("momo") == 60 and character_friendship("aurelia") == 100 and "momo" in squad_recruits()
    click id "cheat_items_page"
    run Function(renpy.set_screen_variable, "item_search", "бронзовое кольцо", screen="academy_cheat_menu")
    click id "cheat_select_item_gear_bronze_ring"
    click id "cheat_grant_item"
    assert eval forge_available_base("gear_bronze_ring") == equipment_serial
    click id "cheat_close"
    assert id "hud_inventory"
