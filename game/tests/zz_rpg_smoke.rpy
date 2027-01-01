init python:
    def rpg_generation_check():
        for key in nyra_equipment_items:
            for level, quality in ((1,0),(5,55),(50,100)):
                data = power_generate(key,"quest",level,quality,seed=101)
                assert data and data == power_generate(key,"quest",level,quality,seed=101), (key,level)
                stats = data["stats"]
                assert not set(stats).intersection(data["negative_stats"])
                spent = sum(power_cost(k,v) for k,v in stats.items())
                spent += sum(e["cost"] for e in data["effects"])+data["reserved_set_pp"]
                assert spent==data["spent_pp"] and spent<=data["base_pp"]*1.26
                assert 0 < data["durability_current"] <= data["durability_max"]
        assert power_generate("gear_quiet_prayer","shop") is None
        return True

    def rpg_tonic_check():
        assert len(tonic_items)==72
        assert len({tuple(sorted(v)) for v in alchemy_recipes.values()})==len(alchemy_recipes)
        for key in alchemy_recipes:
            points = [(600-y,100+x) for x,y in alchemy_reference(key)]
            shape = alchemy_shape(key,points)
            assert shape and shape[0]>=95, key
        assert alchemy_shape("tonic_spd",[(0,0),(200,0),(300,0)]) is None
        arrow = alchemy_edges((6,0,2,0,10))
        square = alchemy_edges((0,3,6,9,0))
        assert not alchemy_analyze("mana_potion",square)[0]
        simple = alchemy_properties("mana_potion",*alchemy_analyze("mana_potion",arrow)[0])
        mixed, signs = alchemy_analyze("mana_potion",list(square)+list(arrow)+list(arrow))
        assert signs == ("mana_potion","rose")
        assert mixed == alchemy_analyze("mana_potion",arrow|square)[0]
        traits = alchemy_properties("mana_potion",*mixed)
        assert traits[0]>simple[0] and 0<traits[3]<mana_potion_healing and traits[4]==0
        assert alchemy_extras((100,0,1))==(0,0)
        assert alchemy_node((500,500)) is None
        assert alchemy_analyze("mana_potion",alchemy_edges((6,0,2,0,11)))[0][0]==75
        key = "tonic_spd"
        alchemy_learn(key)
        for k,n in alchemy_recipes[key]:
            assert inventory_add(k,n)
        assert not alchemy_brew(key,shape=(100,0))
        alchemy_owned_tools.update({k:True for k in alchemy_required_tools(key)})
        assert alchemy_brew(key,shape=(100,0))
        battle = SquadCombat("slime",None,1,None,(),roster=())
        battle.actor = "nyra"
        hero = battle.units["nyra"]
        speed = battle.effective_speed(hero)
        assert battle.ally_turn(key,"nyra")
        assert battle.effective_speed(hero)>speed and not inventory_has(key)
        for i in range(3):
            battle.advance(hero,"guard")
        assert battle.effective_speed(hero)==speed
        tonic_apply(hero,"tonic_fire_resistance",(100,0,0))
        assert battle.receive_hit(battle.units["enemy_0"],hero,20,"fire")==11

    def rpg_market_check():
        inventory["gold"] = 10000
        market_refresh_all()
        alchemy_learn("tonic_spd")
        quote = market_alchemy_quote("tonic_spd")
        assert len(quote)==2 and all(n==1 for k,left,p,n in quote), quote
        for k,left,p,n in quote:
            assert p==math.ceil(market_supply(k,("morvel","academy","forge","expedition"))["price"]*105/100.)
        market_alchemy_buy("tonic_spd",quote)
        market_alchemy_buy("tonic_spd",quote)
        assert inventory["gold"]==10000-sum(p for k,left,p,n in quote), quote
        assert not market_alchemy_quote("tonic_spd")

    def rpg_forge_purchase_check():
        inventory["gold"] = 10000
        market_refresh_all()
        for item in forge_recipes:
            order, missing, cost = forge_missing_purchase(item, False, 0)
            if order and cost and not missing:
                break
        else:
            raise AssertionError("No stocked forge recipe")
        bench = dict(item=item, serial=None, fuel=0)
        before = {k: inventory_count(k) for k in order}
        forge_purchase_missing(bench, (order, cost))
        forge_purchase_missing(bench, (order, cost))
        assert inventory["gold"] == 10000-cost
        assert all(inventory_count(k)==before[k]+n for k,n in order.items())

    def rpg_bonus_check():
        key = "academy_slime_order"
        quest_accept(key)
        run = quest_current(key)
        assert run and len(run["rewards"]["bonus"])==2
        quest_event("kill","slime",2)
        assert run["bonus_counts"]=={0:2} and quest_status(key)!="ready"
        assert inventory_add("slime",academy_order_slime)
        assert quest_status(key)=="ready", (run,inventory,quest_progress(key,0))
        quest_claim(key)
        assert quest_completed(key) and inventory_count("tonic_spd")==1
        gold = inventory["gold"]
        quest_claim(key)
        assert inventory_count("tonic_spd")==1 and inventory["gold"]==gold

    def rpg_reaction_check():
        assert inventory_add("gear_iron_sword")
        equipment_set("main_hand",equipment_serial)
        data = gear_instances[equipment_serial]
        data["effects"] = [dict(power_effects[k],chance=1.) for k in
                           ("resurrection","counter","shield","extra_attack","extra_turn","freeze","bleed")]
        battle = SquadCombat("cave_bat",None,1,None,(),roster=())
        battle.actor = "nyra"
        hero,enemy = battle.units["nyra"],battle.units["enemy_0"]
        hp = enemy["hp"]
        gear_on_hit(battle,hero,enemy)
        assert enemy["hp"]==hp-8 and {"freeze","bleed"}<=set(enemy["effects"])
        assert hero["barrier"]==12 and hero["extra_pending"]
        battle.end_ally_turn(hero)
        battle.update_actor()
        assert battle.actor=="nyra" and battle.bonus_active
        battle.receive_hit(enemy,hero,500,"physical")
        assert hero["revived"] and hero["hp"]>0 and enemy["hp"]==hp-16
        battle.change(hero,"hp",-500)
        assert hero["hp"]==0 and battle.result()=="defeated"

