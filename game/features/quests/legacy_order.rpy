define academy_order_slime = 2
define academy_order_gold = 16

default academy_slime_order_done = False

init python:
    def academy_turn_in_slime_order():
        global academy_slime_order_done
        if academy_slime_order_done:
            return _("Этот заказ уже выполнен.")
        if not inventory_remove("slime", academy_order_slime):
            return _("Для сдачи заказа не хватает слизи.")
        inventory_gain_gold(academy_order_gold)
        academy_slime_order_done = True
        quest_restore()
        quest_event("quest", "academy_slime_order")
        return _("Заказ выполнен. Академия выдала награду.")
