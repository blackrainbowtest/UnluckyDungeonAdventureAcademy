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
    assert eval inventory_count("health_potion") == 1 and not inventory_has("slime_gel")
    exit
