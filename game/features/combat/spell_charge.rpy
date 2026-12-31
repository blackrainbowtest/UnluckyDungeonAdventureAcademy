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
        school = battle.school or magic_type(actor["key"])
        i = battle.spell_index
        price, power = spell_details(actor,school,i)
        mp = max(price,min(actor["mp"],battle.charge_mp or price))
        limit = spell_capacity(battle,actor,school,i)
        gain = effective_mp(mp,limit)-effective_mp(price,limit)
        return mp, power+round(3*gain), limit, spell_heat(mp,limit)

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
