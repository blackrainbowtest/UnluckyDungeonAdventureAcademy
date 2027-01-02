init offset = 5

define academy_potion_price = 12
define academy_pickaxe_price = 10
define academy_lockpick_price = 4
define academy_mana_potion_price = 10
define academy_energy_drink_price = 8
define academy_bread_price = 2
define academy_jam_price = 6

define academy_shop_buy_stock = (
    ("bread", academy_bread_price),
    ("jam", academy_jam_price),
    *academy_lunch_menu.items(),
    *((item_id, row[1]) for item_id, row in pantry_ingredients.items()),
    *((item_id, kitchen_dish_values[item_id]) for item_id in (
        "honey_apple", "cheese_toast", "garden_salad", "chicken_broth", "plum_compote",
    )),
    *((key, spec[3]) for key, spec in combat_throws.items()),
    ("health_potion", academy_potion_price),
    ("mana_potion", academy_mana_potion_price),
    ("energy_drink", academy_energy_drink_price),
    ("pickaxe", academy_pickaxe_price),
    ("lockpick", academy_lockpick_price),
    *nyra_equipment_prices.items(),
    *((k,row["value"]) for k,row in travel_bags.items() if power_rank(k)<2),
    *((k,item_database[k]["value"]) for k in tonic_items if item_database[k]["rarity"]=="uncommon"),
)
define expedition_shop_buy_stock = tuple((item_id, item_database[item_id]["value"]) for item_id in (
    "gear_bronze_helm", "gear_ranger_boots", "gear_silver_buckler", "gear_azure_rapier", "gear_sapphire_ring",
    "blue_steel_ingot", "silver_wire", "lapis_lazuli", "mana_dust", "silver_ore",
    "gear_ranger_cloak","gear_blue_vest","gear_blue_legs","gear_blue_shoulders",
    "gear_moonweave_cloak","gear_moonweave_legs","gear_ember_ring","gear_ember_amulet",
    "gear_starblade","gear_nightmantle","gear_echo_ring",
    *(k for k in travel_bags if power_rank(k)>=2),
)) + tuple((k,item_database[k]["value"]) for k in tonic_items if item_database[k]["rarity"]=="rare")
define academy_shop_base_prices = dict(academy_shop_buy_stock)
define academy_shop_categories = (
    ("all", _("Всё")),
    ("food", _("Еда")),
    ("resource", _("Ресурсы")),
    ("consumable", _("Расходники")),
    ("tool", _("Инструменты")),
    ("equipment", _("Экипировка")),
)

init python:
    def shop_retail_price(value):
        return market_price(value)

    def academy_shop_category(item_id):
        item = item_database[item_id]
        if item.get("edible") or item.get("cooking_ingredient") or item.get("unlocks_recipe"):
            return "food"
        return item["type"]

    def academy_item_value(item_id):
        item = item_database.get(item_id, {})
        values = {"common": 3, "uncommon": 4, "rare": 6, "epic": 10, "legendary": 16}
        return academy_shop_base_prices.get(item_id, item.get("value", values.get(item.get("rarity"), 3)))

    def card_sale_value(item_id,stack):
        if item_id in kitchen_scroll_items and not duplicate_recipe(item_id):
            return None
        item = item_database[item_id]
        if item["type"] in ("key", "quest") or not item.get("tradeable", True) or not item.get("sellable", True):
            return None
        value = resource_vp(item_id)
        if equipment_is_unit(stack):
            data = gear_data(stack)
            if data.get("bound") or data.get("quest_locked") or item.get("bound"):
                return None
            condition, maximum = equipment_durability(stack), equipment_max_durability(stack)
        elif item.get("uses"):
            condition, maximum = inventory_tool_uses(stack), item["uses"]
        elif item_id in kitchen_recipes:
            condition, maximum = inventory_food_quality(stack), 100
        else:
            condition, maximum = 1, 1
        reference = gear_data(stack)["reference_vp"] if equipment_is_unit(stack) else value
        price = market_price(reference,condition/float(maximum),"sell")
        if item_id in kitchen_scroll_items:
            price = max(1, price)
        cap = resale_limit(item_id,stack)
        if cap is not None:
            price = min(price,cap)
        return price

    def academy_shop_sale_offer(item_id):
        offers = []
        for index, stack in enumerate(inventory["slots"][inventory_category(item_id)]):
            if not stack or stack[0] != item_id or item_protected(stack) or equipment_is_worn(stack):
                continue
            price = card_sale_value(item_id,stack)
            if not price:
                continue
            offers.append((price, index))
        if offers:
            price, index = min(offers)
            return index, price

    def academy_shop_owned_stock():
        ids = dict.fromkeys(stack[0] for category in ("resources", "equipment") for stack in inventory["slots"][category] if stack)
        result = []
        for item_id in ids:
            offer = academy_shop_sale_offer(item_id)
            if offer:
                result.append((item_id, offer[1]))
        return result

    def academy_shop_trade(buying, item_id, price, shop=None, deal=None):
        gold_before = inventory["gold"]
        feedback = market_buy(shop,item_id,price,deal) if buying and shop else academy_buy_item(item_id, price) if buying else academy_sell_item(item_id)
        if inventory["gold"] != gold_before:
            renpy.retain_after_load()
            if deal is not None:
                feedback = _("По рукам! Только другим про эту цену ни слова.")
        renpy.set_screen_variable("feedback", feedback, screen="academy_shop")

init python:
    def academy_buy_item(item_id, price):
        if inventory["gold"] < price:
            return _("Не хватает золота.")
        if not inventory_add(item_id):
            return _("В сумке нет места для покупки.")
        inventory_spend_gold(price)
        quest_event("buy", item_id)
        return _("Покупка добавлена в сумку.")

    def academy_sell_item(item_id):
        offer = academy_shop_sale_offer(item_id)
        if not offer:
            return _("В сумке нет ресурса для продажи.")
        index, price = offer
        inventory_remove_at(inventory["slots"][inventory_category(item_id)], index)
        inventory_gain_gold(price)
        quest_event("sell", item_id)
        action_cue("sale", "item_fx")
        return renpy.translate_string(_("Получено золота: {price}.")).format(price=price)
