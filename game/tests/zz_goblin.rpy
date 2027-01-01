label goblin_test_start:
    $ market_refresh_all()
    $ inventory["gold"] = 9
    $ market_stock["academy"]["rows"]["pickaxe"]["price"] = 10
    $ before_stock = market_stock["academy"]["rows"]["pickaxe"]["left"]
    $ offer_test = goblin_offer("academy",10)
    $ assert offer_test[1]==8 and not goblin_offer("forge",10)
    $ inventory["gold"] = 7
    $ market_buy("academy","pickaxe",10,offer_test)
    $ assert inventory["gold"]==7 and not inventory_count("pickaxe") and goblin_deal_day==-1
    $ inventory["gold"] = 9
    $ saved_slots = inventory["slots"]["resources"]
    $ inventory["slots"]["resources"] = [("bread",1)] * inventory_capacity("resources")
    $ market_buy("academy","pickaxe",10,offer_test)
    $ inventory["slots"]["resources"] = saved_slots
    $ assert inventory["gold"]==9 and goblin_deal_day==-1 and market_stock["academy"]["rows"]["pickaxe"]["left"]==before_stock
    call screen academy_shop
    return

testcase goblin_deal:
    run Start("goblin_test_start")
    pause until id "academy_shop_category_tool" timeout 20
    click id "academy_shop_category_tool"
    click id "academy_shop_buy_pickaxe"
    click id "merchant_haggle"
    click id "merchant_back"
    assert eval inventory["gold"]==9 and goblin_deal_day==-1
    click id "academy_shop_buy_pickaxe"
    click id "merchant_haggle"
    click id "merchant_accept"
    assert eval inventory["gold"]==1 and inventory_count("pickaxe")==1
    assert eval market_stock["academy"]["rows"]["pickaxe"]["left"]==before_stock-1 and not goblin_offer("expedition",10)
    click id "academy_shop_buy_pickaxe"
    click id "merchant_haggle"
    click id "merchant_sell"
    pause until id "academy_shop_sell_pickaxe" timeout 15
    assert id "academy_shop_sell_pickaxe"
    click id "academy_shop_sell_pickaxe"
    assert eval not inventory_count("pickaxe") and inventory["gold"]>1
    run SetDict(game_calendar,"day",game_calendar["day"]+1)
    assert eval goblin_offer("expedition",100) is not None
