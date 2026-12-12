define starter_cave_entry_cost = training_entry_cost
define starter_cave_enemies = {
    "cave_bat": {
        "name": _("Пещерная летучая мышь"), "level": 2,
        "hp": 27, "attack": 13, "armor": 2, "endurance": 2, "evasion": 25, "speed": 8,
        "xp": 9, "gold": 10, "loot": {"health_potion": 1},
    },
    "stone_guardian": {
        "name": _("Каменный страж"), "level": 3,
        "hp": 60, "attack": 17, "armor": 6, "endurance": 6, "magic_defense": 4, "speed": 5,
        "charged_attack": 32, "arm_hp": 8,
        "xp": 16, "gold": 22, "loot": {"health_potion": 2},
    },
    "cave_mimic": {
        "name": _("Мимик"), "level": 3, "hp": 32, "attack": 18, "armor": 3,
        "endurance": 4, "magic_defense": 2, "speed": 6, "xp": 11, "gold": 16,
        "loot": {"mana_potion": 1},
    },
}
define dungeon_enemies = {**training_enemies, **starter_cave_enemies}

define dungeon_direction_names = {
    "forward": _("Вперёд"),
    "back": _("Назад"),
    "left": _("Налево"),
    "right": _("Направо"),
}

define starter_cave_rooms = {
    "entrance": {
        "name": _("Вход"),
        "background": "images/locations/starter_cave_entrance.png",
        "color": "#18272D",
        "map_pos": (130, 536),
        "links": {"forward": "ore_corridor"},
    },
    "ore_corridor": {
        "name": _("Рудный коридор"),
        "background": "images/locations/starter_cave_ore_corridor.png",
        "color": "#172E35",
        "map_pos": (130, 336),
        "links": {"forward": "guardian_hall", "back": "entrance"},
        "enemy": "cave_bat",
        "blocks": ("forward",),
        "finding": "ore_vein",
    },
    "guardian_hall": {
        "name": _("Зал мини-босса"),
        "background": "images/locations/starter_cave_guardian_hall.png",
        "color": "#252731",
        "map_pos": (130, 136),
        "links": {"back": "ore_corridor"},
        "enemy": "stone_guardian",
        "boss": True,
        "finding": "guardian_chest",
    },
}

define starter_cave_findings = {
    "ore_vein": {
        "notice": _("Обнаружена рудная жила"),
        "description": _("В стене блестят металлические прожилки."),
        "depleted_text": _("Жила исчерпана."),
        "action": _("Добыть руду"),
        "tool": "pickaxe",
        "tool_required": _("Нужна кирка"),
        "item": "copper_ore",
        "amount": 2,
        "energy": 1,
        "map_icon": "ore_vein.png",
        "danger": "trap", "chance": 15,
    },
    "guardian_chest": {
        "name": _("Сундук Стража"),
        "notice": _("Найден сундук"),
        "description": _("У стены стоит старый сундук."),
        "depleted_text": _("Сундук осмотрен."),
        "action": _("Открыть сундук"),
        "item": "mana_potion", "amount": 1, "gold": 12, "energy": 0,
        "map_icon": "chest.png",
        "danger": "mimic", "chance": 20,
        "lock": {"rarity": "uncommon", "key": "guardian_chest_key"},
    },
}

default starter_cave_state = starter_cave_initial_state()
default starter_cave_run = None
default starter_cave_waiting_loot = {}

