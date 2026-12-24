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

default training_permit = False
default training_run = None
default training_daily_progress = {}
default training_waiting_slime = 0

init python:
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
            "pressure": squad_gear_pressure(squad_members),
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
        opponent = dungeon_enemy_stats(enemy_id)
        gold = encounter_reward(round(gold*(1+equipment_bonus("gold_bonus")/100.)), opponent["level"], training_enemies[enemy_id]["level"])
        slime = training_enemies[enemy_id]["slime"]
        training_run["gold"] += gold
        training_run["slime"] += slime
        materials = dungeon_roll_material(enemy_id)
        spoils = training_run.setdefault("materials", {})
        materials.update(kitchen_roll_scroll(8, {**starter_cave_waiting_loot, **spoils}))
        for item_id, amount in materials.items():
            spoils[item_id] = spoils.get(item_id, 0) + amount
        dungeon_reward_victory(enemy_id, opponent["xp"], gold, {"slime": slime, **materials})

define training_dungeon_rooms = {
    "entrance": {
        "name": _("Вход"), "map_pos": (76, 536),
        "links": {"forward": "slime_hall"}, "background": "plain_forward", "exit": True,
    },
    "slime_hall": {
        "name": _("Зал слизня"), "map_pos": (76, 336),
        "links": {"forward": "fork", "back": "entrance"},
        "background": "plain_forward", "enemy": "slime", "blocked": "forward",
    },
    "fork": {
        "name": _("Развилка"), "map_pos": (76, 136),
        "links": {"right": "side_room", "back": "slime_hall"},
        "background": "plain_right", "enemy": "beetle", "blocked": "right", "exit": True,
    },
    "side_room": {
        "name": _("Боковая комната"), "map_pos": (202, 136),
        "links": {"left": "fork"}, "background": "plain_left",
    },
}

init python:
    def training_room_enemy(room_id):
        if room_id in training_run.get("resolved", ()):
            return None
        return training_dungeon_rooms[room_id].get("enemy")

    def training_room_blocker(room_id):
        return None if room_id in training_run.get("bypassed", ()) else training_room_enemy(room_id)

    def training_record_encounter(room_id, outcome):
        key = "bypassed" if outcome == "bypassed" else "resolved"
        training_run[key] = training_run.get(key, ()) + (room_id,)

    def training_search(side):
        flag = "side_collected" if side else "niche_checked"
        if not training_run or training_run.get(flag):
            return
        count = training_side_slime if side else training_search_slime
        _,items = exploration_loot("explore" if side else "cache",(("slime",count),),bonus=True)
        training_run[flag] = True
        training_run["slime"] += items.pop("slime",0)
        bag = training_run.setdefault("materials",{})
        for key,n in items.items():
            bag[key] = bag.get(key,0)+n
            renpy.notify(forge_item_name(key)+" ×"+str(n))
