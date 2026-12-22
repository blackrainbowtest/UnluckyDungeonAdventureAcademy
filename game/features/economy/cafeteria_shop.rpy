define academy_lunch_menu = {
    **{dish: kitchen_dish_values[dish] for dish in ("bread_with_jam", "baked_apple", "vegetable_soup")},
    "apple": 2,
    "bread": 2,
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


default academy_free_lunch_day = None

init python:
    def academy_can_take_free_lunch():
        return academy_lunch_is_open() and academy_free_lunch_day != calendar_elapsed_days()

    def academy_take_free_lunch(tutorial=False):
        global academy_free_lunch_day
        if not academy_can_take_free_lunch():
            return _("Один бесплатный обед в день в большую перемену, с 12:00 до 14:00.")
        if not inventory_add("student_lunch", allow_overflow=tutorial):
            return _("В сумке нет места для блюда.")
        academy_free_lunch_day = calendar_elapsed_days()
        return _("Блюдо добавлено в сумку.")

    def academy_cafeteria_shop_trade(item_id):
        message = academy_take_free_lunch() if item_id == "student_lunch" else academy_buy_lunch(item_id)
        renpy.set_screen_variable("feedback", message)
