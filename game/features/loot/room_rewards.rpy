init python:
    class RoomRewards:
        """One roll per combat slot. No mutation of player inventory before confirmation."""
        def __init__(self, kind, difficulty, patron=None):
            self.kind = kind
            self.difficulty = difficulty
            self.patron = patron
            self.slots = {}
            self.items = {}
            self.gear = {}
            self.paid = False

        def roll(self, slot, enemy, data, boss=False, finding=None):
            if slot in self.slots:
                return ()
            d = self.difficulty
            kind = self.kind
            first = slot=="enemy_0"
            items = {}
            gold = 0
            xp = data.get("xp",training_victory_xp)
            if kind=="cave":
                gold = data.get("gold",training_gold_range[0])
                items.update(data.get("loot",{}))
                if boss:
                    key = starter_cave_findings.get(finding,{}).get("lock",{}).get("key")
                    if key and loot_roll(starter_cave_boss_key_drop_chance):
                        items[key] = 1
                profile = "boss" if boss else data.get("loot_rank","normal")
                budget = max(power_resource_base[2],loot_budget(profile,data["level"],d))
                for key,n in dungeon_roll_material(enemy,d,budget).items():
                    items[key] = items.get(key,0)+n
                    budget -= n*resource_vp(key)
                reserved = dict(starter_cave_reserved_gear())
                reserved.update(starter_cave_waiting_loot)
                reserved.update(self.items)
                items.update(dungeon_roll_equipment(d,data["level"],boss=boss,reserved=reserved,
                    pending=self.gear,profile=profile,remaining=budget))
                items.update(kitchen_roll_scroll(loot_percent(25+5*d if boss else 10+4*d),reserved))
                if first:
                    kitchen_provisions(items,"monster",100 if boss else 45)
            else:
                items.update(dungeon_roll_material(enemy,d))
                if kind=="training":
                    raw = renpy.random.randint(*training_gold_range)
                    gold = encounter_reward(round(raw*(1+equipment_bonus("gold_bonus")/100.)),data["level"],training_enemies[enemy]["level"])
                    if training_enemies[enemy]["slime"]:
                        items["slime"] = training_enemies[enemy]["slime"]
                    items.update(kitchen_roll_scroll(loot_percent(8),{**starter_cave_waiting_loot,**training_run.get("materials",{}),**self.items}))
                    if first:
                        kitchen_provisions(items,"monster",50)
                elif kind=="field":
                    xp = 10 if enemy=="venom_spider" else 5
                elif kind=="sewer":
                    gold = dungeon_enemies[enemy].get("gold",4)
                    xp = dungeon_enemies[enemy].get("xp",6)
                elif kind=="story":
                    xp = 0
                    if first:
                        items["health_potion"] = 1
                        if enemy=="vishap":
                            items.update(copper_ore=5,health_potion=3)
                            ring = power_generate("gear_ember_ring","quest",level=min(player["level"],50),quality=90)
                            if ring:
                                items["gear_ember_ring"] = 1
                                self.gear["gear_ember_ring"] = [ring]
                elif kind in ("web","patrol"):
                    gold = data["gold"]
                    if first and kind=="patrol":
                        key = field_routes[self.patron][3]
                        n = int(loot_roll(patrol_chance))+int(patrol_wins.get(self.patron,0)==2 and self.patron not in patrol_letters)
                        if n:
                            items[key] = items.get(key,0)+n
                    if first and kind=="web":
                        if enemy=="forest_queen":
                            if web_stage=="hunt":
                                items.update({web_set[0]:1,"queen_eye":1})
                            else:
                                items[renpy.random.choice(web_set)] = 1
                        elif loot_roll(25):
                            items[renpy.random.choice(web_set[1:])] = 1
            if enemy in essence_sources and loot_roll(essence_sources[enemy][1]):
                items["essence_"+enemy] = 1
            if gold:
                items["gold"] = gold
            self.slots[slot] = (enemy,xp,items)
            for key,n in items.items():
                self.items[key] = self.items.get(key,0)+n
            return tuple(items)

        def fallen(self,battle):
            drops = []
            for slot,u in battle.units.items():
                if u["side"]!="enemy" or u["hp"] or slot in self.slots:
                    continue
                room = starter_cave_current_rooms()[starter_cave_state["room"]] if self.kind=="cave" else {}
                boss = slot=="enemy_0" and room.get("boss") and u["entity"]!="cave_mimic"
                keys = self.roll(slot,u["entity"],u["data"],boss,room.get("finding"))
                x,y = squad_battle_position(u)
                drops.extend((key,x,y) for key in keys)
            return tuple(drops)

        def claim(self):
            if self.paid:
                return {}
            self.paid = True
            received = {}
            xp = 0
            for enemy,points,items in self.slots.values():
                record_monster_victory(enemy)
                encyclopedia_learn(enemy,"basic")
                xp += points
            if xp:
                notify_player_level(gain_player_exp(xp)[1])
            gold = self.items.get("gold",0)
            if gold:
                inventory_gain_gold(gold)
                received["gold"] = gold
            for key,n in self.items.items():
                if key=="gold":
                    continue
                if self.kind=="web":
                    count = 0
                    for i in range(n):
                        if web_pack(key):
                            count += 1
                        else:
                            web_cache.append(key)
                else:
                    count = dungeon_deliver_item(key,n,self.gear)
                    if count<n:
                        if self.kind in ("cave","training"):
                            starter_cave_waiting_loot[key] = starter_cave_waiting_loot.get(key,0)+n-count
                            if self.gear.get(key):
                                cave_gear_queue.setdefault(key,[]).extend(self.gear[key])
                        else:
                            bus_loot.extend(self.gear.get(key) or [key]*(n-count))
                if count:
                    received[key] = count
            if self.kind in ("training","cave"):
                run = training_run if self.kind=="training" else starter_cave_run
                run["room_gold"] = run.get("room_gold",0)+gold
                run["room_items"] = run.get("room_items",0)+(received.get("slime",0) if self.kind=="training" else sum(received.values())-gold)
            if self.kind=="patrol":
                patrol_wins[self.patron] = patrol_wins.get(self.patron,0)+1
            if self.kind=="web":
                web_complete_wave()
            if self.kind=="training" and self.slots["enemy_0"][0]=="beetle":
                quest_event("dungeon","training_dungeon")
            return received