init python:
    def rpg_player_potions_check():
        player.update(max_hp=100, max_mp=100)
        for item, stat, other, use, healing in (
            ("health_potion", "hp", "mp", health_potion_use, health_potion_healing),
            ("mana_potion", "mp", "hp", mana_potion_use, mana_potion_healing),
        ):
            player[stat], player[other] = 100, 0
            traits = (75, 2, 1, 5, 7)
            assert inventory_add(item, potion=traits)
            count = inventory_count(item)
            assert not use()
            player[stat] = 10
            assert not use(-1)
            assert inventory_count(item) == count
            slots = inventory["slots"]["resources"]
            index = next(i for i, stack in enumerate(slots) if stack and stack[0] == item and stack[2:] == (traits,))
            assert use(index)
            assert inventory_count(item) == count - 1
            assert player[stat] == 10 + healing * 75 // 100 + 4 + (5 if stat == "hp" else 7)
            assert player[other] == 3 + (5 if other == "hp" else 7)
        change_player_hp(-200)
        change_player_mp(200)
        assert player["hp"] == 0 and player["mp"] == 100

testcase rpg_player_potions:
    run Function(rpg_player_potions_check)

testcase rpg_generation:
    assert eval rpg_generation_check()

testcase rpg_tonics:
    run Function(rpg_tonic_check)

testcase rpg_market:
    run Function(rpg_market_check)

testcase rpg_forge_purchase:
    run Function(rpg_forge_purchase_check)

testcase rpg_bonus:
    run Function(rpg_bonus_check)

testcase rpg_reactions:
    run Function(rpg_reaction_check)

testcase rpg_start:
    run Start("start")
    pause until id "creation_tutorial_begin"
    assert eval generated_equipment_save and all(k in market_stock for k in ("academy","expedition","forge"))
