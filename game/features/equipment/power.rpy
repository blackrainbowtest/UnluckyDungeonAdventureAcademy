default gear_instances = {}
default gear_gap = 5

init python:
    import math
    import random as power_random
    power_ranks = ("common", "uncommon", "rare", "epic", "legendary", "mythical")
    power_slots = dict(main_hand=100, body=100, legs=85, off_hand=60, head=60, shoulders=45,
                       cloak=55, feet=50, bag=50, amulet=45, hands=45, ring=30)
    power_durability = dict(main_hand=100, body=120, legs=100, head=80, feet=70, hands=70, shoulders=80, cloak=60, off_hand=100)
    power_materials = dict(cloth=.8, leather=1., iron=1.2, steel=1.4)
    power_profiles = dict(assassin=dict(atk=35,eva=20,critical_chance=15,spd=15,effects=10,accuracy=5),
        tank=dict(defense=40,vit=25,mdef=20,block_chance=15), mage=dict(matk=50,mana=30,mdef=20),
        healer=dict(healing_bonus=35,mana=40,mdef=25), berserker=dict(atk=50,critical_damage=15,vit=25,lifesteal=10),
        scout=dict(spd=35,stealth=20,accuracy=25,eva=20), traveler=dict(slots=50,max_energy=30,hunger_reduction=20),
        artisan=dict(crafting_bonus=35,mining_bonus=35,slots=30))
    power_profiles["tank"]["def"] = power_profiles["tank"].pop("defense")
    power_prices = dict(vitality=12,control_percent=2,web_ward=35,attack=5,magic_attack=5,defense=4,magic_defense=4,max_hp=1,max_mp=2,speed=12,accuracy=12,
        evasion=20,critical_chance=20,critical_damage=8,block_chance=15,armor_penetration=8,magic_penetration=8,
        hp_regen=15,mp_regen=25,lifesteal=35,healing_bonus=12,damage_reduction=40,fire_resistance=8,ice_resistance=8,
        lightning_resistance=8,poison_resistance=8,dark_resistance=10,holy_resistance=10,status_resistance=20,
        inventory_capacity=6,max_energy=150,energy_recovery=15,hunger_reduction=12,stealth=15,loot_bonus=30,
        mining_bonus=10,crafting_bonus=15,cooking_bonus=12,experience_bonus=35,gold_bonus=30)
    power_curves = {k: (v, v*1.5, v*2.5, v*4) for k,v in power_prices.items()
                    if k in ("evasion","critical_chance","speed","lifesteal","damage_reduction","loot_bonus","experience_bonus")}
    # Внутренний ключ, количество единиц на шаг, предел шага на предмет и от комплекта одежды.
    power_keys = {"vit":("vitality",1,5,12),"control_percent":("control_percent",1,25,25),"web_ward":("web_ward",1,1,1),"atk":("attack",1,10,24),"matk":("magic_attack",1,10,24),"def":("defense",1,8,24),
        "mdef":("magic_defense",1,8,24),"mana":("max_mp",5,6,20),"spd":("speed",1,4,12),
        "accuracy":("accuracy",1,12,35),"eva":("evasion",3,6,12),"combat_hp_regen":("hp_regen",1,2,3),
        "slots":("inventory_capacity",1,max(inventory_bag_bonuses.values()),max(inventory_bag_bonuses.values()))}
    power_registry = {k:dict(enabled=False,price=v,unit="pp" if k not in ("attack","magic_attack","defense","magic_defense","max_hp","max_mp","speed","inventory_capacity","max_energy","hp_regen","mp_regen") else "unit",
                         slots=(),step=1,limit=0,cap=0,curve=power_curves.get(k)) for k,v in power_prices.items()}
    for _pk, (_pid,_step,_limit,_cap) in power_keys.items():
        power_registry[_pid].update(enabled=True,key=_pk,slots=("bag",) if _pk=="slots" else tuple(power_slots),step=_step,limit=_limit*_step,cap=_cap*_step)

    power_triggers = dict(attack=1,critical=.85,damage=1,evade=.8,kill=.65,low_hp=.75,once=.5,passive=1.5)
    power_effects = {k:dict(effect_id=k,enabled=k in ("heal","restore_mp"),trigger="attack",chance=.25,
        magnitude=3,duration_turns=0,target_count=1,cooldown_turns=1,max_activations=2,stacking_rule="once_per_action",
        immunity_rule="living",base=v,magnitude_cost=5,duration_cost=10) for k,v in
        dict(burn=40,poison=40,bleed=50,slow=60,shock=80,freeze=120,stun=150,heal=50,restore_mp=60,shield=80,
             counter=150,extra_attack=200,resurrection=600,extra_turn=800).items()}
    def power_effect_cost(e):
        return math.ceil(e["base"]+(e["magnitude"]*e["magnitude_cost"]+e["duration_turns"]*e["duration_cost"])*
            max(.25,e["chance"]/.25)*power_triggers[e["trigger"]]*(1+.6*(e["target_count"]-1)))
    for _name,_magnitude,_duration in (("burn",5,2),("poison",3,3),("shock",3,2),("slow",2,2),("stun",1,1)):
        power_effects[_name].update(enabled=True,magnitude=_magnitude,duration_turns=_duration,
            max_activations=1 if _name=="stun" else 2,immunity_rule="control" if _name=="stun" else "refresh")
    for _effect in power_effects.values():
        _effect["cost"] = power_effect_cost(_effect)

    def power_cost(key, amount):
        name, step, limit, cap = power_keys[key]
        curve = power_curves.get(name)
        count = abs(amount)*step
        return math.ceil(sum(curve[min(i//5,3)] for i in range(count))) if curve else power_prices[name]*count

    def power_rank(key):
        rank = item_database[key].get("rarity","common")
        return power_ranks.index(rank) if rank in power_ranks else 0

    def power_available(key, source, context=None):
        ctx = context or {}
        item = item_database[key]
        rules = item.get("availability",{})
        if source=="shop" and not market_unlocked(key,ctx.get("shop")):
            return False
        if source == "shop" and not item.get("tradeable",item.get("sellable",True)):
            return False
        if rules.get("story_sources") and source in rules["story_sources"]:
            return True
        if item.get("rarity") == "unique" or item["type"] in ("quest","key"):
            return False
        if any(rules.get(k) and value not in rules[k] for k,value in (
            ("allowed_sources",source),("allowed_shops",ctx.get("shop")),("allowed_regions",ctx.get("region")))):
            return False
        return (player["level"] >= rules.get("min_player_level",1) and
            all(quest_completed(q) for q in rules.get("required_quests",())) and
            ctx.get("story_stage",0)>=rules.get("required_story_stage",0) and
            ctx.get("reputation",0)>=rules.get("required_reputation",0) and
            not (rules.get("unique") and inventory_has(key)))

    power_resource_base = (10,20,40,80,160,320)
    power_difficulty = (1,1.15,1.4,1.3,1.7,2,3,3.5,4)
    power_scarcity = (1,1.1,1.3,1.7,2,3)
    def resource_vp(key):
        row = item_database[key]
        if row["type"] != "resource" or row.get("cooking_ingredient"):
            return academy_item_value(key)
        return round(row.get("base_vp",power_resource_base[power_rank(key)])*
            row.get("difficulty_coef",1.15 if key=="iron_ore" else 1)*row.get("scarcity_coef",1)*
            row.get("utility_coef",1.2 if key=="iron_ore" else 1)*row.get("quality_coef",1))

    power_sets = {"arachnid":{3:{"spd":3}},"bronze":{2:{"def":1},3:{"mdef":1},4:{"atk":1},5:{"accuracy":1},6:{"def":2}},
                  "blue":{2:{"mdef":2},3:{"def":2}}}
    power_debuffs = ((.6,.1,0,2,8,3),(.4,.3,.05,3,10,2),(.25,.45,.1,5,15,2),(.15,.6,.15,8,20,1),
                     (.10,.8,.2,12,30,1),(.05,1,.25,15,35,1))
    power_pairs = {"def":("spd","eva"),"atk":("matk",),"matk":("atk",),"spd":("def",),"eva":("def",),"slots":("spd",)}
    power_counts = ((1,2,0,0),(2,3,0,1),(2,4,0,1),(3,5,1,2),(3,6,1,3),(4,7,2,4))
    power_reserves = (0,5,10,12,15,20)
    def power_template(key):
        row = item_database[key]
        slot = row["slot"]
        shield = "buckler" in key
        primary = next((s for s in row["affinities"] if s in power_keys),None)
        profile = row.get("archetype_id",{"atk":"assassin","matk":"mage","mana":"healer","spd":"scout","eva":"scout","slots":"traveler"}.get(primary,"tank"))
        family = row.get("material_family",next((m for m in power_materials if m in key),""))
        if not family and key in sewing_recipes:
            family = "leather" if any(k=="worn_leather" for k,n in forge_recipes.get(key,(None,()))[1]) else "cloth"
        if "blue_" in key:
            family = "steel"
        return dict(slot=slot,factor=160 if row.get("two_handed") else 80 if shield else power_slots[slot],base=140 if shield else power_durability.get(slot,0),
            primary=primary,profile=profile,family=family,set_id=next((s for s in power_sets if key.startswith("gear_"+s+"_")),None))

    def gear_grant_perks(key):
        if key not in nyra_equipment_items or not power_available(key, "grant"):
            return (), 0
        limit = power_counts[power_rank(key)][3]
        pool = aw_pool(key) if limit else ()
        allowed = item_database[key].get("allowed_effects", pool)
        options = tuple(k for k in pool if k in allowed)
        return options, min(limit, len(options))

    def forge_effect_slots(key, quality):
        rank = power_rank(key)
        return power_counts[rank][3] if rank else int(quality >= 90 and item_database[key].get("rarity","common")=="common")

    def power_generate(key,source,level=1,quality=None,seed=None,budget=None,context=None):
        if key not in nyra_equipment_items or not power_available(key,source,context):
            return None
        row = item_database[key]
        if type(level) is not int or not row.get("level_min",1)<=level<=row.get("level_max",50):
            return None
        seed = renpy.random.randrange(2**31) if seed is None else seed
        rng = power_random.Random(seed)
        q = rng.randint(40,85) if quality is None else max(0,min(100,int(quality)))
        if key=="gear_guild_torch":
            q = max(40,q)  # 92 PP при первом уровне, из них 85 на поджог и 5 на атаку.
        t = power_template(key)
        crown = key == "gear_quiet_prayer"
        r = 2 if crown else power_rank(key)
        base = (100<<r)*(level+9)*t["factor"]*(7000+55*q)//10000000
        low,high,emin,emax = power_counts[r]
        profile = power_profiles[t["profile"]]
        primary = t["primary"]
        if primary == "slots":
            base = max(base, power_cost("slots", bag_capacity_bonus(key)))
        weights = {s:profile.get(s,2 if s in affix_labels else 6)*rng.uniform(.8,1.2) for s in power_keys if
            (s in profile or s in row["affinities"] or s in affix_labels or s in ("accuracy","mdef","combat_hp_regen")) and
            s not in row.get("excluded_stats",()) and s in row.get("allowed_stats",power_keys) and t["slot"] in power_registry[power_keys[s][0]]["slots"]}
        fixed = row.get("bag_bonus", {})
        negatives = dict(row.get("bag_penalty", {}))
        for stat in (*fixed, *negatives):
            weights.pop(stat, None)
        odds,comp,cap,lo,hi,nmax = power_debuffs[r]
        if not fixed and not row.get("outfit") and key!="gear_guild_torch" and rng.random()<odds:
            for s in power_pairs.get(primary,())[:rng.randint(1,nmax)]:
                choices = [n for n in range(1,power_keys[s][2]+1) if base*lo<=100*power_cost(s,n)<=base*hi]
                if choices:
                    negatives[s] = -rng.choice(choices)
                    weights.pop(s,None)
        debt = sum(power_cost(s,n) for s,n in negatives.items())
        refund = sum(power_cost(s,n)*comp*(1 if s in row["affinities"] else .75 if s in profile else .35) for s,n in negatives.items())
        total = math.floor(base-.2*debt+min(refund,.75*debt,.2*debt+base*cap)+1e-8)
        if fixed:
            # Reserve the signature traits before random rolls, even at minimum quality.
            minimum = power_cost("slots", bag_capacity_bonus(key)) + sum(power_cost(k,n) for k,n in fixed.items())
            total = max(total, minimum)
            base = max(base, minimum)
        reserve = base*power_reserves[r]//100 if t["set_id"] else 0
        if t["set_id"]=="arachnid":
            reserve = max(32,reserve)
        if row.get("outfit"):
            reserve = max(reserve,(10,18,32,54,90)[r])
        left = total-reserve
        stats = {}
        # Один пункт eva соответствует сразу трём п.п. Дешёвый экземпляр получает резервный профиль.
        if primary=="eva" and left<power_cost("eva",1):
            primary = "spd" if "spd" in weights else "mdef"
        if primary:
            count = bag_capacity_bonus(key) if primary=="slots" else 1
            if not count or primary not in weights or power_cost(primary,count)>left:
                return None
            stats[primary] = count
            left -= power_cost(primary,count)
        for stat, amount in fixed.items():
            stats[stat] = amount
            left -= power_cost(stat, amount)
        if crown:
            stats.update(web_ward=1, control_percent=25)
            left -= power_cost("web_ward",1) + power_cost("control_percent",25)
            high = max(high, len(stats))
        effects = []
        if key=="gear_guild_torch":
            flame = dict(power_effects["burn"],chance=.25,max_activations=99)
            flame["cost"] = power_effect_cost(flame)
            if left<flame["cost"]:
                return None
            effects.append(flame)
            left -= flame["cost"]
            emax = 1
        pool = [k for k,e in power_effects.items() if e["enabled"] and k in row.get("allowed_effects",power_effects)]
        aw_slots = forge_effect_slots(key,q) if source=="craft" and (context or {}).get("awakening") and not effects else 0
        # Explicit grants reserve power before random stats, just like awakening at the forge.
        grant_perks = (context or {}).get("perks", ()) if source == "grant" else ()
        if grant_perks:
            perk_tier = context.get("tier", 0)
            allowed, limit = gear_grant_perks(key)
            if (effects or len(grant_perks) > limit or len(set(grant_perks)) != len(grant_perks)
                    or perk_tier not in range(len(aw_titles)) or not set(grant_perks).issubset(allowed)):
                return None
            aw_slots = len(grant_perks)
        aw_cap = min(260,left//(aw_slots+1)) if aw_slots else 0
        if aw_slots:
            if aw_cap<1:
                return None
            pool = []
            left -= aw_cap*aw_slots
        rng.shuffle(pool)
        for name in pool[:max(0,rng.randint(emin,emax)-len(effects))]:
            effect = power_effects[name]
            if effect["cost"]<=left:
                effects.append(dict(effect))
                left -= effect["cost"]
        limit = rng.randint(low,high)
        # Выбираем одно дополнительное свойство по профилю до распределения остатка.
        eligible = [s for s in weights if s not in stats and s in affix_labels and power_cost(s,1)<=left]
        if eligible and len(stats)<limit and rng.random()<min(.9,.35+.15*r):
            chosen = rng.choices(eligible,weights=[weights[s] for s in eligible])[0]
            stats[chosen] = 1
            left -= power_cost(chosen,1)
        weights = {s:w for s,w in weights.items() if row.get("outfit") or s not in affix_labels or s in stats}
        for i in range(sum(v[2] for v in power_keys.values())):
            options = {}
            for s,w in weights.items():
                n = stats.get(s,0)
                if s=="slots" or n>=min(row.get("stat_limits",{}).get(s,999),power_keys[s][2],power_keys[s][2] if s in affix_labels else 1 + (s == primary) + (s in row["affinities"]) + r + (level-1)//10) or (not n and len(stats)>=limit):
                    continue
                price = power_cost(s,n+1)-power_cost(s,n)
                if price<=left:
                    options[s] = ((power_cost(s,n)+price)/w,price)
            if not options:
                break
            if len(stats)<min(low,limit):
                options = {s:pair for s,pair in options.items() if s not in stats} or options
            s = min(options,key=options.get)
            stats[s] = stats.get(s,0)+1
            left -= options[s][1]
        spent = total-left
        actual = sum(power_cost(k,n) for k,n in stats.items())+sum(e["cost"] for e in effects)+reserve+aw_cap*aw_slots
        if (not stats or spent!=actual or spent>total or set(stats).intersection(negatives) or len(stats)>high
            or len(effects)>emax or any(not e["enabled"] for e in effects)
            or any(n<1 or n>power_keys[k][2] for k,n in stats.items())):
            return None
        maximum = max(1,round(t["base"]*(1+.04*(level-1))*power_materials.get(t["family"],1)*(.75+.005*q)))
        found = source in ("monster","chest")
        current = rng.randint(math.ceil(.4*maximum),maximum) if found else maximum
        ingredients = forge_recipes.get(key,(None,()))[1]
        if source=="craft" and key in forge_recipes:
            ingredients = craft_plan(key,level)["ingredients"]
        materials = sum(resource_vp(k)*n for k,n in ingredients)
        value = round((academy_item_value(key)+materials+max(0,spent-debt)*.20+row.get("utility_value",0)+row.get("crafting_labor",0))*
            row.get("difficulty_coef",1)*row.get("scarcity_coef",1))
        if budget is not None and value>budget:
            return None
        if grant_perks:
            effects.extend(aw_card(dict(aw_cap=aw_cap), k, perk_tier) for k in grant_perks)
        return dict(template_id=key,rarity=row.get("rarity","common"),item_level=level,quality_pct=q,stats=stats,negative_stats=negatives,
            aw_cap=aw_cap,aw_slots=aw_slots,effects=effects,set_id=t["set_id"],base_pp=base,spent_pp=spent,reserved_set_pp=reserve,reference_vp=value,
            resale_limit=math.floor(materials*.9) if source=="craft" and materials else None,
            source_type=source,generation_seed=seed,generation_version=2,bound=row.get("bound",False),quest_locked=False,
            durability_enabled=bool(t["base"]),durability_max=maximum,durability_current=current)

    def gear_install(serial,data):
        gear_instances[serial] = dict(data,instance_id=serial)
    def gear_data(stack):
        return gear_instances.get(stack[2],{}) if stack else {}

    def gear_owner_limit(owner):
        level = member_level(owner)
        return level+max(5,min(15,gear_gap))

    def gear_level_ok(stack,owner):
        return gear_data(stack)["item_level"]<=gear_owner_limit(owner)

    def gear_totals(loadout):
        rolled, sets = {}, {}
        for serial in set(loadout.values()):
            stack = equipment_stack(serial)
            if not stack or not equipment_durability(stack):
                continue
            data = gear_data(stack)
            for key,value in equipment_modifiers(stack).items():
                rolled[key] = rolled.get(key,0)+value
            name = data.get("set_id")
            if name:
                sets.setdefault(name,{})[item_database[stack[0]]["slot"]] = data["reserved_set_pp"]
        for name,parts in sets.items():
            cost = 0
            for n,bonuses in sorted(power_sets[name].items()):
                cost += sum(power_cost(k,v) for k,v in bonuses.items())
                if len(parts)<n or cost>sum(sorted(parts.values())[:n]):
                    break
                for k,v in bonuses.items():
                    rolled[k] = rolled.get(k,0)+v
        return {k:min(power_keys[k][3],v) for k,v in rolled.items()}

    def gear_preview(owner,slot,stack):
        draft = {k:v for k,v in equipment_loadout(owner).items() if v!=stack[2]}
        if slot=="main_hand" and item_database[stack[0]].get("two_handed"):
            draft.pop("off_hand",None)
        main = equipment_stack(draft.get("main_hand"))
        if slot=="off_hand" and main and item_database[main[0]].get("two_handed"):
            draft.pop("main_hand",None)
        draft[slot] = stack[2]
        return gear_totals(draft)

    def gear_wear_action(unit,kind):
        owner = unit["key"]
        candidates = []
        for serial in equipment_loadout(owner).values():
            stack = equipment_stack(serial)
            if not stack or not equipment_durability(stack):
                continue
            slot = item_database[stack[0]]["slot"]
            if slot not in power_durability:
                continue
            action = "guard" if "buckler" in stack[0] else "attack" if slot in ("main_hand","off_hand") else "armor"
            if kind==action:
                candidates.append(serial)
        if not candidates:
            if kind=="guard":
                gear_wear_action(unit,"armor")
            return
        before = gear_totals(equipment_loadout(owner))
        serial = renpy.random.choice(candidates)
        gear_instances[serial]["durability_current"] -= 1
        after = gear_totals(equipment_loadout(owner))
        if before.get("control_percent") != after.get("control_percent"):
            unit["stats"]["control"] = squad_allied_stats(owner,gear=after)["control"]
        for key in unit["stats"]:
            unit["stats"][key] = max(0,unit["stats"][key]+after.get(key,0)-before.get(key,0))
        if not gear_instances[serial]["durability_current"]:
            renpy.notify(_("Экипировка сломалась"))
            action_cue("shield_break" if kind == "guard" else "broken")
        delta_hp = after.get("max_hp",0)-before.get("max_hp",0)
        if owner!="nyra":
            delta_hp += 5*(after.get("vit",0)-before.get("vit",0))
        if delta_hp:
            unit["max_hp"] += delta_hp
            unit["hp"] = min(unit["hp"],unit["max_hp"])
            player_sync_mana_capacity()
        if before.get("mana")!=after.get("mana"):
            player_sync_mana_capacity()
            unit["max_mp"] = player["max_mp"] if owner=="nyra" else 20+5*unit["stats"]["mana"]
            unit["mp"] = min(unit["mp"],unit["max_mp"])

    def gear_on_hit(battle,actor,target,action=None):
        state = actor.setdefault("gear_procs",{})
        worn = equipment_loadout(actor["key"])
        silk = {item_database[gear_instances[s]["template_id"]]["slot"] for s in worn.values()
                if gear_instances[s]["durability_current"] and gear_instances[s].get("set_id")=="arachnid"}
        if len(silk)>=3 and target["hp"] and "web" not in target["data"].get("immunities",()) and gear_roll(control_chance(battle,actor,target,"web",55)):
            battle.add_effect(target,"web")
        for serial in worn.values():
            if not gear_instances[serial]["durability_current"]:
                continue
            for e in gear_instances.get(serial,{}).get("effects",()):
                if e["trigger"]!="attack":
                    continue
                key = (serial,e["effect_id"])
                count,last = state.get(key,(0,None))
                chance = e["chance"]
                if e["effect_id"] in contested_effects:
                    chance = control_chance(battle,actor,target,e["effect_id"],chance*100)/100.
                if count>=e["max_activations"] or last==actor["time"] or renpy.random.random()>=chance:
                    continue
                name = e["effect_id"]
                if name=="dragon_fire":
                    if not target["hp"] or "burn" in target["data"].get("immunities",()):
                        continue
                    battle.add_effect(target,"burn")
                    battle.change(target,"hp",-5)
                    message = aw_names[name]
                elif name=="drain":
                    amount = min(target.get("mp",0),e["magnitude"],actor["max_mp"]-actor["mp"])
                    if not amount:
                        continue
                    battle.change(target,"mp",-amount)
                    battle.change(actor,"mp",amount)
                    message = aw_names[name]
                elif name in special_proc_names:
                    if name=="shield":
                        actor["barrier"] = min(24,actor.get("barrier",0)+e["magnitude"])
                    elif name=="extra_attack" and target["hp"]:
                        battle.change(target,"hp",-e["magnitude"])
                    elif name=="extra_turn" and not actor.get("extra_used"):
                        actor["extra_used"] = actor["extra_pending"] = True
                    else:
                        continue
                    message = renpy.translate_string(special_proc_names[name])
                elif name in ("heal","restore_mp"):
                    stat = "hp" if name=="heal" else "mp"
                    amount = battle.change(actor,stat,e["magnitude"])
                    if not amount:
                        continue
                    message = "{} +{} {}".format(actor["name"],amount,stat.upper())
                else:
                    if not target["hp"] or name in target["effects"] or name in target["data"].get("immunities",()):
                        continue
                    if name in ("stun","freeze"):
                        if target.get("gear_stunned") or target["data"].get("boss") or enemy_role_ids.get(target["entity"])=="guardian":
                            continue
                        target["gear_stunned"] = True
                    battle.add_effect(target,name)
                    message = "{} · {}".format(target["name"],renpy.translate_string(dungeon_effect_specs[name][0]))
                state[key] = (count+1,actor["time"])
                battle.feedback += " " + message
        aw_combo(battle,actor,target,action)
        gear_wear_action(actor,"attack")
