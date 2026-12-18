define training_entry_cost = 2
define training_side_cost = 1
define training_gold_range = (6, 10)
define training_search_slime = 1
define training_side_slime = 1
define training_spell_cost = 8
define training_invisibility_cost = 6
define training_victory_xp = 5
define training_enemies = {
    "slime": {"name": _("Слизень"), "level": 1, "hp": 19, "attack": 14, "armor": 1, "endurance": 3, "speed": 4, "slime": 1},
    "beetle": {"name": _("Пещерный жук"), "level": 2, "hp": 26, "attack": 20, "armor": 3, "endurance": 5, "magic_defense": 2, "speed": 6, "slime": 0},
}

define room_rest_energy = 2
define health_potion_healing = 50
define mana_potion_healing = 30
define academy_potion_price = 12
define academy_pickaxe_price = 10
define academy_lockpick_price = 4
define academy_mana_potion_price = 10
define academy_energy_drink_price = 8
define academy_bread_price = 2
define academy_jam_price = 6
define academy_order_slime = 2
define academy_order_gold = 16
define academy_daily_lesson_xp = 20

default training_permit = False
default training_run = None
default training_daily_progress = {}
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
            return 0, 0

        academy_last_lesson_date = date
        return gain_player_exp(academy_daily_lesson_xp)

    def dungeon_can_enter():
        return (training_permit and game_calendar["time_of_day"] in ("day", "evening")
                and training_run is None and starter_cave_run is None)

    def dungeon_reset_day():
        global starter_cave_state
        training_daily_progress.clear()
        starter_cave_state = starter_cave_initial_state()

    def dungeon_return_to_grounds(period, defeated):
        calendar_set_period("evening" if period == "day" else "night")
        world_state["current_location"] = "training_grounds"
        if defeated and player["hp"] < 1:
            change_player_hp(1 - player["hp"])

    def dungeon_deliver_item(item_id, amount):
        delivered = 0
        while delivered < amount and inventory_add(item_id):
            delivered += 1
        return delivered

    def dungeon_reward_victory(enemy_id, xp, gold, loot):
        earned_xp, points = gain_player_exp(xp)
        record_monster_victory(enemy_id)
        encyclopedia_learn(enemy_id, "basic")

        parts = [renpy.translate_string(_("Победа"))]
        if earned_xp:
            parts.append(renpy.translate_string(_("+{amount} XP")).format(amount=earned_xp))
        spoils = []
        if gold:
            spoils.append(renpy.translate_string(_("Золото: {amount}")).format(amount=gold))
        for item_id, amount in loot.items():
            if amount:
                name = renpy.translate_string(item_database[item_id]["name"])
                spoils.append("{} ×{}".format(name, amount))
        if spoils:
            message = renpy.translate_string(_("Добыча вылазки: {loot}"))
            parts.append(message.format(loot=", ".join(spoils)))
        renpy.notify(" · ".join(parts))
        notify_player_level(points)

    def training_enter():
        global training_run
        if not dungeon_can_enter() or not energy_spend(training_entry_cost):
            return False
        squad_begin_expedition()
        training_run = {
            "period": game_calendar["time_of_day"], "gold": 0, "slime": 0,
            "room": "entrance", "resolved": (), "niche_checked": False,
            "side_open": False, "side_collected": False,
            **training_daily_progress,
        }
        return True

    def training_collect_waiting():
        global training_waiting_slime
        collected = dungeon_deliver_item("slime", training_waiting_slime)
        training_waiting_slime -= collected
        return collected

    def training_finish(defeated=False):
        global training_run, training_waiting_slime
        if training_run is None:
            return (0, 0, 0)

        run = training_run
        training_run = None
        for key in ("resolved", "niche_checked", "side_open", "side_collected", "pickpocketed"):
            if key in run:
                training_daily_progress[key] = run[key]
        dungeon_return_to_grounds(run["period"], defeated)
        if defeated:
            return (0, 0, 0)

        inventory_gain_gold(run["gold"])
        collected = dungeon_deliver_item("slime", run["slime"])
        waiting = run["slime"] - collected
        training_waiting_slime += waiting
        for item_id, amount in run.get("materials", {}).items():
            waiting_amount = amount - dungeon_deliver_item(item_id, amount)
            if waiting_amount:
                starter_cave_waiting_loot[item_id] = starter_cave_waiting_loot.get(item_id, 0) + waiting_amount
        return (run["gold"], collected, waiting)

    def training_win(enemy_id):
        if enemy_id == "beetle":
            quest_event("dungeon", "training_dungeon")
        gold = renpy.random.randint(*training_gold_range)
        slime = training_enemies[enemy_id]["slime"]
        training_run["gold"] += gold
        training_run["slime"] += slime
        materials = dungeon_roll_material(enemy_id)
        spoils = training_run.setdefault("materials", {})
        materials.update(kitchen_roll_scroll(8, {**starter_cave_waiting_loot, **spoils}))
        for item_id, amount in materials.items():
            spoils[item_id] = spoils.get(item_id, 0) + amount
        dungeon_reward_victory(enemy_id, training_victory_xp, gold, {"slime": slime, **materials})

    def dungeon_enemy_stats(enemy_id, difficulty=1, route_risk=None):
        enemy = dungeon_enemies[enemy_id].copy()
        base_level = enemy["level"]
        level = player.get("level", 1)
        enemy["level"] += max(0, (level - base_level) // 2)
        if route_risk is not None:
            enemy["level"] = max(base_level, level + difficulty - 2, difficulty + 1) + route_risk
        elif difficulty == 3:
            enemy["level"] = max(enemy["level"], level + 1)
        extra_levels = enemy["level"] - base_level
        risk = route_risk or 0
        danger = difficulty - 1
        enemy["hp"] += extra_levels * max(3, enemy["hp"] // 7) + danger * max(3, enemy["hp"] // 8) + risk * 7
        enemy["attack"] += extra_levels + 2 * danger + risk * 2
        enemy["armor"] += extra_levels // 2 + risk
        if "charged_attack" in enemy:
            enemy["charged_attack"] += 2 * (extra_levels + danger + risk)
        if difficulty == 3 and enemy_id in dungeon_hard_spellbooks:
            enemy["mp"], enemy["spells"] = dungeon_hard_spellbooks[enemy_id]
        return enemy

    def dungeon_enemy_damage(enemy, bypass=False, charged=False):
        if bypass:
            return max(1, enemy["attack"] // 2 - player_stat_value("eva"))
        attack = enemy["charged_attack"] if charged else enemy["attack"]
        return max(1, attack - player_stat_value("def"))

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
        return renpy.translate_string(_("Получено золота: {price}.")).format(price=price)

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
