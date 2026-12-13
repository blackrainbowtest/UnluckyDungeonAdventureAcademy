define starter_cave_entry_cost = training_entry_cost
define starter_cave_difficulties = (1, 2, 3)
define starter_cave_two_boss_chance = 20
define starter_cave_opposite = {"forward": "back", "back": "forward", "left": "right", "right": "left"}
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
define dungeon_enemies = {**training_enemies, **starter_cave_enemies, **deep_cave_enemies}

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
        "map_pos": (130, 540),
        "links": {"forward": "ore_corridor"},
    },
    "ore_corridor": {
        "name": _("Каменный коридор"),
        "background": "images/locations/dungeons/plain_forward.png",
        "color": "#172E35",
        "map_pos": (130, 402),
        "links": {"forward": "inner_passage", "back": "entrance"},
        "enemy": "cave_bat",
        "blocks": ("forward",),
        "finding": "ore_vein",
    },
    "inner_passage": {
        "name": _("Внутренний проход"),
        "background": "images/locations/dungeons/plain_forward.png",
        "color": "#263740",
        "map_pos": (130, 264),
        "links": {"forward": "guardian_hall", "back": "ore_corridor"},
    },
    "guardian_hall": {
        "name": _("Зал мини-босса"),
        "background": "images/locations/starter_cave_guardian_hall.png",
        "color": "#252731",
        "map_pos": (130, 126),
        "links": {"back": "inner_passage"},
        "enemy": "stone_guardian",
        "boss": True,
        "finding": "guardian_chest",
    },
}

# Finding ID, base weight, and added weight per difficulty above the first.
define starter_cave_finding_weights = (
    ("ore_vein", 20, 0), ("tin_vein", 15, 0),
    ("coin_purse", 18, 0), ("travelers_skeleton", 5, 6),
    ("health_stash", 8, 1), ("mana_stash", 8, 1),
    ("trapped_bundle", 8, 2), ("common_chest", 8, 2),
)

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
    "tin_vein": {
        "notice": _("Обнаружена оловянная жила"),
        "description": _("В стене видны светлые прожилки олова."),
        "depleted_text": _("Жила исчерпана."),
        "action": _("Добыть руду"),
        "tool": "pickaxe",
        "tool_required": _("Нужна кирка"),
        "item": "tin_ore", "amount": 2, "energy": 1,
        "map_icon": "ore_vein.png",
        "danger": "trap", "chance": 10,
    },
    "coin_purse": {
        "notice": _("Найден кошелёк"),
        "description": _("На земле лежит потёртый кошелёк."),
        "depleted_text": _("Кошелёк пуст."),
        "action": _("Подобрать кошелёк"),
        "gold": 1, "energy": 0, "map_icon": "purse.png",
    },
    "travelers_skeleton": {
        "notice": _("Найден скелет путешественника"),
        "description": _("У стены лежат кости. Рядом виднеется дорожная сумка."),
        "depleted_text": _("Сумка осмотрена."),
        "action": _("Обыскать сумку"),
        "item": "health_potion", "amount": 1, "gold": 2, "energy": 0,
        "map_icon": "skeleton.png", "danger": "trap", "chance": 20,
    },
    "health_stash": {
        "notice": _("Найдено зелье здоровья"),
        "description": _("В нише стоит флакон с зельем здоровья."),
        "depleted_text": _("Ниша пуста."),
        "action": _("Взять зелье"),
        "item": "health_potion", "amount": 1, "energy": 0, "map_icon": "potion.png",
    },
    "mana_stash": {
        "notice": _("Найдено зелье маны"),
        "description": _("В нише стоит флакон с зельем маны."),
        "depleted_text": _("Ниша пуста."),
        "action": _("Взять зелье"),
        "item": "mana_potion", "amount": 1, "energy": 0, "map_icon": "potion.png",
    },
    "trapped_bundle": {
        "notice": _("Найден свёрток"),
        "description": _("В углу кто-то оставил свёрток."),
        "depleted_text": _("Ловушка обезврежена."),
        "action": _("Развернуть свёрток"),
        "energy": 0, "map_icon": "bundle.png", "danger": "trap", "chance": 100,
    },
    "common_chest": {
        "name": _("Обычный сундук"),
        "notice": _("Найден сундук"),
        "description": _("На полу стоит небольшой деревянный сундук."),
        "depleted_text": _("Сундук осмотрен."),
        "action": _("Открыть сундук"),
        "loot_profile": "common_cave_chest", "energy": 0, "map_icon": "chest.png",
        "danger": "mimic", "chance": 12, "lock": {"rarity": "common"},
    },
    "guardian_chest": {
        "name": _("Сундук Стража"),
        "notice": _("Найден сундук"),
        "description": _("У стены стоит старый сундук."),
        "depleted_text": _("Сундук осмотрен."),
        "action": _("Открыть сундук"),
        "loot_profile": "guardian_chest", "energy": 0,
        "map_icon": "chest.png",
        "danger": "mimic", "chance": 20,
        "lock": {"rarity": "uncommon", "key": "guardian_chest_key"},
    },
    "basalt_chest": {
        "name": _("Сундук голема"),
        "notice": _("Найден сундук"),
        "description": _("У дальней стены стоит сундук базальтового голема."),
        "depleted_text": _("Сундук осмотрен."),
        "action": _("Открыть сундук"),
        "loot_profile": "guardian_chest", "energy": 0, "map_icon": "chest.png",
        "art_name": "guardian_chest",
        "danger": "mimic", "chance": 20,
        "lock": {"rarity": "uncommon", "key": "guardian_chest_key"},
    },
}

