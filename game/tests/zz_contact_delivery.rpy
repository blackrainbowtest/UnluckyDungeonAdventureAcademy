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

label alchemy_controls_start:
    $ inventory["gold"] = 100
    $ inventory_add("slime_gel")
    $ inventory_add("peppermint")
    $ market_refresh("morvel")
    call screen morvel_store
    call screen academy_alchemy_bench
    return

testcase alchemy_controls:
    run Language(None)
    run Start("alchemy_controls_start")
    click id "morvel_tool_mortar"
    click id "morvel_tool_cauldron"
    assert eval inventory["gold"] == 86 and not alchemy_missing_tools("health_potion")
    click id "player_panel_close"
    assert id "alchemy_recipe_mana_potion"
    assert not id "alchemy_recipe_energy_drink"
    click id "alchemy_fill"
    click id "alchemy_brew_health_potion"
    assert screen "alchemy_drawing"
    click pos (1240, 750)
    click pos (610, 1114)
    click pos (610, 386)
    assert eval not inventory_has("health_potion")
    click pos (1240, 750)
    click id "alchemy_confirm"
    assert not screen "alchemy_drawing"
    assert eval inventory_count("health_potion") == 1 and not inventory_has("slime_gel")

label workshop_lessons_start:
    $ inventory["gold"] = 200
    $ academy_completed_subjects = ("alchemy",)
    call screen master_lessons(False)
    call screen master_lessons(True)
    $ market_refresh("morvel")
    call screen morvel_store
    return

testcase workshop_lessons:
    run Language(None)
    run Start("workshop_lessons_start")
    click id "master_recipe_gear_leather_helm"
    click id "master_recipe_gear_padded_shoulders"
    run Function(study_recipe,"gear_grip_gloves",False)
    assert eval len(forge_known)==2 and inventory["gold"]==188 and not master_remaining(False)
    click id "player_panel_close"
    click id "master_group_uncommon"
    click id "master_recipe_tonic_spd"
    assert eval alchemy_known("tonic_spd") and master_remaining(True)==1 and inventory["gold"]==176
    click id "player_panel_close"
    click id "morvel_materials"
    click id "morvel_buy_slime_gel"
    assert eval inventory_has("slime_gel") and inventory["gold"] < 176

label morvel_scene_start:
    $ day_01_completed = True
    $ world_state["current_location"] = "academy_alchemy"
    jump academy_location

testcase morvel_scene:
    run Language(None)
    run Start("morvel_scene_start")
    assert id "morvel_recipes"
    assert id "morvel_supply"
    assert id "academy_use_alchemy"
    click id "morvel_visit"
    advance until screen "choice"
    click "Спросить о проклятиях"
    advance until id "morvel_visit"
    assert eval nyra_character_has_met("morvel") and character_friendship("morvel")>0
    click id "morvel_recipes"
    assert id "master_recipe_health_potion"
    click id "player_panel_close"
    click id "academy_use_alchemy"
    click "Эксперимент"
    assert not id "forge_repair_tab"
