init python:
    def awakening_check():
        for key in forge_recipes:
            if not power_rank(key):
                continue
            data = power_generate(key,"craft",1,100,seed=15,context={"awakening":True})
            assert data and data["aw_slots"]==power_counts[power_rank(key)][3], key
            for i in range(data["aw_slots"]):
                cards = aw_draw(data)
                assert len(cards)==4 and cards[0]["tier"]>=1,key
                assert not {e["effect_id"] for e in cards}.intersection(e["effect_id"] for e in data["effects"])
                data["effects"].append(cards[0])
            assert data["spent_pp"]==sum(power_cost(k,v) for k,v in data["stats"].items())+sum(e["cost"] for e in data["effects"])+data["reserved_set_pp"]
        data = power_generate("gear_dragonstar","craft",1,100,context={"awakening":True})
        assert len(aw_draw(data,"vishap"))==4 and aw_draw(data,"vishap")[0]["effect_id"]=="dragon_fire"
        assert inventory_add("gear_dragonstar",instance=data)
        serial = equipment_serial
        data = gear_instances[serial]
        data["effects"].append(aw_draw(data,"ember_lizard")[0])
        assert inventory_add("awakening_dust",1)
        inventory["gold"] = 250
        assert aw_pay(serial,0) and not aw_pay(serial,0) and aw_price(data)==(500,2)
        equipment_set("main_hand",serial)
        assert not aw_available(equipment_stack(serial))
        battle = SquadCombat("slime",None,1,None,(),roster=())
        actor,target = battle.living("ally")[0],battle.living("enemy")[0]
        target["max_hp"] = target["hp"] = 100
        data["effects"][0]["chance"] = 1.
        target["effects"]["poison"] = 2
        gear_on_hit(battle,actor,target)
        assert target["hp"]==90 and "poison" not in target["effects"] and "burn" not in target["effects"]
        for status,damage in ((("wet","shock"),6),(("web","burn"),8),(("freeze",),12)):
            target["effects"] = dict.fromkeys(status,1)
            before = target["hp"]
            aw_combo(battle,actor,target,"heavy")
            assert target["hp"]==before-damage and not target["effects"]
        equipment_set("main_hand",None)
        aw_scrap(serial)
        assert inventory_count("awakening_dust")==5 and not equipment_stack(serial)

testcase awakening_smoke:
    run Function(awakening_check)

label awakening_ui_flow:
    $ forge_job = ForgeSession("gear_bronze_sword",None,None,50,1)
    $ forge_job.level = 1
    $ forge_job.automatic = False
    $ forge_job.stages = [(craft_stage(100),1)]
    $ inventory_add("essence_ember_lizard")
    call screen aw_essence(forge_job.item_id)
    $ forge_job.essence = _return
    call aw_forge(forge_job)
    $ forge_resolve(forge_job)
    call screen aw_workshop
    return

testcase awakening_ui:
    run Start("awakening_ui_flow")
    click id "aw_essence_ember_lizard"
    click id "aw_reroll"
    click id "aw_pick_0"
    advance until screen "aw_workshop" timeout 12
    assert eval craft_result["effects"][0]["effect_id"]=="burn" and not inventory_count("essence_ember_lizard")

label aw_cancel_flow:
    call aw_manage
    $ inventory_add("essence_ember_lizard")
    call screen aw_essence("gear_bronze_sword")
    $ assert _return is False
    $ cancel_data = power_generate("gear_bronze_sword","craft",1,80,context={"awakening":True})
    $ cancel_cards = aw_draw(cancel_data)
    call screen aw_cards(cancel_data,cancel_cards,old=cancel_cards[0])
    $ assert _return is False
    call screen forge_workshop
    return

testcase aw_cancel_flow:
    run Start("aw_cancel_flow")
    click id "player_panel_close"
    pause until screen "aw_essence"
    click id "player_panel_close"
    pause until screen "aw_cards"
    click id "aw_keep"
    pause until id "forge_repair_tab"

label aw_compare_flow:
    $ compare_data = power_generate("gear_dragonstar","craft",1,100,context={"awakening":True})
    $ compare_old = aw_card(compare_data,"burn",2)
    $ compare_data["effects"].append(compare_old)
    $ compare_data["reforges"] = 2
    $ compare_cards = aw_draw(compare_data)
    call screen aw_cards(compare_data, compare_cards, old=compare_old)
    $ assert _return is False
    call screen aw_cards(compare_data, compare_cards, old=compare_old)
    $ compare_choice = _return
    pause

testcase aw_compare_prices:
    run Start("aw_compare_flow")
    pause until id "aw_keep" timeout 15
    pause 1.3
    assert eval aw_price(compare_data, paid=True)==(500,2) and aw_price(compare_data)==(750,3)
    click id "aw_keep"
    pause until id "aw_pick_3"
    click id "aw_pick_3"
    assert eval compare_choice==compare_cards[3]
