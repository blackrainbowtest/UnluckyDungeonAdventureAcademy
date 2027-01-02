default first_cave_clears = set()
default starter_cave_state = starter_cave_initial_state()
default starter_cave_run = None
default cave_last_easy_opener = None
default starter_cave_waiting_loot = {}

init python:
    import re

    def starter_cave_initial_state():
        return {"room": "entrance", "defeated": (), "bypassed": (), "findings": {},
                "hazards": {}, "locks": {}, "chests": {}, "completed": False}

    def starter_cave_room_count(difficulty, level):
        return 4 * difficulty + 2 * min(8, (max(1, level) - 1) // 2)

    def cave_room_range(difficulty,level):
        low = starter_cave_room_count(difficulty,level)
        return low,low+2+difficulty

    def starter_cave_difficulty():
        return starter_cave_state.get("difficulty", 1)

    def starter_cave_current_rooms():
        return starter_cave_state.get("rooms", starter_cave_rooms)

    def cave_neighbors(cell):
        x,y = cell
        return ((x,y-1),(x-1,y),(x+1,y),(x,y+1))

    def cave_grow(count):
        # Keep the teaching corridor; every new cell must have exactly one parent.
        start = (0,0)
        parents = {start:None, (0,-1):start, (0,-2):(0,-1)}
        depth = {start:0, (0,-1):1, (0,-2):2}
        radius = 4
        while len(parents) < count:
            shoots = []
            for parent in parents:
                for cell in cave_neighbors(parent):
                    if cell in parents or max(map(abs,cell)) > radius:
                        continue
                    if sum(n in parents for n in cave_neighbors(cell)) != 1:
                        continue
                    if len(parents) == 3 and parent != (0,-2):
                        continue
                    if len(parents) == 4 and parent != start:
                        continue
                    shoots.append((parent,cell))
            if not shoots:
                radius += 1
                continue
            # Prefer extending tips, but retain the chance of branching at older rooms.
            tips = [s for s in shoots if s[0] not in parents.values()]
            parent,cell = renpy.random.choice(tips if tips and renpy.random.random()<.55 else shoots)
            parents[cell] = parent
            depth[cell] = depth[parent]+1
        return parents,depth

    def starter_cave_generate_rooms(difficulty, level, two_bosses=False):
        parents,depth = cave_grow(renpy.random.randint(*cave_room_range(difficulty,level)))
        leaves = [p for p in parents if p not in parents.values()]
        renpy.random.shuffle(leaves)
        leaves.sort(key=lambda p:depth[p], reverse=True)
        names = {(0,0):"entrance",(0,-1):"ore_corridor",(0,-2):"inner_passage",leaves[0]:"guardian_hall"}
        if two_bosses and len(leaves)>1:
            names[leaves[1]] = "basalt_hall"
        # Keep both mandatory routes passable even without lockpicks.
        boss_path = set()
        for tip in leaves[:2 if two_bosses else 1]:
            while tip is not None:
                boss_path.add(tip)
                tip = parents[tip]
        available = [key for key,data in deep_cave_enemies.items() if data["depth"]<=difficulty
                     and not (two_bosses and key=="basalt_construct")]
        rooms = {}
        encounters = []
        if difficulty == 1:
            available.append("cave_bat")
            encounters = available[:]
            renpy.random.shuffle(encounters)
            if encounters[-1] == cave_last_easy_opener and len(encounters) > 1:
                other = renpy.random.randrange(len(encounters) - 1)
                encounters[-1], encounters[other] = encounters[other], encounters[-1]
        for i,cell in enumerate(parents):
            key = names.setdefault(cell,"depth_%d"%i)
            if key in starter_cave_rooms:
                room = dict(starter_cave_rooms[key])
                if difficulty == 1 and key == "ore_corridor":
                    room["enemy"] = encounters.pop()
            elif key=="basalt_hall":
                room = dict(starter_cave_rooms["guardian_hall"],name=_("Зал базальтового голема"),
                            enemy="basalt_construct", finding="basalt_chest")
            else:
                if not encounters:
                    encounters = available[:]
                    renpy.random.shuffle(encounters)
                room = dict(name=_("Сокровищница") if cell in leaves else _("Глубокий проход"),
                            color="#263740",searchable=True,enemy=encounters.pop(),
                            treasure=cell in leaves,route_risk=int(cell in leaves))
            room.update(links={},map_pos=(cell[0]*150,cell[1]*150),depth=depth[cell])
            rooms[key] = room
            if parents[cell] is not None:
                source = names[parents[cell]]
                starter_cave_link_rooms(rooms,source,key)
                if i>=3 and renpy.random.randrange(100)<10+5*difficulty:
                    room["locked_door"] = True
                    cave_roll_door(room, difficulty, cell in boss_path)
        for key,room in rooms.items():
            if room.get("enemy"):
                room["blocks"] = tuple(d for d in room["links"] if d!=room["retreat"])
            if key!="entrance" and not room.get("boss"):
                exits = "_".join(d for d in ("forward","left","right") if d in room["links"])
                room["background"] = "images/locations/dungeons/plain_%s.webp"%(exits or "dead_end")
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
        if room.get("extras"):
            keys = [room["finding"]] + room["extras"]
            return next((k for k in keys if starter_cave_state["findings"].get(k)=="found"),keys[0])
        if room.get("vault"):
            return next((k for k in room["vault"] if starter_cave_state["findings"].get(k)=="found"),room["vault"][-1])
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
        if spider_pact and enemy_id=="venom_spider":
            return False
        if starter_cave_state.get("sneak",{}).get(room_id):
            return False
        support = starter_cave_current_rooms()[room_id].get("group_support", ()) if room_id is not None else ()
        return any(dungeon_enemies[member].get("aggressive", False) for member in (enemy_id,) + support)

    def starter_cave_can_move(room_id, direction):
        room = starter_cave_current_rooms()[room_id]
        if room.get("boss") and starter_cave_room_enemy(room_id):
            return False
        if direction not in room["links"] or cave_door_locked(room["links"][direction]):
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
                if destination in visited:
                    cave_check_ambush(destination)
                else:
                    visited.append(destination)
                    quest_event("room",destination)
                    if (len(visited)-1)%4==0:
                        _coins, items = exploration_loot("explore",(),difficulty=starter_cave_difficulty(),bonus=True)
                        for key,n in items.items():
                            bag = starter_cave_run["loot"]
                            bag[key] = bag.get(key,0)+n
                            renpy.notify(renpy.translate_string(_("Исследование")) + " · " + forge_item_name(key))
                sneak = starter_cave_state.setdefault("sneak",{})
                if destination not in sneak and not starter_cave_current_rooms()[destination].get("boss"):
                    sneak[destination] = gear_roll(equipment_bonus("stealth"))
                break

    def starter_cave_enter(difficulty=1):
        global starter_cave_run, starter_cave_state, cave_last_easy_opener
        if (difficulty not in starter_cave_difficulties or not guild_cave_difficulty_allowed(difficulty)
                or not dungeon_can_enter() or not energy_spend(expedition_cost(difficulty))):
            return False
        squad_begin_expedition()
        starter_cave_run = {"period": game_calendar["time_of_day"], "gold": 0, "loot": {}}
        starter_cave_run["strength"] = encounter_strength(squad_members,difficulty)
        starter_cave_state = starter_cave_initial_state()
        two_bosses = difficulty > 1 and renpy.random.randrange(100) < starter_cave_two_boss_chance
        rooms = starter_cave_generate_rooms(difficulty, player.get("level", 1), two_bosses)
        if difficulty == 1:
            cave_last_easy_opener = rooms["ore_corridor"]["enemy"]
        starter_cave_state.update(difficulty=difficulty, rooms=rooms,
                                  layout=starter_cave_roll_findings(difficulty, rooms))
        # One extra unlocked chest can occupy an otherwise empty ordinary room.
        candidates = [key for key,room in rooms.items() if not room.get("treasure")
                      and (room.get("searchable") or key in ("ore_corridor","inner_passage"))
                      and not starter_cave_state["layout"].get(key)]
        if candidates and gear_roll(40):
            starter_cave_state["layout"][renpy.random.choice(candidates)] = "passage_chest"
        squad_generate_cave_packs(rooms, difficulty)
        cave_seed_events(rooms)
        starter_cave_roll_room_background(starter_cave_state["room"])
        return True

    def starter_cave_bypass(enemy_id):
        if player_talent("stealth") != "invisibility" or player["mp"] < training_invisibility_cost:
            return False
        room_id = starter_cave_state["room"]
        if starter_cave_current_rooms()[room_id].get("boss") or not enemy_id or starter_cave_enemy_aggressive(enemy_id, room_id) or starter_cave_room_blocker(room_id) != enemy_id:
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
        if room.get("treasure"):
            gold,items = exploration_loot("cache",(),difficulty=starter_cave_difficulty(),bonus=True)
            starter_cave_run["gold"] += gold + 3*starter_cave_difficulty()
            for item,amount in items.items():
                bag = starter_cave_run["loot"]
                bag[item] = bag.get(item,0)+amount
            renpy.notify(_("Сокровищница · добыча добавлена к награде за спуск."))
        if room.get("boss"):
            quest_event("boss", enemy_id)
            if enemy_id != "stone_guardian":
                nyra_record_stat("other_bosses")
            defeated_bosses, total_bosses = starter_cave_boss_progress()
            starter_cave_state["completed"] = defeated_bosses == total_bosses
            if starter_cave_state["completed"]:
                if starter_cave_difficulty() == 2:
                    starter_cave_medium_cleared = True
                if starter_cave_difficulty() not in first_cave_clears:
                    remember_trophy("iron_ore",squad_members)
                    first_cave_clears.add(starter_cave_difficulty())
                    inventory_gain_gold(20*starter_cave_difficulty())
                    renpy.notify(_("Первая зачистка! Золото получено."))
                quest_event("dungeon", "starter_cave")
            alchemy_learn("mist")

    def starter_cave_reserved_gear():
        reserved = {**starter_cave_waiting_loot, **starter_cave_run["loot"]}
        for chest in starter_cave_state.get("chests", {}).values():
            reserved.update(chest["items"])
        return reserved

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
        return run["gold"]+run.get("room_gold",0), starter_cave_collect_loot()+run.get("room_items",0)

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
                loot_bonus = party_food_bonus("loot")
                extra = int(bool(loot_bonus) and renpy.random.randrange(100) < loot_bonus)
                yields[finding_id] = renpy.random.randint(1, 2) + bonus + extra
            item_id,amount = loot_resource((item_id,),"ore",loot_budget("ore",player["level"],starter_cave_difficulty()),yields[finding_id])
            if not item_id:
                return
            amount += starter_cave_state.get("strikes",{}).get(finding_id,0)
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
                if "gold_range" in finding:
                    gold = renpy.random.randint(*finding["gold_range"]) + 2 * max(0, starter_cave_difficulty() - 1)
                rolls[finding_id] = exploration_loot("cache",pool,gold,starter_cave_difficulty(),True)
            gold,items = rolls[finding_id]
            if not inventory_can_exchange({},items):
                renpy.notify(_("В сумке нет места для находки."))
                return
            for key,count in items.items():
                inventory_add(key,count)
            if item_id:
                amount = items.get(item_id,0)
        starter_cave_state["findings"][finding_id] = "depleted"
        drops = {item_id:amount} if tool else dict(items)
        art = finding.get("art_name", finding_id)
        action_cue("ore" if tool else {"coin_purse":"purse", "travelers_skeleton":"bones",
                                       "trapped_bundle":"bundle"}.get(art), "item_fx")
        starter_cave_run["room_items"] = starter_cave_run.get("room_items",0)+sum(drops.values())
        if gold:
            inventory_gain_gold(gold)
            starter_cave_run["room_gold"] = starter_cave_run.get("room_gold",0)+gold
            drops["gold"] = gold
        if uses_left==0:
            renpy.notify(_("Кирка сломалась."))
        return ("collect",drops)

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
            if renpy.random.randrange(100) < 30 + party_food_bonus("loot"):
                ingredient = renpy.random.choice(("blueberries", "walnuts", "dried_mushrooms", "honey", "bread", "cucumber"))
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
            kitchen_provisions(contents["items"],"chest",100)
            chests[finding_id] = contents
            nyra_record_stat("chests_opened")
            quest_event("chest", finding_id)

        return ("chest",chests[finding_id])

    def starter_cave_claim_chest(finding_id):
        contents = starter_cave_state["chests"][finding_id]
        gold, items = chest_loot_take(contents)
        inventory_gain_gold(gold)
        starter_cave_run["room_gold"] = starter_cave_run.get("room_gold",0)+gold
        starter_cave_run["room_items"] = starter_cave_run.get("room_items",0)+sum(items.values())
        if not contents["items"]:
            starter_cave_state["findings"][finding_id] = "depleted"
        if gold:
            items["gold"] = gold
        return items
