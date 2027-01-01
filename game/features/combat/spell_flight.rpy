# Normalized emission points on the unflipped square cast portraits.
define cast_origins = {
    "nyra":(.88,.61), "momo":(.87,.58), "aurelia":(.87,.77),
    "riot":(.77,.72), "lirissa":(.77,.70), "embertail":(.90,.78),
    "ironclad":(.87,.71), "cave_bat":(.84,.33), "frost_crawler":(.86,.36),
    "stone_guardian":(.80,.55), "slime":(.74,.48), "mana_wisp":(.66,.50),
    "cult_leader":(.78,.66), "cultist_mage":(.79,.78), "vishap":(.88,.40),
}

init python:
    def cast_point(u, source=False, ground=False):
        x,y = squad_battle_position(u)
        size = min(squad_battle_sprite_size(u))
        if ground:
            return x,y
        fx,fy = cast_origins.get(u["entity"],(.81,.47)) if source else (.5,.44)
        sign = 1 if u["side"]=="ally" else -1
        return x+round(sign*(fx-.5)*size), y-round(size*(fy-squad_bottom_padding.get(u["entity"],0)))

    def cast_plan(battle, action, target, school, group, result):
        if action not in ("spell","heal") or target not in battle.units:
            return None
        actor = battle.units[battle.actor]
        healing = action=="heal"
        friendly = actor["side"]==battle.units[target]["side"]
        stone = school=="earth" and not friendly
        goals = group or (target,)
        travel = .0 if goals==(battle.actor,) else .36 if friendly or stone else .46
        return dict(origin=cast_point(actor,True), travel=travel, stone=stone,
            destinations=tuple(cast_point(battle.units[k],ground=stone) for k in goals),
            color="#5affa1" if healing else spell_hues.get(school,"#abdeff"),
            friendly=friendly, missed=result in ("miss","evade"))

transform arc_flight(origin,goal,duration,delay,scale):
    subpixel True
    anchor (.5,.5)
    pos origin
    zoom .1 alpha 0.
    pause delay
    easeout .075 zoom scale alpha 1.
    parallel:
        linear (duration-.075) pos goal
    parallel:
        easeout ((duration-.075)/2) yoffset -57
        easein ((duration-.075)/2) yoffset 0
    parallel:
        linear (duration-.075) rotate 285
    parallel:
        ease .09 zoom (scale*1.22)
        ease .09 zoom scale
        repeat 3

transform arc_spark(point,dx,dy,scale):
    subpixel True
    pos point anchor (.5,.5)
    zoom scale
    easeout .43 xoffset dx yoffset dy zoom .08 alpha 0.

transform arc_spire(point,offset,height):
    pos point anchor (.5,1.)
    xoffset offset
    yzoom .01
    easeout .24 yzoom height
    easein .12 yzoom (height*.86)

transform arc_flash(point):
    pos point anchor (.5,.5)
    zoom .6
    easeout .32 zoom 1.65 alpha 0.

screen cast_animation(plan,impact):
    $ hue = TintMatrix(plan["color"])
    $ orb = "images/ui/combat/cast_orb.svg"
    for goal in plan["destinations"]:
        if impact:
            if not plan["missed"]:
                add orb matrixcolor hue at arc_flash(goal)
                for i in range(11):
                    $ angle = i*2.4
                    $ radius = 75+(i*37)%90
                    $ dx = round(math.cos(angle)*radius*(.48 if plan["friendly"] else 1.))
                    $ dy = -radius if plan["friendly"] or plan["stone"] else round(math.sin(angle)*radius)
                    add orb matrixcolor hue at arc_spark(goal,dx,dy,.14+i%3*.055)
        elif plan["stone"]:
            for offset,height in ((-62,.66),(65,.77),(0,1.)):
                add "images/ui/combat/cast_spire.svg" at arc_spire(goal,offset,height)
        elif plan["travel"]:
            for trail in range(5,-1,-1):
                $ size = (.64 if plan["friendly"] else 1.)*(1. if not trail else .53-.08*trail)
                add orb matrixcolor hue at arc_flight(plan["origin"],goal,plan["travel"],trail*.021,size)
