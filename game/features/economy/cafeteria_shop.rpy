define academy_lunch_menu = {
    "bread_with_jam": 2,
    "baked_apple": 3,
    "vegetable_soup": 5,
}

init python:
    def academy_buy_lunch(item_id):
        price = shop_retail_price(academy_lunch_menu[item_id])
        if inventory["gold"] < price:
            return _("Не хватает монет для покупки.")
        if not inventory_add(item_id):
            return _("В сумке нет места для блюда.")
        inventory_spend_gold(price)
        return _("Блюдо добавлено в сумку.")
