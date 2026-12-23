label contact_delivery_start:
    $ nyra_meet_character("director")
    $ inventory_add("spiced_pear", 2)
    call screen nyra_character_sheet(initial_tab="contacts")
    return

testcase contact_delivery:
    run Language(None)
    run Start("contact_delivery_start")
    assert not id "nyra_contact_liriel"
    click id "nyra_contact_director"
    click id "contact_send_food"
    click id "character_food_spiced_pear"
    click id "player_panel_close"
    assert eval inventory_count("spiced_pear") == 2 and character_can_act("director", "gift")
    click id "contact_send_food"
    click id "character_food_spiced_pear"
    click id "character_food_confirm"
    assert id "gift_reply_close"
    assert eval character_friendship("director") == 6 and inventory_count("spiced_pear") == 1
    assert eval character_known_food_affinity("director", "spiced_pear") == "liked"
    click id "gift_reply_close"
    assert eval not character_can_act("director", "gift")
    run Function(character_send_food, "director", "spiced_pear")
    assert eval inventory_count("spiced_pear") == 1
    exit

label alchemy_controls_start:
    $ inventory_add("slime_gel")
    $ inventory_add("peppermint")
    call screen academy_alchemy_bench
    return

testcase alchemy_controls:
    run Language(None)
    run Start("alchemy_controls_start")
    assert id "alchemy_brew_health_potion"
    click id "alchemy_brew_health_potion"
    assert screen "alchemy_drawing"
    drag pos (820, 330) to pos (1240, 750)
    assert id "alchemy_retry"
    assert eval inventory_has("slime_gel")
    click id "alchemy_clear"
    drag pos (820, 330) to pos (1184, 960)
    click pos (456, 960)
    assert eval not inventory_has("health_potion")
    click pos (820, 330)
    assert not screen "alchemy_drawing"
    assert eval inventory_count("health_potion") == 1 and not inventory_has("slime_gel")
    exit

testcase alchemy_other_symbols:
    run Language(None)
    run Start("alchemy_controls_start")
    run Function(inventory_add, "mana_dust")
    click id "alchemy_brew_mana_potion"
    click pos (820, 1170)
    click id "alchemy_back"
    assert eval inventory_has("mana_dust") and inventory_has("peppermint")
    click id "alchemy_brew_mana_potion"
    drag pos (820, 1170) to pos (820, 330)
    drag pos (820, 330) to pos (1184, 540)
    drag pos (1184, 540) to pos (820, 330)
    drag pos (820, 330) to pos (456, 540)
    assert eval inventory_has("mana_potion") and not inventory_has("mana_dust")
    run Function(inventory_add, "honey")
    run Function(inventory_add, "lemon")
    run Function(inventory_add, "root_fiber")
    click id "alchemy_brew_energy_drink"
    click pos (610, 1114)
    click pos (1240, 750)
    click pos (400, 750)
    click pos (1030, 386)
    assert eval inventory_has("energy_drink") and not inventory_has("root_fiber")
    exit
