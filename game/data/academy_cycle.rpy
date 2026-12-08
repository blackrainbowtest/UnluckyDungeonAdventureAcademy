define training_entry_cost = 2
define training_side_cost = 1
define training_gold_range = (6, 10)
define training_search_slime = 1
define training_side_slime = 1
define training_spell_cost = 8
define training_invisibility_cost = 6
define training_victory_xp = 5
define training_enemies = {
    "slime": {"name": _("Слизень"), "hp": 19, "attack": 14, "armor": 1, "slime": 1},
    "beetle": {"name": _("Пещерный жук"), "hp": 26, "attack": 20, "armor": 3, "slime": 0},
}

define room_rest_energy = 2
define health_potion_healing = 50
define academy_potion_price = 12
define academy_slime_price = 3
define academy_order_slime = 2
define academy_order_gold = 8
define academy_daily_lesson_xp = 20

default training_permit = False
default training_run = None
default training_waiting_slime = 0
default room_last_rest_date = None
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
            renpy.notify(renpy.translate_string(_("Опыт за этот урок сегодня уже получен.")))
            return

        academy_last_lesson_date = date
        gain_player_exp(academy_daily_lesson_xp)

    def training_enter():
        global training_run
        period = game_calendar["time_of_day"]
        if not training_permit or training_run is not None:
            return False
        if period not in ("day", "evening") or not energy_spend(training_entry_cost):
            return False
        training_run = {"period": period, "gold": 0, "slime": 0}
        return True

    def training_collect_waiting():
        global training_waiting_slime
        collected = 0
        while training_waiting_slime and inventory_add("slime"):
            training_waiting_slime -= 1
            collected += 1
        return collected

    def training_finish(defeated=False):
        global training_run, training_waiting_slime
        if training_run is None:
            return (0, 0, 0)

        run = training_run
        training_run = None
        calendar_set_period("evening" if run["period"] == "day" else "night")
        world_state["current_location"] = "training_grounds"
        if defeated:
            if player["hp"] < 1:
                change_player_hp(1 - player["hp"])
            return (0, 0, 0)

        inventory["gold"] += run["gold"]
        collected = 0
        while collected < run["slime"] and inventory_add("slime"):
            collected += 1
        waiting = run["slime"] - collected
        training_waiting_slime += waiting
        return (run["gold"], collected, waiting)

    def training_win(enemy):
        training_run["gold"] += renpy.random.randint(*training_gold_range)
        training_run["slime"] += enemy["slime"]
        gain_player_exp(training_victory_xp)

    def training_attack_damage(enemy, magic=False):
        stats = player["stats"]
        if magic:
            change_player_mp(-training_spell_cost)
            return 12 + stats["matk"]
        return max(1, 5 + stats["atk"] - enemy["armor"])

    def training_enemy_damage(enemy, bypass=False):
        if bypass:
            return max(1, enemy["attack"] // 2 - player["stats"]["eva"])
        return max(1, enemy["attack"] - player["stats"]["def"])

    def room_rest():
        global room_last_rest_date
        date = (game_calendar["day"], game_calendar["month"])
        if game_calendar["time_of_day"] != "day":
            return _("Отдохнуть можно днём.")
        if room_last_rest_date == date:
            return _("Найра уже отдыхала сегодня.")
        if nyra_energy["locked"]:
            return _("Энергия заблокирована до следующего дня.")
        restored = energy_restore(room_rest_energy)
        if not restored:
            return _("Все капсулы энергии уже заполнены.")
        room_last_rest_date = date
        calendar_set_period("evening")
        message = renpy.translate_string(_("Восстановлено энергии: {amount}."))
        return message.format(amount=restored)

    def academy_buy_potion():
        if inventory["gold"] < academy_potion_price:
            return _("Не хватает золота.")
        if not inventory_add("health_potion"):
            return _("В инвентаре нет места для зелья.")
        inventory["gold"] -= academy_potion_price
        return _("Зелье здоровья куплено.")

    def academy_sell_slime():
        if not inventory_remove("slime"):
            return _("У Найры нет слизи для продажи.")
        inventory["gold"] += academy_slime_price
        return _("Единица слизи продана.")

    def academy_turn_in_slime_order():
        global academy_slime_order_done
        if academy_slime_order_done:
            return _("Этот заказ уже выполнен.")
        if not inventory_remove("slime", academy_order_slime):
            return _("Для сдачи заказа не хватает слизи.")
        inventory["gold"] += academy_order_gold
        academy_slime_order_done = True
        return _("Заказ выполнен. Академия выдала награду.")
