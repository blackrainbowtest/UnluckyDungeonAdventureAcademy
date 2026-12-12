init python:
    def chest_loot_generate(profile, boss_level, player_level, difficulty, lock_rarity, days_elapsed, rng=None):
        rng = renpy.random if rng is None else rng
        lock_rank = tuple(lockpicking_difficulties).index(lock_rarity) if lock_rarity else 0
        score = boss_level * 2 + player_level + difficulty * 3 + lock_rank * 2 + days_elapsed
        gold = rng.randint(*profile.get("gold_range", (score, score + 5)))
        min_budget, max_budget = profile["item_budget"]
        budget = min(max_budget, min_budget + score)
        min_price, max_price = profile["unit_price"]
        shop_prices = dict(academy_shop_buy_stock)
        regular = []
        bonus = {}

        for item_id, entry in profile["items"].items():
            rarity = item_database[item_id].get("rarity")
            low, high = entry["quantity"]
            rule = chest_bonus_drop_rules.get(rarity, {})
            required = max(rule.get("min_difficulty", 1), entry.get("min_difficulty", 1))
            chance = min(entry["chance"], rule.get("max_chance", 100))
            if difficulty < required or chance <= 0:
                continue
            if rule and rule.get("outside_budget", True):
                if rng.randrange(100) < chance:
                    bonus[item_id] = rng.randint(low, high)
                continue

            price = shop_prices.get(item_id, entry.get("value"))
            if price and min_price <= price <= max_price:
                regular.append((item_id, price, low, high, chance))

        rng.shuffle(regular)
        items = _chest_regular_items(regular, min_budget, budget, rng)
        items.update(bonus)
        return {"gold": gold, "items": items}

    def _chest_regular_items(entries, minimum, budget, rng):
        # Find reachable totals for the remaining items so each choice can still meet the budget.
        reachable = [set() for entry in entries] + [{0}]
        quantities = [None] * len(entries)
        for index in reversed(range(len(entries))):
            _, price, low, high, _ = entries[index]
            options = (0,) + tuple(range(low, min(high, budget // price) + 1))
            quantities[index] = options
            reachable[index] = {
                total + price * quantity
                for total in reachable[index + 1]
                for quantity in options
                if total + price * quantity <= budget
            }
        if not any(minimum <= total for total in reachable[0]):
            raise ValueError("Chest loot pool cannot meet its minimum item budget.")

        items = {}
        spent = 0
        for index, (item_id, price, _, _, chance) in enumerate(entries):
            valid = [
                quantity for quantity in quantities[index]
                if any(minimum <= spent + quantity * price + rest <= budget for rest in reachable[index + 1])
            ]
            if 0 in valid and (len(valid) == 1 or rng.randrange(100) >= chance):
                continue
            quantity = rng.choice([amount for amount in valid if amount])
            items[item_id] = quantity
            spent += price * quantity
        return items

    def chest_loot_take(contents):
        gold = contents["gold"]
        contents["gold"] = 0
        taken = {}
        for item_id, quantity in list(contents["items"].items()):
            delivered = dungeon_deliver_item(item_id, quantity)
            if delivered:
                taken[item_id] = delivered
            if delivered == quantity:
                del contents["items"][item_id]
            else:
                contents["items"][item_id] -= delivered
        return gold, taken
