# Calibration uses ordinary weapon + armour equivalents. Never roll equipment in a forecast.
define encounter_balance = dict(ally=35, hero=10, cap=90, ally_cap=125, offense=65)

init python:
    def encounter_reference(owner, level, tier):
        role = member_role(owner)
        stats = role_stats(hero_subclass(owner),level,owner)
        primary, secondary = growth_roles[hero_subclass(owner)][1:3]
        points = 6 + (level - 1) * player_level_stat_points
        stats[primary] += (points + 1) // 2
        stats[secondary] += points // 2
        if owner != "nyra":
            primary = next(iter(hero_classes[owner][1]))
            stats[primary] += 3
            if primary != "atk":
                stats["atk"] += 3
        stats["matk" if role in ("mage","paladin") else "atk"] += 2 * tier
        stats["def"] += tier
        return stats

    def encounter_metrics(owner, level, stats, gear, target_level, reference=False):
        if owner == "nyra":
            hp = player_start_max_hp + 5 * (level - 1)
            if not reference:
                hp = player["max_hp"] - player.get("gear_hp",0) - daily_food_bonuses.get("max_hp",0)
            mp = player_start_max_mp + 4 * (stats["mana"] - 5)
        else:
            hp = 75 + stats["vit"] * 5 + 5 * (level - 1)
            mp = 20 + stats["mana"] * 5
        hp += gear.get("max_hp",0)
        armor = target_level + 2
        args = (stats.__getitem__, max(0,armor-gear.get("armor_penetration",0)),
                target_level, 8, max(0,armor-gear.get("magic_penetration",0)))
        hit, miss = dungeon_attack_values("normal", *args, accuracy=gear.get("accuracy",0))
        crit = min(100,max(0,gear.get("critical_chance",0))) / 100.
        physical = (1-miss/100.) * (hit + crit * (hit*(.5+gear.get("critical_damage",0)/100.)+1))
        spell = dungeon_attack_values("spell", *args)[0]
        cost, power = (spell_costs[0],round((spell_power[0]+10)*spell_role_factor(owner))) if reference else spell_details(
            dict(key=owner,side="ally"),magic_type(owner),0)
        casts = min(4,max(0,mp)//max(1,cost))
        magical = max(1,round(spell*power/100.))
        tempo = (physical + max(0,magical-physical)*casts/4.) / dungeon_turn_gap(stats["spd"])
        incoming = 12 + 2 * target_level
        evade = min(85,max(0,5+3*stats["eva"]-(5+target_level)))
        loss = 0
        for kind,weight,mitigation in (("physical",.7*(1-evade/100.),.75*stats["def"]+.35*stats["vit"]),
                                       ("lightning",.3,.9*stats["mdef"])):
            reduction = min(75,gear.get("damage_reduction",0)+gear.get(kind+"_resistance",0))
            damage = max(1,int(max(.15*incoming if kind=="physical" else 1,incoming-mitigation)))
            loss += weight * max(1,damage*(100-reduction)//100)
        return tempo, hp/max(1,loss)

    def encounter_strength(roster, difficulty, peaks=None):
        level = player["level"]
        tier = max(1,min(3,difficulty))
        result = {}
        for owner in dict.fromkeys(("nyra",)+tuple(roster)):
            if not owner:
                continue
            if owner!="nyra" and owner not in companion_progress:
                result[owner] = 100
                continue
            gear = gear_totals(equipment_loadout(owner))
            current = squad_allied_stats(owner,gear=gear,fed=False)
            base = encounter_reference(owner,level,tier)
            actual = encounter_metrics(owner,member_level(owner),current,gear,level)
            normal = encounter_metrics(owner,level,base,{},level,True)
            weight = encounter_balance["offense"]
            score = sum(w * min(2,max(0,v/ref)) if ref>0 else w
                        for w,v,ref in zip((weight,100-weight),actual,normal))
            result[owner] = max(round(score),(peaks or {}).get(owner,0))
        return result

    def encounter_hp_rate(roster, difficulty, remember=False):
        peaks = (starter_cave_run or {}).get("strength",{})
        scores = encounter_strength(roster,difficulty,peaks)
        if remember and starter_cave_run is not None:
            starter_cave_run.setdefault("strength",{}).update(scores)
        cfg = encounter_balance
        excess = max(0,scores.pop("nyra")-100)
        allies = sum(min(cfg["ally_cap"],score) for score in scores.values())
        return 10000 + min(100*cfg["cap"],cfg["hero"]*excess + cfg["ally"]*allies)
