# Normalized emission points on the unflipped square cast portraits.
define cast_origins = {
    "nyra":(.88,.61), "momo":(.87,.58), "aurelia":(.87,.77),
    "riot":(.77,.72), "lirissa":(.77,.70), "embertail":(.90,.78),
    "ironclad":(.87,.71), "cave_bat":(.84,.33), "frost_crawler":(.86,.36),
    "stone_guardian":(.80,.55), "slime":(.74,.48), "mana_wisp":(.66,.50),
    "cult_leader":(.78,.66), "cultist_mage":(.79,.78), "vishap":(.88,.40),
}

# Normalized muzzle/palm coordinates from the top left of each physical attack.
define strike_origins = {
    "riot": {
        "combat_attack": (.797,.300), "combat_fast_attack": (.873,.443),
        "combat_heavy_attack": (.713,.443), "combat_critical": (.727,.473),
        "combat_skill": (.690,.333),
    },
    "lirissa": {
        "combat_attack": (.74,.45), "combat_fast_attack": (.83,.57),
        "combat_heavy_attack": (.61,.79), "combat_critical": (.69,.19),
        "combat_skill": (.76,.40),
    },
}

init python:
    def strike_origin(actor, pose):
        point = strike_origins.get(actor["entity"], {}).get(pose)
        if not point:
            return cast_point(actor, True)
        fx, fy = point
        x, y = squad_battle_position(actor)
        # Square art is bottom-aligned inside the perspective-scaled unit box.
        size = min(squad_battle_sprite_size(actor))
        return x + round((fx-.5)*size), y - round((1.-fy)*size)

    def cast_point(u, source=False, ground=False):
        x,y = squad_battle_position(u)
        size = min(squad_battle_sprite_size(u))
        if ground:
            return x,y
        fx,fy = cast_origins.get(u["entity"],(.81,.47)) if source else (.5,.44)
        sign = 1 if u["side"]=="ally" else -1
        return x+round(sign*(fx-.5)*size), y-round(size*(fy-squad_bottom_padding.get(u["entity"],0)))

    def cast_plan(battle, action, target, school, group, result, shot=None, pose=None):
        if (not shot and action not in ("spell","heal")) or target not in battle.units:
            return None
        actor = battle.units[battle.actor]
        if shot:
            school = shot
        if school not in cast_styles:
            school = "light"
        healing = action=="heal"
        friendly = actor["side"]==battle.units[target]["side"]
        stone = school=="earth" and not friendly
        goals = group or (target,)
        travel = .0 if goals==(battle.actor,) else .36 if friendly else cast_styles.get(school,cast_styles["light"])[0]
        missed = result in ("miss","evade")
        points = tuple(cast_point(battle.units[k],ground=stone) for k in goals)
        if missed:
            side = 1 if actor["side"]=="ally" else -1
            points = tuple((x+side*175,y-125) for x,y in points)
        origin = strike_origin(actor,pose) if shot else cast_point(actor,True)
        return dict(blocked=result=="block", school=school, origin=origin, travel=travel, stone=stone,
            rifle=school=="arrow" and actor["entity"]=="riot",
            destinations=points, shot_palette=strike_palette(actor["entity"]) if shot else None,
            color="#5affa1" if healing else spell_hues.get(school,"#abdeff"),
            friendly=friendly, missed=missed)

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

transform arc_flash(point):
    pos point anchor (.5,.5)
    zoom .6
    easeout .32 zoom 1.65 alpha 0.

# Flight time, arc height, impact particle shape, secondary highlight.
define cast_styles = {
    "arrow": (.27, 22, "shard", "#ffdf91"),
    "fire": (.46, 60, "ember", "#ffdf72"),
    "ice": (.34, 5, "shard", "#eaffff"),
    "dark": (.52, -48, "star", "#ff79ed"),
    "water": (.48, 96, "drop", "#a7fbff"),
    "wind": (.40, 38, "curl", "#d9ffb8"),
    "lightning": (.26, 0, "bolt", "#fbf0ff"),
    "light": (.37, 15, "star", "#fff9db"),
    "earth": (.38, 0, "rock", "#ffc76a"),
}

init python:
    def elemental_fragments():
        paths = {
            "ember":"M24 1 Q19 17 33 22 Q35 15 37 14 C49 48 6 55 10 30 Q11 21 24 1",
            "shard":"M22 0 L33 32 23 47 16 34Z",
            "star":"M24 0 Q26 21 44 24 Q26 26 24 48 Q22 26 4 24 Q22 21 24 0",
            "drop":"M24 4 Q48 39 24 43 Q0 39 24 4",
            "curl":"M5 40 Q-2 8 46 7 Q3 13 5 40",
            "bolt":"M31 0 L11 26 23 25 15 48 39 18 26 20Z",
            "rock":"M5 20 L19 6 35 9 44 29 28 43 8 36Z",
        }
        template = '<svg xmlns="http://www.w3.org/2000/svg" width="48" height="48"><path fill="white" d="%s"/></svg>'
        return {k:im.Data((template%v).encode("ascii"),k+"_particle.svg") for k,v in paths.items()}

define cast_fragments = elemental_fragments()

