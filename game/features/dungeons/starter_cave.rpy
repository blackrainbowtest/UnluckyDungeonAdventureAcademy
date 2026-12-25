default starter_cave_state = starter_cave_initial_state()
default starter_cave_run = None
default starter_cave_waiting_loot = {}

init python:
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
                "background": "images/locations/dungeons/plain_forward_{}.webp".format(horizontal), "color": "#263740",
                "links": {"back": previous, horizontal: side},
                "enemy": encounters.pop(), "blocks": ("forward",), "searchable": True,
            }
            rooms[side] = {
                "name": _("Боковая пещера"),
                "map_pos": (130 + (-168 if horizontal == "left" else 168), row),
                "background": "images/locations/dungeons/plain_{}.webp".format(opposite), "color": "#252731",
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
                room["background"] = "images/locations/dungeons/plain_{}.webp".format(exits or "dead_end")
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

    def starter_cave_finding_locked(finding_id):
        return bool(starter_cave_findings[finding_id].get("lock")
                    and lockpicking_is_locked(starter_cave_state["locks"], finding_id))

    def starter_cave_use_chest_key(finding_id):
        key = starter_cave_findings[finding_id].get("lock", {}).get("key")
        if not key or not starter_cave_finding_locked(finding_id) or not inventory_remove(key):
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
        if starter_cave_state.get("sneak",{}).get(room_id):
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
                visited = starter_cave_run.setdefault("visited",["entrance"])
                if destination not in visited:
                    visited.append(destination)
                    quest_event("room",destination)
                    if (len(visited)-1)%4==0:
                        _coins, items = exploration_loot("explore",(),difficulty=starter_cave_difficulty(),bonus=True)
                        for key,n in items.items():
                            bag = starter_cave_run["loot"]
                            bag[key] = bag.get(key,0)+n
                            renpy.notify(_("Исследование") + " · " + forge_item_name(key))
                sneak = starter_cave_state.setdefault("sneak",{})
                if destination not in sneak and not starter_cave_current_rooms()[destination].get("boss"):
                    sneak[destination] = gear_roll(equipment_bonus("stealth"))
                break

    def starter_cave_enter(difficulty=1):
        global starter_cave_run, starter_cave_state
        if (difficulty not in starter_cave_difficulties or not guild_cave_difficulty_allowed(difficulty)
                or not dungeon_can_enter() or not energy_spend(starter_cave_entry_cost)):
            return False
        squad_begin_expedition()
        starter_cave_run = {"period": game_calendar["time_of_day"], "gold": 0, "loot": {}}
        starter_cave_run["pressure"] = squad_gear_pressure(squad_members)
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

    def starter_cave_boss_progress():
        bosses = [room_id for room_id, room in starter_cave_current_rooms().items() if room.get("boss")]
        return sum(starter_cave_room_enemy(room_id) is None for room_id in bosses), len(bosses)

    def starter_cave_win(room_id):
        global starter_cave_medium_cleared
        room = starter_cave_current_rooms()[room_id]
        enemy_id = starter_cave_room_enemy(room_id)
        if not enemy_id:
            return
        starter_cave_state["defeated"] += (room_id,)
        if room.get("boss"):
            quest_event("boss", enemy_id)
            if enemy_id != "stone_guardian":
                nyra_record_stat("other_bosses")
            defeated_bosses, total_bosses = starter_cave_boss_progress()
            starter_cave_state["completed"] = defeated_bosses == total_bosses
            if starter_cave_state["completed"]:
                if starter_cave_difficulty() == 2:
                    starter_cave_medium_cleared = True
                quest_event("dungeon", "starter_cave")
            key = starter_cave_findings.get(room.get("finding"), {}).get("lock", {}).get("key")
            if key and renpy.random.randrange(100) < starter_cave_boss_key_drop_chance:
                inventory_add(key)
        starter_cave_award_enemy(enemy_id, room.get("boss", False))

    def starter_cave_reserved_gear():
        reserved = {**starter_cave_waiting_loot, **starter_cave_run["loot"]}
        for chest in starter_cave_state.get("chests", {}).values():
            reserved.update(chest["items"])
        return reserved

    def starter_cave_capture_rewards(battle):
        # Спутники и Найра получают награду за тех же врагов даже при повышении уровня между выдачами.
        starter_cave_run["victory_rewards"] = {
            u["entity"]: {k:u["data"][k] for k in ("level","xp","gold")}
            for u in battle.units.values() if u["side"]=="enemy" and not u["hp"]
        }

    def starter_cave_award_enemy(enemy_id, boss=False):
        enemy = dungeon_enemies[enemy_id].copy()
        reward = starter_cave_run.get("victory_rewards",{}).get(enemy_id)
        enemy.update(reward or dungeon_enemy_stats(enemy_id,starter_cave_difficulty()))
        difficulty = starter_cave_difficulty()
        gold = enemy.get("gold", training_gold_range[0])
        xp = enemy.get("xp", training_victory_xp)
        starter_cave_run["gold"] += gold
        loot = starter_cave_run["loot"]
        spoils = enemy.get("loot", {}).copy()
        level = enemy["level"]
        if boss:
            alchemy_learn("mist")
        profile = "boss" if boss else enemy.get("loot_rank","normal")
        budget = max(power_resource_base[2],loot_budget(profile,level,difficulty))
        for material,n in dungeon_roll_material(enemy_id,difficulty,budget).items():
            spoils[material] = spoils.get(material,0)+n
            budget -= n*resource_vp(material)
        spoils.update(dungeon_roll_equipment(difficulty, level, boss=boss, reserved=starter_cave_reserved_gear(),
            pending=starter_cave_run.setdefault("gear",{}),profile=profile,remaining=budget))
        spoils.update(kitchen_roll_scroll((25 + 5 * difficulty) if boss else (10 + 4 * difficulty), starter_cave_reserved_gear()))
        for item_id, amount in spoils.items():
            loot[item_id] = loot.get(item_id, 0) + amount
        dungeon_reward_victory(enemy_id, xp, gold, spoils)

    def starter_cave_collect_loot():
        collected = 0
        for item_id, amount in list(starter_cave_waiting_loot.items()):
            delivered = dungeon_deliver_item(item_id, amount,cave_gear_queue)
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
        inventory_gain_gold(run["gold"])
        for chest in starter_cave_state.get("chests", {}).values():
            for key,entries in chest.get("gear",{}).items():
                run.setdefault("gear",{}).setdefault(key,[]).extend(entries)
            for item_id, amount in chest["items"].items():
                run["loot"][item_id] = run["loot"].get(item_id, 0) + amount
            chest["items"].clear()
            chest.get("gear",{}).clear()
        for key,entries in run.get("gear",{}).items():
            cave_gear_queue.setdefault(key,[]).extend(entries)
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

    def starter_cave_noticed_trap(finding_id):
        return (player_talent("stealth") == "observation"
                and starter_cave_state["findings"].get(finding_id) == "found"
                and starter_cave_state.get("hazards", {}).get(finding_id) == "trap"
                and not starter_cave_finding_problem(finding_id))

    def starter_cave_harvest(finding_id):
        if not starter_cave_run or starter_cave_state["findings"].get(finding_id)=="depleted":
            return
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
            return starter_cave_open_chest(finding_id, finding)
        item_id = finding.get("item")
        amount = finding.get("amount", 0)
        uses_left = None
        gold = finding.get("gold",0)
        if tool:
            yields = starter_cave_state.setdefault("mining_yields", {})
            if finding_id not in yields:
                bonus = int(gear_roll(10+equipment_bonus("mining_bonus")))
                loot_bonus = daily_food_bonuses.get("loot", 0)
                extra = int(bool(loot_bonus) and renpy.random.randrange(100) < loot_bonus)
                yields[finding_id] = renpy.random.randint(1, 2) + bonus + extra
            item_id,amount = loot_resource((item_id,),"ore",loot_budget("ore",player["level"],starter_cave_difficulty()),yields[finding_id])
            if not item_id:
                return
            uses_left = inventory_use_tool(tool, item_id, amount)
            if uses_left is None:
                renpy.notify(_("В сумке нет места для находки."))
                return
            nyra_record_stat("ore_mined", amount)
            quest_event("gather", item_id, amount)
        else:
            rolls = starter_cave_state.setdefault("cache_rolls",{})
            if finding_id not in rolls:
                pool = ((item_id,amount),) if item_id else ()
                rolls[finding_id] = exploration_loot("cache",pool,gold,starter_cave_difficulty(),True)
            gold,items = rolls[finding_id]
            if not inventory_can_exchange({},items):
                renpy.notify(_("В сумке нет места для находки."))
                return
            for key,count in items.items():
                inventory_add(key,count)
            if item_id:
                amount = items.get(item_id,0)
        if finding["energy"]:
            energy_spend(finding["energy"])
        starter_cave_run["gold"] += gold
        starter_cave_state["findings"][finding_id] = "depleted"
        messages = []
        if not tool:
            messages.extend("{} ×{}".format(forge_item_name(k),n) for k,n in items.items())
        elif item_id:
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
            alchemy_learn("rose")
            room = starter_cave_current_rooms()[starter_cave_state["room"]]
            guardian = dungeon_enemies.get(room.get("enemy"), {})
            contents = chest_loot_generate(
                chest_loot_profiles[finding["loot_profile"]],
                guardian.get("level", 0), player.get("level", 1), starter_cave_difficulty(),
                finding.get("lock", {}).get("rarity"), calendar_elapsed_days(),
            )
            difficulty = starter_cave_difficulty()
            level = max(guardian.get("level", 0), player.get("level", 1) + difficulty - 1)
            budget = max(0,loot_budget("chest",level,difficulty)-sum(resource_vp(k)*v for k,v in contents["items"].items()))
            contents["items"].update(dungeon_roll_equipment(difficulty, level, reserved=starter_cave_reserved_gear(),pending=contents.setdefault("gear",{}),profile="chest",remaining=budget))
            budget -= sum(d["reference_vp"] for entries in contents["gear"].values() for d in entries)
            if renpy.random.randrange(100) < 30 + daily_food_bonuses.get("loot", 0):
                ingredient = renpy.random.choice(("blueberries", "walnuts", "dried_mushrooms", "honey", "bread"))
                if power_available(ingredient,"chest") and resource_vp(ingredient)<=budget:
                    contents["items"][ingredient] = contents["items"].get(ingredient, 0) + 1
                    budget -= resource_vp(ingredient)
            for material_roll in range(2 if guardian else 1):
                material, amount = dungeon_roll_forge_material(difficulty,remaining=budget)
                if not material:
                    break
                budget -= resource_vp(material)*amount
                contents["items"][material] = contents["items"].get(material, 0) + amount
            contents["items"].update(kitchen_roll_scroll(20 + 6 * difficulty, starter_cave_reserved_gear()))
            chests[finding_id] = contents
            nyra_record_stat("chests_opened")
            quest_event("chest", finding_id)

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

        return ("chest", gold, items)
