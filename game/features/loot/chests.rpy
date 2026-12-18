define chest_loot_profiles = {
    "guardian_chest": {
        # Price per ordinary item and total value of ordinary loot, in gold.
        "unit_price": (4, 12),
        "item_budget": (8, 48),
        "items": {
            # Chance in percent, inclusive quantity range, fallback value for items the shop does not sell.
            "mana_potion": {"chance": 65, "quantity": (1, 2)},
            "health_potion": {"chance": 45, "quantity": (1, 2)},
            "lockpick": {"chance": 45, "quantity": (1, 4)},
            "copper_ore": {"chance": 70, "quantity": (1, 5), "value": 4},
            "tin_ore": {"chance": 35, "quantity": (1, 3), "value": 5},
            "energy_drink": {"chance": 10, "quantity": (1, 1)},
        },
    },
    "common_cave_chest": {
        "unit_price": (2, 5),
        "item_budget": (0, 5),
        "gold_range": (1, 3),
        "items": {
            "bread": {"chance": 45, "quantity": (1, 2)},
            "lockpick": {"chance": 25, "quantity": (1, 1)},
        },
    },
}

# Dungeon difficulty starts at 1. Common items count toward the ordinary budget.
define chest_bonus_drop_rules = {
    "common": {"min_difficulty": 1, "max_chance": 100, "outside_budget": False},
    "uncommon": {"min_difficulty": 1, "max_chance": 20},
    "rare": {"min_difficulty": 2, "max_chance": 10},
    "epic": {"min_difficulty": 3, "max_chance": 5},
    "legendary": {"min_difficulty": 4, "max_chance": 2},
}
