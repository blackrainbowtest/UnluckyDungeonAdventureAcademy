define starter_cave_entry_cost = training_entry_cost
define starter_cave_enemies = {
    "cave_bat": {
        "name": _("Пещерная летучая мышь"), "level": 2,
        "hp": 27, "attack": 13, "armor": 2, "evasion": 25,
        "xp": 9, "gold": 10, "loot": {"health_potion": 1},
    },
    "stone_guardian": {
        "name": _("Каменный страж"), "level": 3,
        "hp": 60, "attack": 17, "armor": 6, "charged_attack": 32,
        "xp": 16, "gold": 22, "loot": {"health_potion": 2},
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
    },
}

default starter_cave_state = starter_cave_initial_state()
default starter_cave_run = None
default starter_cave_waiting_loot = {}

init python:
    def starter_cave_initial_state():
        return {"room": "entrance", "defeated": (), "findings": {}, "completed": False}

    def starter_cave_room_enemy(room_id):
        enemy_id = starter_cave_rooms[room_id].get("enemy")
        return enemy_id if enemy_id not in starter_cave_state["defeated"] else None

    def starter_cave_enter():
        global starter_cave_run
        if not dungeon_can_enter() or not energy_spend(starter_cave_entry_cost):
            return False
        starter_cave_run = {"period": game_calendar["time_of_day"], "gold": 0, "loot": {}}
        starter_cave_state["room"] = "entrance"
        return True

    def starter_cave_win(room_id):
        room = starter_cave_rooms[room_id]
        enemy_id = room["enemy"]
        if enemy_id in starter_cave_state["defeated"]:
            return
        starter_cave_state["defeated"] += (enemy_id,)
        if room.get("boss"):
            starter_cave_state["completed"] = True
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
            renpy.notify(finding["notice"])
        return finding["description"]

    def starter_cave_finding_problem(finding):
        if not inventory_has(finding["tool"]):
            return finding["tool_required"]
        if nyra_energy["locked"]:
            return _("Энергия заблокирована до следующего дня.")
        if not energy_can_spend(finding["energy"]):
            return _("Не хватает энергии.")
        return None

    def starter_cave_harvest(finding_id):
        if starter_cave_state["findings"].get(finding_id) != "found":
            return
        finding = starter_cave_findings[finding_id]
        problem = starter_cave_finding_problem(finding)
        if problem:
            renpy.notify(problem)
            return
        if not inventory_add(finding["item"], finding["amount"]):
            renpy.notify(_("В сумке нет места для руды."))
            return
        energy_spend(finding["energy"])
        starter_cave_state["findings"][finding_id] = "depleted"
        message = renpy.translate_string(_("Добыто руды: {amount}."))
        renpy.notify(message.format(amount=finding["amount"]))

    def starter_cave_backdrop(room_id):
        room = starter_cave_rooms[room_id]
        path = location_background_file(room["background"], game_calendar["time_of_day"])
        return Transform(path, xysize=(config.screen_width, config.screen_height)) if path else Solid(room["color"])
