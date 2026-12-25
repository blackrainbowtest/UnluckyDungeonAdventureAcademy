default cave_gear_queue = {}

init python:
    loot_profiles = dict(normal=(.8,.17,.029,.001,0,0),elite=(.5,.35,.12,.028,.002,0),
        mini=(.25,.4,.25,.09,.01,0),boss=(.1,.2,.35,.25,.09,.01))
    loot_budgets = dict(normal=20,strong=50,elite=100,mini=300,boss=1000,world=5000,chest=300,ore=20,cache=50,explore=100)
    loot_chances = dict(normal=.12,strong=.2,elite=.3,mini=.4,boss=.6,world=1.,chest=.26)
    def loot_budget(profile,level,difficulty):
        return round(loot_budgets[profile]*(1+.1*(level-1))*difficulty)

    def loot_equipment_chance(profile,difficulty):
        chance = loot_chances[profile]*(1+equipment_bonus("loot_bonus")/100.)*(1+player_loot_luck()/32.)*(1+.12*(difficulty-1))
        return max(0,min(1,chance))

    def dungeon_roll_equipment(difficulty, level, boss=False, reserved=None, rng=None, pending=None, profile=None, remaining=None):
        rng = renpy.random if rng is None else rng
        profile = profile or ("boss" if boss else "normal")
        if rng.random()>=loot_equipment_chance(profile,difficulty):
            return {}
        weights = loot_profiles[dict(chest="elite",strong="normal",world="boss").get(profile,profile)]
        rank = rng.choices(range(6),weights=weights)[0]
        source = "chest" if profile=="chest" else "monster"
        budget = loot_budget(profile,level,difficulty) if remaining is None else remaining
        for r in range(rank,-1,-1):
            if level<(1,1,3,5,10,20)[r] or difficulty<(1,1,2,3,3,3)[r]:
                continue
            pool = [k for k in nyra_equipment_items if power_rank(k)==r and power_available(k,source)]
            rng.shuffle(pool)
            pool.sort(key=lambda k: bool((reserved or {}).get(k)))
            for key in pool:
                data = power_generate(key,source,min(level,50),seed=rng.randrange(2**31),budget=budget)
                if data:
                    if pending is not None:
                        pending.setdefault(key,[]).append(data)
                    return {key:1}
        return {}

init python:
    def loot_resource(pool,source,budget,count,rng=None):
        rng = renpy.random if rng is None else rng
        eligible = [k for k in pool if power_available(k,source) and 0<resource_vp(k)<=budget]
        if not eligible:
            return None,0
        key = rng.choice(eligible)
        return key,min(count,budget//resource_vp(key))

    def dungeon_roll_forge_material(difficulty, rng=None, remaining=None):
        rng = renpy.random if rng is None else rng
        budget = remaining if remaining is not None else loot_budget("chest",1,difficulty)
        rank = rng.choices(range(6),weights=loot_profiles["elite"])[0]
        for r in range(min(rank,difficulty+1),-1,-1):
            key,n = loot_resource(forge_chest_materials.get(power_ranks[r],()),"chest",budget,
                                  rng.randint(1,max(1,3-r)),rng)
            if key:
                return key,n
        return None,0

    def material_table(enemy_id,difficulty=1,budget=None):
        pool = dungeon_material_groups.get(enemy_id,())
        limit = max(power_resource_base[2],loot_budget("normal",1,difficulty)) if budget is None else budget
        eligible = [key for key in pool if power_available(key,"monster") and 0<resource_vp(key)<=limit]
        chance = min(1,(.06+.04*difficulty)*(1+player_loot_luck()/32.))
        return eligible, chance if eligible else 0, limit

    def dungeon_roll_material(enemy_id, difficulty=1, budget=None):
        pool,chance,limit = material_table(enemy_id,difficulty,budget)
        if not pool or renpy.random.random()>=chance:
            return {}
        extra = renpy.random.random()<daily_food_bonuses.get("loot",0)/100.
        key = renpy.random.choice(pool)
        return {key:min(1+int(extra),limit//resource_vp(key))}

    def field_materials(enemy_id,difficulty=1):
        drops = dungeon_roll_material(enemy_id,difficulty)
        for key,n in drops.items():
            bus_loot.extend([key]*n)
        if drops:
            bus_collect()
        return drops

    def field_victory(enemy_id,xp):
        dungeon_reward_victory(enemy_id,xp,0,field_materials(enemy_id))

    def exploration_loot(profile,items,gold=0,difficulty=1,bonus=False,guaranteed=False):
        # Сначала обещанные находки, затем один бросок из остатка.
        left = loot_budget(profile,player["level"],difficulty)
        coins = min(left,gold)
        left -= coins
        result = {}
        for key,count in items:
            if guaranteed or key=="silverleaf":
                if key!="silverleaf":
                    left = max(0,left-count*resource_vp(key))
                result[key] = result.get(key,0)+count
                continue
            item,qty = loot_resource((key,),profile,left,count)
            if item and qty:
                result[item] = result.get(item,0)+qty
                left -= qty*resource_vp(item)
        if bonus and gear_roll(20+equipment_bonus("loot_bonus")):
            pool = ["slime_gel","root_fiber","peppermint"]
            pool.extend(k for k in tonic_items if power_rank(k)<=difficulty)
            item,qty = loot_resource(pool,profile,left,1)
            if item:
                result[item] = result.get(item,0)+qty
        return coins,result
