# One contest per hostile effect. Scripted effects and debug applications bypass rolls.
define contested_effects = ("stun","daze","blind","slow","fear","shock","freeze","web","tentacles","taunt")
define technique_control = {"momo_sweep":"daze","finisher":"blind","riot_mark":"slow"}

init python:
    def control_chance(battle,source,target,effect,base):
        if effect in target.get("data",{}).get("immunities",()):
            return 0
        if effect not in contested_effects or base<=0:
            return base
        if target["key"]=="aurelia" and effect in ("web","tentacles"):
            return 0
        gap = battle.stat(source,"control")-battle.stat(target,"control")
        bonus = 10 if source["key"]=="ironclad" and effect=="taunt" else 0
        if target["key"] in ("embertail","ironclad"):
            bonus -= 10
        return max(1,min(90,base+bonus+max(-25,min(25,2*gap))))

    def technique_chance(battle,actor,target,key,effect):
        base = (55 if key in technique_control else 75) + 2*(active_rank(actor["key"],key)-1)
        return control_chance(battle,actor,target,effect,base)