default starter_cave_state = starter_cave_initial_state()
default starter_cave_run = None
default starter_cave_waiting_loot = {}

init python:
    from heapq import heappop, heappush
    import re

    def starter_cave_initial_state():
        return {"room": "entrance", "defeated": (), "bypassed": (), "findings": {},
                "hazards": {}, "locks": {}, "chests": {}, "completed": False}

    def starter_cave_room_count(difficulty, level):
        return 4 * difficulty + 2 * min(8, (max(1, level) - 1) // 2)

    def starter_cave_difficulty():
        return starter_cave_state.get("difficulty", 1)

    def starter_cave_current_rooms():
        return starter_cave_state.get("rooms", starter_cave_rooms)

    def starter_cave_generate_rooms(difficulty, level, two_bosses=False):
        rooms = {
            room_id: dict(room, links=room["links"].copy())
            for room_id, room in starter_cave_rooms.items()
        }
        extra_rooms = starter_cave_room_count(difficulty, level) - len(rooms)
        if difficulty > 1:
            return starter_cave_add_routes(rooms, difficulty, extra_rooms, two_bosses)
        pairs = extra_rooms // 2
        available = [enemy_id for enemy_id, enemy in deep_cave_enemies.items()
                     if enemy["depth"] <= difficulty]
        encounters = []
        previous = "inner_passage"
        for index in range(pairs):
            row = 264 - (index + 1) * 138
            corridor = "depth_{}".format(index)
            side = "alcove_{}".format(index)
            horizontal = "left" if index % 2 else "right"
            opposite = "right" if horizontal == "left" else "left"
            if len(encounters) < 2:
                encounters = available[:]
                renpy.random.shuffle(encounters)
            rooms[previous]["links"]["forward"] = corridor
            rooms[corridor] = {
                "name": _("Глубокий проход"), "map_pos": (130, row),
                "background": "images/locations/dungeons/plain_forward_{}.png".format(horizontal), "color": "#263740",
                "links": {"back": previous, horizontal: side},
                "enemy": encounters.pop(), "blocks": ("forward",), "searchable": True,
            }
            rooms[side] = {
                "name": _("Боковая пещера"),
                "map_pos": (130 + (-168 if horizontal == "left" else 168), row),
                "background": "images/locations/dungeons/plain_{}.png".format(opposite), "color": "#252731",
                "links": {opposite: corridor}, "enemy": encounters.pop(), "searchable": True,
            }
            previous = corridor
        rooms[previous]["links"]["forward"] = "guardian_hall"
        rooms["guardian_hall"]["links"]["back"] = previous
        rooms["guardian_hall"]["map_pos"] = (130, 126 - pairs * 138)
        return rooms

    def starter_cave_link_rooms(rooms, source, destination):
        x, y = rooms[source]["map_pos"]
        next_x, next_y = rooms[destination]["map_pos"]
        if x == next_x:
            direction = "forward" if next_y < y else "back"
        else:
            direction = "left" if next_x < x else "right"
        reverse = starter_cave_opposite[direction]
        rooms[source]["links"][direction] = destination
        rooms[destination]["links"][reverse] = source
        rooms[destination].setdefault("retreat", reverse)
        if rooms[source].get("searchable"):
            rooms[source]["blocks"] = (direction,)

    def starter_cave_add_routes(rooms, difficulty, extra_rooms, two_bosses):
        sides = ("left", "right") if difficulty == 3 or two_bosses else (renpy.random.choice(("left", "right")),)
        if difficulty == 2 and two_bosses:
            lengths = {"left": 2, "right": 2}
            if extra_rooms > 4:
                lengths[renpy.random.choice(sides)] += 2
        elif difficulty == 2:
            lengths = {"forward": 1, sides[0]: 3}
        else:
            short_side, long_side = renpy.random.sample(sides, 2)
            lengths = ({"forward": 3, short_side: 2, long_side: 3} if two_bosses
                       else {"forward": 1, short_side: 3, long_side: 4})
        directions = tuple(lengths)
        remaining = extra_rooms - sum(lengths.values())
        for index in range(remaining):
            lengths[directions[index % len(directions)]] += 1

        split = "inner_passage"
        x, y = rooms[split]["map_pos"]
        # Each lane ends on the same map row. Leave space for the largest lane.
        rows = max(length + 1 if direction == "forward" else length - 1
                   for direction, length in lengths.items())
        depth = rows * 138
        guardian = rooms.pop("guardian_hall")
        rooms[split]["links"].pop("forward")
        junction = "boss_junction" if two_bosses else "guardian_hall"
        junction_room = {"name": _("Развилка у залов боссов"), "color": "#263740"} if two_bosses else guardian
        rooms[junction] = dict(junction_room, map_pos=(x, y - depth), links={})

        side_rooms = {"left": "guardian_hall", "right": "basalt_hall"}
        if two_bosses:
            for side, boss_id in side_rooms.items():
                wing_x = x + (-168 if side == "left" else 168)
                rooms[boss_id] = dict(guardian, map_pos=(wing_x, y - depth), links={})
            rooms["basalt_hall"].update(name=_("Зал базальтового голема"),
                                        enemy="basalt_construct", finding="basalt_chest")

        available = [enemy_id for enemy_id, enemy in deep_cave_enemies.items()
                     if enemy["depth"] <= difficulty and (not two_bosses or enemy_id != "basalt_construct")]
        encounters = []
        # Side lanes in a two-boss cave reach a boss before the junction.
        distances = {direction: length + (2 if two_bosses and direction == "forward"
                                             else 0 if two_bosses else 1)
                     for direction, length in lengths.items()}
        longest = max(distances.values())
        rooms[split]["route_risks"] = {direction: longest - distance for direction, distance in distances.items()}
        for direction, length in lengths.items():
            previous = split
            for index in range(length):
                if direction != "forward" and two_bosses and index == length - 1:
                    room_id = side_rooms[direction]
                else:
                    if not encounters:
                        encounters = available[:]
                        renpy.random.shuffle(encounters)
                    center = direction == "forward"
                    lane_x = x if center else x + (-168 if direction == "left" else 168)
                    lane_y = y - depth * (index + 1) // (length + 1) if center else y - depth * index // (length - 1)
                    prefix = "depth" if center else direction + "_passage"
                    room_id = "{}_{}".format(prefix, index)
                    rooms[room_id] = {
                        "name": _("Глубокий проход"), "map_pos": (lane_x, lane_y),
                        "color": "#263740", "links": {}, "enemy": encounters.pop(), "searchable": True,
                        "route_risk": rooms[split]["route_risks"][direction],
                    }
                starter_cave_link_rooms(rooms, previous, room_id)
                previous = room_id
            starter_cave_link_rooms(rooms, previous, junction)
        for room_id, room in rooms.items():
            if room.get("searchable") or room_id in (split, "boss_junction"):
                exits = "_".join(direction for direction in ("forward", "left", "right") if direction in room["links"])
                room["background"] = "images/locations/dungeons/plain_{}.png".format(exits or "dead_end")
        return rooms

    def starter_cave_roll_findings(difficulty, rooms=None):
        layout = {}
        pool = list(starter_cave_finding_weights)
        candidates = [("ore_corridor", 72), ("inner_passage", 56)]
        if rooms:
            candidates.extend((room_id, 58) for room_id, room in rooms.items() if room.get("searchable"))
        for room_id, chance in candidates:
            if not pool:
                break
            if renpy.random.randrange(100) >= min(95, chance + 10 * (difficulty - 1)):
                continue
            weights = [base + bonus * (difficulty - 1) for _, base, bonus in pool]
            finding_id = renpy.random.choices([entry[0] for entry in pool], weights=weights)[0]
            layout[room_id] = finding_id
            vein = finding_id in ("ore_vein", "tin_vein")
            pool = [entry for entry in pool if entry[0] != finding_id
                    and not (vein and entry[0] in ("ore_vein", "tin_vein"))]
        return layout

    def starter_cave_room_finding(room_id):
        layout = starter_cave_state.get("layout")
        room = starter_cave_current_rooms()[room_id]
        if layout is not None and (room.get("searchable") or room_id in ("ore_corridor", "inner_passage")):
            return layout.get(room_id)
        return room.get("finding")

    def starter_cave_migrate_locks():
        if "locks" not in starter_cave_state:
            # Previously discovered chests were already accessible in older saves.
            starter_cave_state["locks"] = {
                finding_id: {"is_locked": False}
                for finding_id in starter_cave_state["findings"]
                if starter_cave_findings.get(finding_id, {}).get("lock")
            }
            if starter_cave_state["completed"]:
                lockpicking_unlock(starter_cave_state["locks"], "guardian_chest")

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
        enemy_id = starter_cave_current_rooms()[room_id].get("enemy")
        if (room_id in starter_cave_state["defeated"]
                or ("rooms" not in starter_cave_state and enemy_id in starter_cave_state["defeated"])):
            return None
        return enemy_id

    def starter_cave_room_blocker(room_id):
        enemy_id = starter_cave_room_enemy(room_id)
        if starter_cave_enemy_aggressive(enemy_id, room_id):
            return enemy_id
        bypassed = starter_cave_state.get("bypassed", ())
        return None if (room_id in bypassed or ("rooms" not in starter_cave_state and enemy_id in bypassed)) else enemy_id

    def starter_cave_enemy_aggressive(enemy_id, room_id=None):
        if not enemy_id:
            return False
        support = starter_cave_current_rooms()[room_id].get("group_support", ()) if room_id is not None else ()
        return any(dungeon_enemies[member].get("aggressive", False) for member in (enemy_id,) + support)

    def starter_cave_can_move(room_id, direction):
        room = starter_cave_current_rooms()[room_id]
        if direction not in room["links"]:
            return False
        blocker = starter_cave_room_blocker(room_id)
        if starter_cave_enemy_aggressive(blocker, room_id):
            previous = starter_cave_state.get("entry_from") if starter_cave_state["room"] == room_id else None
            if previous in room["links"].values():
                return room["links"][direction] == previous
            retreat = room.get("retreat", "back")
            if retreat in room["links"]:
                return direction == retreat
        return not (blocker and direction in room.get("blocks", ()))

    def starter_cave_move(destination):
        room_id = starter_cave_state["room"]
        for direction, target in starter_cave_current_rooms()[room_id]["links"].items():
            if target == destination and starter_cave_can_move(room_id, direction):
                previous_background = starter_cave_background_path(room_id)
                starter_cave_roll_room_background(destination, previous_background)
                starter_cave_state["entry_from"] = room_id
                starter_cave_state["room"] = destination
                break

    def starter_cave_enter(difficulty=1):
        global starter_cave_run, starter_cave_state
        if difficulty not in starter_cave_difficulties or not dungeon_can_enter() or not energy_spend(starter_cave_entry_cost):
            return False
        squad_begin_expedition()
        starter_cave_run = {"period": game_calendar["time_of_day"], "gold": 0, "loot": {}}
        starter_cave_state = starter_cave_initial_state()
        two_bosses = difficulty > 1 and renpy.random.randrange(100) < starter_cave_two_boss_chance
        rooms = starter_cave_generate_rooms(difficulty, player.get("level", 1), two_bosses)
        starter_cave_state.update(difficulty=difficulty, rooms=rooms,
                                  layout=starter_cave_roll_findings(difficulty, rooms))
        squad_generate_cave_packs(rooms, difficulty)
        starter_cave_roll_room_background(starter_cave_state["room"])
        return True

    def starter_cave_bypass(enemy_id):
        if player_talent("stealth") != "invisibility" or player["mp"] < training_invisibility_cost:
            return False
        room_id = starter_cave_state["room"]
        if not enemy_id or starter_cave_enemy_aggressive(enemy_id, room_id) or starter_cave_room_blocker(room_id) != enemy_id:
            return False
        change_player_mp(-training_invisibility_cost)
        starter_cave_state["bypassed"] = starter_cave_state.get("bypassed", ()) + (starter_cave_state["room"],)
        return True

    def starter_cave_route(current_room):
        if player_talent("cat") != "instinct" or starter_cave_state["completed"]:
            return ()
        pending = [(0, (current_room,))]
        visited = set()
        rooms = starter_cave_current_rooms()
        while pending:
            cost, path = heappop(pending)
            room_id = path[-1]
            if room_id in visited:
                continue
            visited.add(room_id)
            if rooms[room_id].get("boss") and starter_cave_room_enemy(room_id):
                return path
            for destination in rooms[room_id]["links"].values():
                enemy = starter_cave_room_blocker(destination)
                risk = rooms[destination].get("route_risk")
                members = (enemy,) + rooms[destination].get("group_support", ()) if enemy else ()
                threat = sum(dungeon_enemy_stats(member, starter_cave_difficulty(), risk)["level"] for member in members)
                finding_id = starter_cave_room_finding(destination)
                loot = 0
                if finding_id and starter_cave_state["findings"].get(finding_id) != "depleted":
                    finding = starter_cave_findings[finding_id]
                    profile_id = finding.get("loot_profile")
                    loot = chest_loot_profiles[profile_id]["item_budget"][0] // 4 if profile_id else finding.get("amount", 0) + finding.get("gold", 0)
                heappush(pending, (cost + max(1, 4 + threat * 2 - loot), path + (destination,)))
        return ()

    def starter_cave_boss_progress():
        bosses = [room_id for room_id, room in starter_cave_current_rooms().items() if room.get("boss")]
        return sum(starter_cave_room_enemy(room_id) is None for room_id in bosses), len(bosses)

    def starter_cave_win(room_id):
        room = starter_cave_current_rooms()[room_id]
        enemy_id = starter_cave_room_enemy(room_id)
        if not enemy_id:
            return
        starter_cave_state["defeated"] += (room_id,)
        if room.get("boss"):
            if enemy_id != "stone_guardian":
                nyra_record_stat("other_bosses")
            defeated_bosses, total_bosses = starter_cave_boss_progress()
            starter_cave_state["completed"] = defeated_bosses == total_bosses
            key = starter_cave_findings.get(room.get("finding"), {}).get("lock", {}).get("key")
            if key and not inventory_has(key):
                inventory_add(key)
        starter_cave_award_enemy(enemy_id, room.get("boss", False))

    def starter_cave_reserved_gear():
        reserved = {**starter_cave_waiting_loot, **starter_cave_run["loot"]}
        for chest in starter_cave_state.get("chests", {}).values():
            reserved.update(chest["items"])
        return reserved

    def starter_cave_award_enemy(enemy_id, boss=False):
        enemy = dungeon_enemies[enemy_id]
        difficulty = starter_cave_difficulty()
        gold = enemy.get("gold", training_gold_range[0])
        xp = enemy.get("xp", training_victory_xp)
        starter_cave_run["gold"] += gold
        loot = starter_cave_run["loot"]
        spoils = enemy.get("loot", {}).copy()
        spoils.update(dungeon_roll_material(enemy_id, difficulty))
        if boss:
            level = dungeon_enemy_stats(enemy_id, difficulty)["level"]
            spoils.update(dungeon_roll_equipment(difficulty, level, boss=True, reserved=starter_cave_reserved_gear()))
        spoils.update(kitchen_roll_scroll((25 + 5 * difficulty) if boss else (10 + 4 * difficulty), starter_cave_reserved_gear()))
        for item_id, amount in spoils.items():
            loot[item_id] = loot.get(item_id, 0) + amount
        dungeon_reward_victory(enemy_id, xp, gold, spoils)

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
        for chest in starter_cave_state.get("chests", {}).values():
            for item_id, amount in chest["items"].items():
                run["loot"][item_id] = run["loot"].get(item_id, 0) + amount
        for item_id, amount in run["loot"].items():
            starter_cave_waiting_loot[item_id] = starter_cave_waiting_loot.get(item_id, 0) + amount
        return run["gold"], starter_cave_collect_loot()

    def starter_cave_discover(finding_id):
        if finding_id is None:
            room_id = starter_cave_state["room"]
            searched = starter_cave_state.get("empty_searched", ())
            starter_cave_state["empty_searched"] = searched + (room_id,)
            return _("Здесь ничего нет.")
        finding = starter_cave_findings[finding_id]
        if finding_id not in starter_cave_state["findings"]:
            starter_cave_state["findings"][finding_id] = "found"
            if renpy.random.randrange(100) < finding.get("chance", 0):
                starter_cave_state.setdefault("hazards", {})[finding_id] = finding["danger"]
            renpy.notify(finding["notice"])
        if player_talent("cat") == "cat_vision":
            hazard = starter_cave_state.get("hazards", {}).get(finding_id)
            if hazard == "trap":
                return _("Кошачий взгляд замечает ловушку.")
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
        tool = finding.get("tool")
        hazard = starter_cave_state.get("hazards", {}).get(finding_id)
        if hazard:
            starter_cave_state["findings"][finding_id] = "depleted"
            if finding["energy"]:
                energy_spend(finding["energy"])
            if hazard == "trap":
                if tool and inventory_use_tool(tool) == 0:
                    renpy.notify(_("Кирка сломалась."))
                change_player_hp(-12)
                return "trap"
            return "mimic"
        if finding.get("loot_profile"):
            starter_cave_open_chest(finding_id, finding)
            return
        item_id = finding.get("item")
        amount = finding.get("amount", 0)
        uses_left = None
        if tool:
            yields = starter_cave_state.setdefault("mining_yields", {})
            if finding_id not in yields:
                bonus = int(renpy.random.random() < 0.1)
                loot_bonus = daily_food_bonuses.get("loot", 0)
                extra = int(bool(loot_bonus) and renpy.random.randrange(100) < loot_bonus)
                yields[finding_id] = renpy.random.randint(1, 2) + bonus + extra
            amount = yields[finding_id]
            uses_left = inventory_use_tool(tool, item_id, amount)
            if uses_left is None:
                renpy.notify(_("В сумке нет места для находки."))
                return
            nyra_record_stat("ore_mined", amount)
        elif item_id and not inventory_add(item_id, amount):
            renpy.notify(_("В сумке нет места для находки."))
            return
        if finding["energy"]:
            energy_spend(finding["energy"])
        gold = finding.get("gold", 0)
        starter_cave_run["gold"] += gold
        starter_cave_state["findings"][finding_id] = "depleted"
        messages = []
        if item_id:
            message = renpy.translate_string(_("Получено: {item} ×{amount}."))
            name = renpy.translate_string(item_database[item_id]["name"])
            messages.append(message.format(item=name, amount=amount))
        if uses_left == 0:
            messages.append(renpy.translate_string(_("Кирка сломалась.")))
        if gold:
            messages.append(renpy.translate_string(_("Золото: {amount}")).format(amount=gold))
        if messages:
            renpy.notify(" · ".join(messages))

    def starter_cave_open_chest(finding_id, finding):
        chests = starter_cave_state.setdefault("chests", {})
        if finding_id not in chests:
            room = starter_cave_current_rooms()[starter_cave_state["room"]]
            guardian = dungeon_enemies.get(room.get("enemy"), {})
            contents = chest_loot_generate(
                chest_loot_profiles[finding["loot_profile"]],
                guardian.get("level", 0), player.get("level", 1), starter_cave_difficulty(),
                finding.get("lock", {}).get("rarity"), calendar_elapsed_days(),
            )
            difficulty = starter_cave_difficulty()
            level = max(guardian.get("level", 0), player.get("level", 1) + difficulty - 1)
            contents["items"].update(dungeon_roll_equipment(difficulty, level, reserved=starter_cave_reserved_gear()))
            if renpy.random.randrange(100) < 30 + daily_food_bonuses.get("loot", 0):
                ingredient = renpy.random.choice(("blueberries", "walnuts", "dried_mushrooms", "honey", "bread"))
                contents["items"][ingredient] = contents["items"].get(ingredient, 0) + 1
            for material_roll in range(2 if guardian else 1):
                material, amount = dungeon_roll_forge_material(difficulty)
                contents["items"][material] = contents["items"].get(material, 0) + amount
            contents["items"].update(kitchen_roll_scroll(20 + 6 * difficulty, starter_cave_reserved_gear()))
            chests[finding_id] = contents
            nyra_record_stat("chests_opened")

        contents = chests[finding_id]
        gold, items = chest_loot_take(contents)
        starter_cave_run["gold"] += gold
        messages = []
        if gold:
            messages.append(renpy.translate_string(_("Золото: {amount}")).format(amount=gold))
        if items:
            message = renpy.translate_string(_("Добыча вылазки: {loot}"))
            names = ("{} ×{}".format(renpy.translate_string(item_database[item_id]["name"]), amount)
                     for item_id, amount in items.items())
            messages.append(message.format(loot=", ".join(names)))
        if contents["items"]:
            messages.append(renpy.translate_string(_("В сумке нет места для находки.")))
        else:
            starter_cave_state["findings"][finding_id] = "depleted"
        if messages:
            renpy.notify(" · ".join(messages))

    def starter_cave_restore_profile_counts():
        nyra_adventure_stats.setdefault("chests_opened", len(starter_cave_state.get("chests", {})))
        defeated = starter_cave_state.get("defeated", ())
        other_bosses = sum(room.get("boss", False) and room.get("enemy") != "stone_guardian" and room_id in defeated
                           for room_id, room in starter_cave_current_rooms().items())
        nyra_adventure_stats.setdefault("other_bosses", other_bosses)

    config.after_load_callbacks.append(starter_cave_restore_profile_counts)

    def starter_cave_room_background(room_id, room):
        if starter_cave_room_finding(room_id) in ("ore_vein", "tin_vein"):
            return "images/locations/starter_cave_ore_corridor.png"
        return room["background"]

    def starter_cave_background_variants(background, files):
        stem, extension = background.rsplit(".", 1)
        suffixes = {suffix for group in location_period_suffixes.values() for suffix in group if suffix}
        period = "(?:" + "|".join(sorted(suffixes)) + ")?"
        pattern = re.compile(re.escape(stem) + r"(_[0-9]+)?" + period + r"\." + re.escape(extension))
        matches = {match.group(1) or "" for filename in files
                   for match in (pattern.fullmatch(filename),) if match}
        return tuple(stem + suffix + "." + extension for suffix in sorted(matches))

    def starter_cave_choose_background(choices, previous, period):
        alternatives = tuple(choice for choice in choices if location_background_file(choice, period) != previous)
        candidates = alternatives or choices
        return renpy.random.choice(candidates) if len(candidates) > 1 else candidates[0]

    def starter_cave_roll_room_background(room_id, previous=None):
        room = starter_cave_current_rooms()[room_id]
        background = starter_cave_room_background(room_id, room)
        choices = starter_cave_background_variants(background, renpy.list_files()) or (background,)
        period = game_calendar["time_of_day"]
        chosen = starter_cave_choose_background(choices, previous, period)
        starter_cave_state.setdefault("backgrounds", {})[room_id] = chosen
        return chosen

    def starter_cave_background_path(room_id):
        room = starter_cave_current_rooms()[room_id]
        background = starter_cave_room_background(room_id, room)
        chosen = starter_cave_state.get("backgrounds", {}).get(room_id)
        if chosen is None:
            chosen = starter_cave_roll_room_background(room_id)
        period = game_calendar["time_of_day"]
        return location_background_file(chosen, period) or location_background_file(background, period)

    def starter_cave_backdrop(room_id):
        room = starter_cave_current_rooms()[room_id]
        path = starter_cave_background_path(room_id)
        return Transform(path, xysize=(config.screen_width, config.screen_height)) if path else Solid(room["color"])
