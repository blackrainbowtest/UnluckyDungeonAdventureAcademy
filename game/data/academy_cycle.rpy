define academy_order_slime = 2
define academy_order_gold = 16
define academy_daily_lesson_xp = 20

default academy_slime_order_done = False
default academy_last_lesson_date = None

init python:
    def training_open_practice():
        if "training_grounds" not in world_state["unlocked_locations"]:
            world_state["unlocked_locations"].append("training_grounds")

    def academy_finish_daily_lesson():
        global academy_last_lesson_date
        date = (game_calendar["day"], game_calendar["month"])
        if academy_last_lesson_date == date:
            return 0, 0

        academy_last_lesson_date = date
        return gain_player_exp(academy_daily_lesson_xp)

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