transform elemental_flight(start, end, seconds, lift, heading, mirror, school, tilt):
    subpixel True
    transform_anchor True
    anchor (.83,.5)
    pos start
    rotate heading
    yzoom mirror
    zoom .15 alpha .2
    easeout .06 zoom 1. alpha 1.
    parallel:
        linear (seconds-.06) pos end
    parallel:
        easeout ((seconds-.06)*.5) yoffset (-lift)
        easein ((seconds-.06)*.5) yoffset 0
    parallel:
        linear (.22*(seconds-.06)) alpha (.46 if school=="lightning" else 1.) zoom (1.17 if school=="dark" else 1.06)
        linear (.28*(seconds-.06)) alpha 1. zoom 1. rotate (heading-tilt*mirror)
        linear (.22*(seconds-.06)) alpha (.46 if school=="lightning" else 1.) zoom (1.17 if school=="dark" else 1.06)
        linear (.28*(seconds-.06)) alpha 1. zoom 1. rotate (heading+tilt*mirror)

transform elemental_debris(point,angle,dx,dy,scale,inward,fall):
    subpixel True
    anchor (.5,.5)
    pos point
    rotate angle
    zoom scale
    xoffset (dx if inward else 0)
    yoffset (dy if inward else 0)
    parallel:
        easeout .42 xoffset (0 if inward else dx) rotate (angle+55)
    parallel:
        easeout .22 yoffset (dy//2 if inward else dy)
        easein .20 yoffset (0 if inward else dy+fall)
    parallel:
        pause .10
        linear .32 zoom .12 alpha 0.

transform stone_rise(point):
    anchor (.5,1.)
    pos point
    yzoom .01 alpha 0.
    easein .09 yzoom .15 alpha .85
    easeout .18 yzoom 1.07 alpha 1.
    ease .11 yzoom 1.

transform stone_sink(point):
    anchor (.5,1.)
    pos point
    easein .28 yzoom .65 alpha 0.

transform elemental_ring(point,inward):
    pos point anchor (.5,.5)
    zoom (1.18 if inward else .22)
    alpha .9
    easeout .31 zoom (.06 if inward else 1.25) alpha 0.

screen elemental_attack(plan,goal,impact,school):
    $ duration,lift,shape,highlight = cast_styles[school]
    $ start = plan["origin"]
    $ art = "images/ui/combat/spells/"+school+(".svg" if school=="arrow" else ".webp")
    $ blocked = plan.get("blocked",False)
    $ tint = TintMatrix("#86ddff" if blocked else "#ffd27c" if school=="arrow" else plan["color"])
    $ ground = school=="earth"
    $ inward = school=="dark"
    if ground and not (impact and plan["missed"]):
        add art xysize (410,280) fit "contain" at (stone_sink(goal) if impact else stone_rise(goal))
    elif not impact:
        $ heading = math.degrees(math.atan2(goal[1]-start[1],goal[0]-start[0]))
        $ mirror = 1. if goal[0]>=start[0] else -1.
        if plan.get("rifle"):
            add strike_shapes["tracer"] matrixcolor TintMatrix(plan["shot_palette"][0]) at elemental_flight(start,goal,duration,0,heading,mirror,school,0)
        else:
            add art xysize (350,188) fit "contain" at elemental_flight(start,goal,duration,lift,heading,mirror,school,10 if school in ('fire','water','wind') else 0)
    if plan.get("shot_palette") and not impact:
        add strike_shapes["burst"] pos start xysize (142,142) matrixcolor TintMatrix(plan["shot_palette"][0]) at strike_flash()
    if impact and not plan["missed"] and plan.get("shot_palette"):
        use strike_splash(goal, plan["shot_palette"], 228, 1 if goal[0]>=start[0] else -1, blocked)
    elif impact and not plan["missed"]:
        $ point = (goal[0],goal[1]-40) if ground else goal
        add "images/ui/combat/spells/ripple.svg" matrixcolor tint at elemental_ring(point,inward)
        add "images/ui/combat/cast_orb.svg" matrixcolor TintMatrix(highlight) at arc_flash(point)
        for i in range(5 if blocked or school=="arrow" or len(plan["destinations"])>1 else 13):
            $ angle = i*2.4
            $ radius = 95+(i*47)%126
            $ dx = round(math.cos(angle)*radius)
            $ dy = round(math.sin(angle)*radius)
            $ fall = 95 if school in ("earth","water","ice") else -55 if school=="fire" else 0
            if ground or school=="water":
                $ dy = -abs(dy)-40
            $ shade = tint if i%3 else TintMatrix(highlight)
            add cast_fragments[shape] matrixcolor shade at elemental_debris(point,math.degrees(angle)+90,dx,dy,.42+i%4*.16,inward,fall)

screen cast_animation(plan,impact):
    $ hue = TintMatrix(plan["color"])
    $ orb = "images/ui/combat/cast_orb.svg"
    for goal in plan["destinations"]:
        if not plan["friendly"]:
            use elemental_attack(plan,goal,impact,plan.get("school","earth" if plan["stone"] else "light"))
        elif impact:
            add orb matrixcolor hue at arc_flash(goal)
            for i in range(6 if len(plan["destinations"])>1 else 11):
                $ radius = 75+(i*37)%90
                $ dx = round(math.cos(i*2.4)*radius*.48)
                add orb matrixcolor hue at arc_spark(goal,dx,-radius,.14+i%3*.055)
        elif plan["travel"]:
            for trail in range(5,-1,-1):
                $ size = .64*(1. if not trail else .53-.08*trail)
                add orb matrixcolor hue at arc_flight(plan["origin"],goal,plan["travel"]-trail*.021,trail*.021,size)
