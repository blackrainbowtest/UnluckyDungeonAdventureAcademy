testcase travel_bags_rolls:
    python:
        for key, spec in travel_bags.items():
            assert renpy.loadable(item_database[key]["icons"]["small"]), key
            stock = academy_shop_buy_stock if power_rank(key)<2 else expedition_shop_buy_stock
            assert key in dict(stock), key
            for quality in (0,50,100):
                for seed in range(4):
                    pack = power_generate(key,"grant",quality=quality,seed=seed)
                    assert pack and pack["stats"]["slots"]==bag_capacity_bonus(key), key
                    assert pack["negative_stats"]==spec["bag_penalty"], key
                    for stat, amount in spec["bag_bonus"].items():
                        assert pack["stats"][stat]==amount, key
                    assert not set(pack["stats"]).intersection(pack["negative_stats"]), key
