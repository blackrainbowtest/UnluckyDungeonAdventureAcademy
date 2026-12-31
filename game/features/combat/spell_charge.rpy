# Resource policy shared by the spell wheel, forecasts and resolution.
init python:
    def wheel_schools(actor, support):
        unlocked = actor.get("spell_slots")
        result = {}
        for school, (_, _, names) in arcana.items():
            slots = [i for i in range(len(names))
                     if (unlocked is None or i in unlocked.get(school, ()))
                     and bool(spell_support(school,i)) == support]
            if slots:
                result[school] = slots
        return result

    def open_spell_branch(battle, support):
        schools = wheel_schools(battle.units[battle.actor], support)
        battle.support_filter = support
        battle.school = next(iter(schools)) if len(schools)==1 else None
        battle.menu_group = "spells"
        battle.charge_mp = None
        battle.mana_drag = False
        battle.spell_page = 0

    def spell_capacity(battle, actor, school, index):
        return safe_spell_mp(battle.stat(actor,"control"),battle.stat(actor,"matk"),
            battle.stat(actor,"mana"),spell_rank(actor["key"],school,index),magic_type(actor["key"])==school,actor["key"])

    def spell_heat(mp, limit):
        if mp <= limit:
            return 0
        if not limit or mp >= 3*limit:
            return 100
        ratio = mp/float(limit)
        lo, base = 1., 0
        for hi, end in ((1.25,10),(1.5,25),(2.,60),(2.5,90),(3.,100)):
            if ratio <= hi:
                return min(99,max(1,round(base+(end-base)*(ratio-lo)/(hi-lo))))
            lo, base = hi, end

    def effective_mp(mp, limit):
        return mp - .25*sum(max(0,mp-limit*x) for x in (1,1.5,2))

    def charged_spell(battle,actor):
        return spell_budget(battle,actor)[:4]

    def pick_spell(battle,i):
        actor = battle.units[battle.actor]
        battle.spell_index = i
        battle.target_mode = "spell"
        battle.spell_page = 0
        last = actor.get("spell_memory",{}).get((battle.school,i),0)
        limit = spell_capacity(battle,actor,battle.school,i)
        battle.charge_mp = last if last <= min(actor["mp"],limit) else None

    def finish_charge(battle,actor,charge):
        mp, power, limit, risk = charge
        actor.setdefault("spell_memory",{})[(battle.school,battle.spell_index)] = mp
        battle.charge_mp = None
        battle.mana_drag = False
        if risk and renpy.random.randrange(100) < risk:
            # The current end-of-turn tick consumes the first duration.
            if mp > 2*limit:
                penalty = 25
                actor["effects"]["stun"] = max(2,actor["effects"].get("stun",0))
                actor["heat_stop"] = 2
            elif mp*2 > 3*limit:
                penalty = 10
                actor["effects"]["shock"] = max(2,actor["effects"].get("shock",0))
            else:
                penalty = 0
                actor["heat_half"] = 2
            if penalty:
                loss = min(max(0,actor["hp"]-1), max(1,actor["max_hp"]*penalty//100))
                battle.change(actor,"hp",-loss)
            battle.feedback += " · " + renpy.translate_string(_("Перегрев")) + " " + heat_warning(mp,limit)

    def heat_warning(mp,limit):
        if mp <= limit:
            return renpy.translate_string(_("Безопасно"))
        if mp > 2*limit:
            return renpy.translate_string(_("−25% HP · оглушение · без регена MP ×2"))
        if mp*2 > 3*limit:
            return renpy.translate_string(_("−10% HP · шок на ход"))
        return renpy.translate_string(_("−50% регена MP ×2"))

    def heat_recovery(actor, amount):
        if actor.get("heat_stop"):
            return 0
        return amount//2 if actor.get("heat_half") else amount

# Cost of one stat point in spell budget, then its per-cast cap.
define spell_stat_prices = {
    "atk": (3.,24), "matk": (3.25,22), "def": (2.5,26),
    "mdef": (2.5,26), "spd": (4.,12), "eva": (3.5,18),
}

init python:
    def spell_budget(battle,actor):
        school = battle.school or magic_type(actor["key"])
        index = battle.spell_index
        minimum, potency = spell_details(actor,school,index)
        mp = max(minimum,min(actor["mp"],battle.charge_mp or minimum))
        limit = spell_capacity(battle,actor,school,index)
        risk = spell_heat(mp,limit)
        gain = effective_mp(mp,limit)-effective_mp(minimum,limit)
        # Risk can only recover a fraction of the loss from overcharging.
        gain += .4*(mp-minimum-gain)*risk/100.
        magic = battle.stat(actor,"matk")
        if spell_support(school,index)=="matk":
            magic -= actor.get("blessings",{}).get("matk",(0,0))[0]
        scale = (8+1.5*magic)*(1.2 if resonance(battle.roster,school) else 1.)
        base = scale*potency/100.
        extra = gain*2*potency/100.
        return mp, potency+round(3*gain), limit, risk, base, extra

    def spell_blessing(battle,actor,kind):
        base,extra = spell_budget(battle,actor)[4:]
        price,cap = spell_stat_prices[kind]
        amount = min(cap,max(1,int((base+.75*extra)/price)))
        return amount, min(6,3+int(extra/16))

    def spell_affliction(battle,actor,target):
        school = battle.school or magic_type(actor["key"])
        effect = arcana[school][1]
        base,extra = spell_budget(battle,actor)[4:]
        data = target["data"]
        control = effect in ("daze","shock","blind")
        boss = data.get("boss") or target["entity"] in ("stone_guardian","vishap","forest_queen")
        extension = 0 if boss and control else 1 if boss or control else 3
        duration = dungeon_effect_specs[effect][1]+min(extension,int(extra/16))
        chance = min(85,spell_chances[battle.spell_index]+int(extra*.75))
        if effect in data.get("immunities",()):
            chance = 0
        return effect,chance,duration