init python:
    from heapq import heappop, heappush

    def starter_cave_initial_state():
        return {"room": "entrance", "defeated": (), "bypassed": (), "findings": {},
                "hazards": {}, "locks": {}, "completed": False}

    def starter_cave_migrate_locks():
        if "locks" not in starter_cave_state:
            # Previously discovered chests were already accessible in older saves.
            starter_cave_state["locks"] = {
                finding_id: {"is_locked": False}
                for finding_id in starter_cave_state["findings"]
                if starter_cave_findings.get(finding_id, {}).get("lock")
            }

    config.after_load_callbacks.append(starter_cave_migrate_locks)

    def starter_cave_finding_locked(finding_id):
        return bool(starter_cave_findings[finding_id].get("lock")
                    and lockpicking_is_locked(starter_cave_state.get("locks", {}), finding_id))

    def starter_cave_use_chest_key(finding_id):
        key = starter_cave_findings[finding_id].get("lock", {}).get("key")
        if not key or not inventory_has(key):
            return False
        lockpicking_unlock(starter_cave_state["locks"], finding_id)
        return True

    def starter_cave_room_enemy(room_id):
        enemy_id = starter_cave_rooms[room_id].get("enemy")
        if enemy_id in starter_cave_state["defeated"]:
            return None
        return enemy_id

    def starter_cave_room_blocker(room_id):
        enemy_id = starter_cave_room_enemy(room_id)
        return None if enemy_id in starter_cave_state.get("bypassed", ()) else enemy_id

    def starter_cave_enter():
        global starter_cave_run
        if not dungeon_can_enter() or not energy_spend(starter_cave_entry_cost):
            return False
        starter_cave_run = {"period": game_calendar["time_of_day"], "gold": 0, "loot": {}}
        starter_cave_state["room"] = "entrance"
        starter_cave_state["bypassed"] = ()
        return True

    def starter_cave_bypass(enemy_id):
        if player_talent("stealth") != "invisibility" or player["mp"] < training_invisibility_cost:
            return False
        if not enemy_id or starter_cave_room_blocker(starter_cave_state["room"]) != enemy_id:
            return False
        change_player_mp(-training_invisibility_cost)
        starter_cave_state["bypassed"] = starter_cave_state.get("bypassed", ()) + (enemy_id,)
        return True

    def starter_cave_route(current_room):
        if player_talent("cat") != "instinct" or starter_cave_state["completed"]:
            return ()
        pending = [(0, (current_room,))]
        visited = set()
        while pending:
            cost, path = heappop(pending)
            room_id = path[-1]
            if room_id in visited:
                continue
            visited.add(room_id)
            if starter_cave_rooms[room_id].get("boss"):
                return path
            for destination in starter_cave_rooms[room_id]["links"].values():
                room = starter_cave_rooms[destination]
                enemy = starter_cave_room_blocker(destination)
                threat = starter_cave_enemies[enemy]["level"] if enemy else 0
                finding_id = room.get("finding")
                loot = 0
                if finding_id and starter_cave_state["findings"].get(finding_id) != "depleted":
                    finding = starter_cave_findings[finding_id]
                    loot = finding["amount"] + finding.get("gold", 0) // 10
                heappush(pending, (cost + max(1, 4 + threat * 2 - loot), path + (destination,)))
        return ()

    def starter_cave_win(room_id):
        room = starter_cave_rooms[room_id]
        enemy_id = room["enemy"]
        if enemy_id in starter_cave_state["defeated"]:
            return
        starter_cave_state["defeated"] += (enemy_id,)
        if room.get("boss"):
            starter_cave_state["completed"] = True
            key = starter_cave_findings.get(room.get("finding"), {}).get("lock", {}).get("key")
            if key and not inventory_has(key):
                inventory_add(key)
        starter_cave_award_enemy(enemy_id)

    def starter_cave_award_enemy(enemy_id):
        enemy = starter_cave_enemies[enemy_id]
        starter_cave_run["gold"] += enemy["gold"]
        loot = starter_cave_run["loot"]
        for item_id, amount in enemy["loot"].items():
            loot[item_id] = loot.get(item_id, 0) + amount
        dungeon_reward_victory(enemy_id, enemy["xp"], enemy["gold"], enemy["loot"])

    def starter_cave_collect_loot():
        collected = 0
        for item_id, amount in list(starter_cave_waiting_loot.items()):
            delivered = dungeon_deliver_item(item_id, amount)
            collected += delivered
            if delivered == amount:
                del starter_cave_waiting_loot[item_id]
            else:
                starter_cave_waiting_loot[item_id] = amount - delivered
        return collected

    def starter_cave_finish(defeated=False):
        global starter_cave_run
        run = starter_cave_run
        starter_cave_run = None
        dungeon_return_to_grounds(run["period"], defeated)
        if defeated:
            return 0, 0
        inventory["gold"] += run["gold"]
        for item_id, amount in run["loot"].items():
            starter_cave_waiting_loot[item_id] = starter_cave_waiting_loot.get(item_id, 0) + amount
        return run["gold"], starter_cave_collect_loot()

    def starter_cave_discover(finding_id):
        finding = starter_cave_findings[finding_id]
        if finding_id not in starter_cave_state["findings"]:
            starter_cave_state["findings"][finding_id] = "found"
            if renpy.random.randrange(100) < finding.get("chance", 0):
                starter_cave_state.setdefault("hazards", {})[finding_id] = finding["danger"]
            renpy.notify(finding["notice"])
        if player_talent("cat") == "cat_vision":
            hazard = starter_cave_state.get("hazards", {}).get(finding_id)
            if hazard == "trap":
                return _("Кошачий взгляд замечает ловушку у рудной жилы.")
            if hazard == "mimic":
                return _("Кошачий взгляд выдаёт мимика, притворившегося сундуком.")
        return finding["description"]

    def starter_cave_finding_problem(finding_id):
        finding = starter_cave_findings[finding_id]
        if finding.get("tool") and not inventory_has(finding["tool"]):
            return finding["tool_required"]
        if finding["energy"] and nyra_energy["locked"]:
            return _("Энергия заблокирована до следующего дня.")
        if finding["energy"] and not energy_can_spend(finding["energy"]):
            return _("Не хватает энергии.")
        return None

    def starter_cave_harvest(finding_id):
        if starter_cave_state["findings"].get(finding_id) != "found" or starter_cave_finding_locked(finding_id):
            return
        finding = starter_cave_findings[finding_id]
        problem = starter_cave_finding_problem(finding_id)
        if problem:
            renpy.notify(problem)
            return
        hazard = starter_cave_state.get("hazards", {}).get(finding_id)
        if hazard:
            starter_cave_state["findings"][finding_id] = "depleted"
            if finding["energy"]:
                energy_spend(finding["energy"])
            if hazard == "trap":
                change_player_hp(-12)
                return "trap"
            return "mimic"
        if not inventory_add(finding["item"], finding["amount"]):
            renpy.notify(_("В сумке нет места для находки."))
            return
        if finding["energy"]:
            energy_spend(finding["energy"])
        starter_cave_run["gold"] += finding.get("gold", 0)
        starter_cave_state["findings"][finding_id] = "depleted"
        message = renpy.translate_string(_("Получено: {item} ×{amount}."))
        name = renpy.translate_string(item_database[finding["item"]]["name"])
        renpy.notify(message.format(item=name, amount=finding["amount"]))

    def starter_cave_backdrop(room_id):
        room = starter_cave_rooms[room_id]
        path = location_background_file(room["background"], game_calendar["time_of_day"])
        return Transform(path, xysize=(config.screen_width, config.screen_height)) if path else Solid(room["color"])
