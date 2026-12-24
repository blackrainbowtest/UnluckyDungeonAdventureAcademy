init python:
    def chest_loot_generate(profile, boss_level, player_level, difficulty, lock_rarity, days_elapsed, rng=None):
        rng = renpy.random if rng is None else rng
        lock_rank = tuple(lockpicking_difficulties).index(lock_rarity) if lock_rarity else 0
        score = boss_level * 2 + player_level + difficulty * 3 + lock_rank * 2 + days_elapsed
        gold = rng.randint(*profile.get("gold_range", (score, score + 5)))
        min_budget, max_budget = profile["item_budget"]
        budget = min(max_budget, min_budget + score)
        min_price, max_price = profile["unit_price"]
        regular = []
        bonus = {}

        for item_id, entry in profile["items"].items():
            if not power_available(item_id,"chest"):
                continue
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

            price = resource_vp(item_id)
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
            return {}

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
            delivered = dungeon_deliver_item(item_id, quantity,contents.get("gear"))
            if delivered:
                taken[item_id] = delivered
            if delivered == quantity:
                del contents["items"][item_id]
            else:
                contents["items"][item_id] -= delivered
        return gold, taken

transform chest_item_arc(delay, bag_x, bag_y):
    anchor (.5,.5)
    pos (1280,750)
    alpha 0.
    pause delay
    linear .10 alpha 1.
    parallel:
        linear .78 xpos bag_x zoom .32
    parallel:
        easeout .42 ypos 165
        easein .36 ypos bag_y
    linear .05 alpha 0.

transform chest_bag_bounce(arrival):
    anchor (.5,.5)
    pause arrival
    easeout .12 zoom 1.18
    easein .11 zoom .94
    easeout .10 zoom 1.

transform chest_count_show(arrival):
    alpha 0.
    pause arrival
    linear .10 alpha 1. yoffset -15

screen chest_arrival(gold, taken):
    modal True
    zorder 200
    $ bag_x, bag_y = (256,352) if renpy.variant("touch") else (244,348)
    $ drops = list(taken.items()) + ([("gold",gold)] if gold else [])
    $ arrival = .98 + .115 * max(0,len(drops)-1)
    add Transform(lockpicking_art + "chest_open.webp", xysize=(2560,1440))
    for i, (key, amount) in enumerate(drops):
        $ art = "images/ui/dungeon_findings/coin_purse.webp" if key=="gold" else equipment_icon(key)
        fixed:
            xysize (160,160)
            at chest_item_arc(.10+.115*i,bag_x,bag_y)
            add Transform(art,xysize=(150,150),fit="contain")
            text "+[amount]" align (1.,1.) size 44 color "#FFE6A2" outlines [(3,"#241429",0,0)]
    fixed:
        pos (bag_x,bag_y)
        xysize (120,120)
        at chest_bag_bounce(arrival)
        add Transform("images/ui/hud/hud_button_idle.webp",xysize=(120,120))
        add Transform("images/ui/hud/hud_icon_inventory.webp",xysize=(90,90),fit="contain") align (.5,.5)
    vbox:
        pos (bag_x+80,bag_y-24)
        at chest_count_show(arrival)
        if taken:
            $ count = sum(taken.values())
            text _("В сумку +[count]") size 46 color "#ABFFBD" outlines [(3,"#241429",0,0)]
        if gold:
            text _("Золото вылазки +[gold]") size 40 color "#FFE097" outlines [(3,"#241429",0,0)]
    timer (arrival+1.) action Return(True)
    key "dismiss" action Return(True)
