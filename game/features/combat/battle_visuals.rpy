# Durations and offsets refer to the 2560 × 1440 virtual canvas.
define battle_motion = {
    "quick": (0.22, 0.28, 0.065, 18, 260, 8),
    "normal": (0.31, 0.34, 0.10, 28, 245, 12),
    "heavy": (0.47, 0.42, 0.19, 52, 230, 19),
}
define battle_visual_timing = {
    "effect": 0.50, "feedback": 0.36, "hit": 0.16, "critical": 0.20,
    "evade": 0.19, "selection": 0.20, "resource": 0.24, "enemy_ready": 0.30,
}
define battle_visual_style = {
    "selection_zoom": 1.05, "effect_zoom": 1.045, "evade_distance": 29,
    "critical_bonus": 6, "fallen_alpha": 0.24, "rise": 48,
    "hit_color": "#FFC5C6", "critical_color": "#FFCE76", "hp": "#9FE9B9", "mp": "#9FE5FF",
    "spell": "#CDA3FF", "block": "#ABDEEF", "ready": "#EFD8AB",
}
define battle_result_labels = {
    "miss": _("Промах"), "evade": _("Уклонение"), "block": _("Блок"),
    "critical": _("Крит!"),
}

init python:
    import re

    def battle_location_background(kind):
        if kind in bus_arena_sources:
            return bus_battle_art(kind)
        if not kind:
            return None
        prefix = "images/locations/battle/{}/".format(kind)
        files = [path for path in renpy.list_files()
                 if path.startswith(prefix) and "/" not in path[len(prefix):]
                 and path.lower().endswith((".png", ".webp", ".jpg", ".jpeg"))]
        for suffix in location_period_suffixes[game_calendar["time_of_day"]]:
            matching = [path for path in files if path.rsplit(".", 1)[0].endswith(suffix)]
            if matching:
                return renpy.random.choice(sorted(matching))
        variations = sorted(path for path in files if re.search(r"_\d+\.[^.]+$", path))
        if variations:
            return renpy.random.choice(variations)
        if files:
            return min(files)
        if kind.startswith("beginner_"):
            return battle_location_background("forest")
        return None

    def squad_select_on_field(battle, key, targetable):
        unit = battle.units[key]
        battle.inspect(key)
        battle.inspection_side = unit["side"]
        if targetable and unit["side"] == "enemy" and battle.selected_enemy != key:
            battle.selected_enemy = key
            battle.aim_part = False
        serial = battle.selection[1] if battle.selection else 0
        battle.selection = (key, serial + 1)

    def squad_ranged_weapon(unit):
        if unit["side"] == "enemy":
            return "arrow" if unit["entity"] == "cultist_archer" else "lightning" if unit["data"].get("role") == "caster" else None
        serial = equipment_loadout(unit["key"]).get("main_hand")
        gear = gear_instances.get(serial)
        if gear and (not gear.get("durability_enabled", True) or gear.get("durability_current")):
            key = gear["template_id"]
            kind = item_database.get(key, {}).get("weapon_type") or forge_blank_kind(key)
            if kind in ("bow", "crossbow", "gun", "rifle", "wand", "staff"):
                return "lightning" if kind in ("wand", "staff") else "arrow"
            if kind:
                return None
        return {"riot":"arrow", "lirissa":"lightning"}.get(unit["entity"])

    def squad_resolve_visual(battle, command=None):
        battle.riot_mark_triggered = False
        battle.lirissa_wall_triggered = False
        # Only the script loop invokes this. Screens consume the completed resolution.
        # Resolve before durability loss can break the weapon on this hit.
        family = strike_family(battle.units[battle.actor])
        ranged = squad_ranged_weapon(battle.units[battle.actor])
        # Resolution advances the clock before the current strike is displayed.
        turn_order = battle.turn_schedule(5, command[0] if command else None)
        before = {key: (unit["hp"], unit["mp"]) for key, unit in battle.units.items()}
        # Resolution mutates these fields before the approach is shown.
        before_pose = {key: dict(hp=u["hp"], streams=squad_buff_channels(u), boon_flags=squad_boon_flags(u),
                                 absorbed=u.get("barrier_absorbed",0), effects=dict(u["effects"]),
                                 charging=u.get("charging"), arm=u.get("arm"),
                                 barrier=u.get("barrier",0), blessings=dict(u.get("blessings",{})))
                       for key, u in battle.units.items()}
        if battle.selection:
            battle.selection = (None, battle.selection[1])
        support = battle.support_kind(command[0]) if command else None
        if command and command[0] == "heal" and battle.actor == "aurelia":
            support = "purify"
        caster = battle.units[battle.actor]
        school = (battle.school or magic_type(battle.actor)) if command else "lightning"
        if caster["entity"]=="vishap":
            school = "fire" if caster.get("warning")==1 else "earth"
        group = ()
        if command and party_support(battle.actor,support):
            group = tuple(u["key"] for u in battle.targets(command[0]))
        battle.outcome = None
        battle.resource_changes = []
        try:
            if command is None:
                battle.enemy_turn()
                used = True
            else:
                used = battle.ally_turn(*command)
            changes = tuple(battle.resource_changes)
        finally:
            battle.resource_changes = None

        if not used or battle.retreat:
            return used
        actor = battle.actor
        action, target, result = battle.outcome or (None, None, None)
        physical = {"part":"normal", "forgebreaker":"heavy"}.get(action,action)
        if action=="forgebreaker":
            family = "hammer"
        strike = "audio/sfx/strikes/{}_{}.ogg".format(family,physical) if physical in battle_motion else None
        if strike:
            strike = monster_cue(battle.units[actor], "attack") or strike
        approach, hold, windup, backswing, distance, shake = battle_motion.get(
            physical, (0, battle_visual_timing["effect"], 0, 0, 0, battle_motion["normal"][-1]))
        shot = ranged if physical in combat_physical_attacks and action != "forgebreaker" else None
        if shot:
            approach = windup = 0
            hold = battle_visual_timing["effect"]
        dx = dy = back_x = back_y = 0
        if approach:
            x, y = squad_battle_position(battle.units[actor])
            tx, ty = squad_battle_position(battle.units[target])
            distance += sum((squad_battle_sprite_size(battle.units[k])[0]-515)*.35 for k in (actor,target))
            length = ((tx - x) ** 2 + (ty - y) ** 2) ** 0.5
            if length:
                nx, ny = (tx - x) / length, (ty - y) / length
                travel = max(0, length - distance)
                dx, dy = int(nx * travel), int(ny * travel)
                back_x, back_y = int(-nx * backswing), int(-ny * backswing)

        recoil = {}
        numbers = {}
        reactions = {}
        for key, stat, delta in changes:
            if delta < 0 and stat in ("hp", "part"):
                if key != actor:
                    ax, ay = squad_battle_position(battle.units[actor])
                    bx, by = squad_battle_position(battle.units[key])
                    length = max(1., math.hypot(bx-ax, by-ay))
                    recoil[key] = ((bx-ax)/length, (by-ay)/length)
                primary_hit = key == target and key not in reactions
                kind = result if primary_hit and result in ("critical", "block") else "hit"
                numbers.setdefault(key, []).append((kind, delta, stat))
                if reactions.get(key) not in ("critical", "block"):
                    reactions[key] = kind
            elif delta > 0:
                numbers.setdefault(key, []).append((stat, delta, stat))
                reactions.setdefault(key, stat)

        if result in ("miss", "evade", "block", "ready"):
            reactions[target] = result
            if result != "ready":
                numbers.setdefault(target, []).insert(0, (result, None, None))
        if action in combat_passives.get(actor,{}) or action in ("talent", "charge", "spell", "heal", "forgebreaker"):
            reactions.setdefault(actor, "ready" if action == "charge" else "spell")
        # Compare values too: refreshing an existing blessing may not add a stream.
        for key, unit in battle.units.items():
            if unit["side"] != "ally" or not unit["hp"] or key == actor or key in reactions:
                continue
            prior = before_pose[key]
            if (unit.get("barrier",0) > prior["barrier"]
                    or any(value > prior["blessings"].get(stat,(0,0))
                           for stat,value in unit.get("blessings",{}).items())
                    or unit["effects"].get("rally",0) > prior["effects"].get("rally",0)
                    or set(squad_buff_channels(unit)) - set(prior["streams"])):
                reactions[key] = "buff"
        if not (reactions or battle.feedback):
            return used
        if not reactions:
            hold = battle_visual_timing["feedback"]
        ally_hit = any(stat == "hp" and delta < 0 and battle.units[key]["side"] == "ally"
                       for key, stat, delta in changes)
        battle.visual = dict(actor=actor, turn_order=turn_order, riot_mark=battle.riot_mark_triggered, lirissa_wall=battle.lirissa_wall_triggered,
            action=command[0] if command else action, target=target, before=before, before_pose=before_pose, impact=False,
                             support=support, resolved=action,
                             approach=approach, hold=hold, windup=windup, strike=strike, result=result,
                             contact=bool(approach and result not in ("miss","evade")),
                             dx=dx, dy=dy, back_x=back_x, back_y=back_y, shake=shake,
                             recoil=recoil, ally_hit=ally_hit,
                             numbers=numbers, reactions=reactions)
        # A crit or passive can replace the commanded attack sprite.
        pose = combat_pose(battle.visual, caster) if shot else None
        battle.visual["cast"] = cast_plan(battle,action,target,school,group,result,shot,pose)
        return used

    def squad_sprite_reaction(visual, key, living):
        kind = visual["reactions"].get(key)
        faded = 1.0 if living else battle_visual_style["fallen_alpha"]
        if key in visual.get("recoil", {}):
            nx, ny = visual["recoil"][key]
            distance = {"critical": 48, "block": 16}.get(kind, 32)
            return battle_damage(round(nx*distance), round(ny*distance), faded)
        if kind in ("hit", "critical", "block"):
            critical = kind == "critical"
            shake = visual["shake"] + (battle_visual_style["critical_bonus"] if critical else 0)
            return battle_hit_shake(battle_visual_timing["critical" if critical else "hit"], shake, faded)
        if not living:
            return battle_fall(battle_visual_timing["critical"], faded)
        if kind == "evade":
            direction = 1 if visual["dx"] >= 0 else -1
            return battle_dodge(battle_visual_timing["evade"], direction * battle_visual_style["evade_distance"])
        if kind == "buff":
            return battle_glow(visual["hold"], "#ffdf95", battle_visual_style["effect_zoom"])
        if kind in ("hp", "mp", "spell", "ready"):
            return battle_glow(battle_visual_timing["effect"], battle_visual_style[kind], battle_visual_style["effect_zoom"])
        return Transform()

transform battle_lunge(approach, windup, back_x, back_y, dx, dy, perspective):
    subpixel True
    xoffset 0 yoffset 0 xzoom 1. yzoom 1.
    easeout windup xoffset back_x yoffset back_y xzoom 1.08 yzoom .84
    parallel:
        easein (approach - windup) xoffset dx yoffset dy
    parallel:
        easeout ((approach-windup)*.7) xzoom (1.22*(.4+.6*perspective)) yzoom (.91*(.4+.6*perspective))
        easein ((approach-windup)*.3) xzoom (1.12*perspective) yzoom (.95*perspective)

# Switch the child without restarting stride, perspective or recoil.
transform squad_pose_change(start_art, end_art, delay):
    start_art
    pause delay
    end_art

define squad_contact_time = .10

transform battle_lunge_return(duration, dx, dy, perspective):
    subpixel True
    xoffset dx yoffset dy xzoom (1.12*perspective) yzoom (.95*perspective)
    easeout .055 xzoom (.92*perspective) yzoom (1.07*perspective)
    pause (squad_contact_time - .055)
    parallel:
        easeout (duration-squad_contact_time) xoffset 0 yoffset 0
    parallel:
        easeout (duration-squad_contact_time) xzoom 1. yzoom 1.

transform battle_damage(dx, dy, faded):
    subpixel True
    parallel:
        xoffset 0 yoffset 0
        easeout .065 xoffset dx yoffset dy
        ease .185 xoffset 0 yoffset 0
    parallel:
        # Hot red shadows and white highlights for one frame at 60 Hz.
        matrixcolor (BrightnessMatrix(.19) * TintMatrix("#ff7777") * BrightnessMatrix(.78) * ContrastMatrix(2.))
        pause (1./60)
        matrixcolor IdentityMatrix()
    parallel:
        alpha 1.
        block:
            linear .055 alpha .38
            linear .07 alpha 1.
            repeat 2
        alpha faded

transform party_damage_fade:
    alpha .90
    easeout .26 alpha 0.

transform battle_hit_shake(duration, amplitude, faded):
    parallel:
        xoffset 0
        linear (duration / 5) xoffset amplitude
        linear (duration / 5) xoffset int(-amplitude * 0.83)
        linear (duration / 5) xoffset int(amplitude * 0.5)
        linear (duration / 5) xoffset int(-amplitude * 0.25)
        linear (duration / 5) xoffset 0
    parallel:
        alpha 1.0
        easeout duration alpha faded

transform battle_dodge(duration, distance):
    xoffset 0
    easeout (duration * 0.4) xoffset distance
    easein (duration * 0.6) xoffset 0

transform battle_fall(duration, faded):
    alpha 1.0
    easeout duration alpha faded

transform battle_glow(duration, color, peak):
    transform_anchor True
    matrixcolor IdentityMatrix()
    zoom 1.0
    easeout (duration * 0.35) zoom peak matrixcolor (TintMatrix(color) * BrightnessMatrix(0.23))
    easein (duration * 0.65) zoom 1.0 matrixcolor IdentityMatrix()

transform battle_selection_pulse(duration, peak):
    transform_anchor True
    zoom 1.0
    easeout (duration / 2) zoom peak yoffset -30
    easein (duration / 2) zoom 1.0 yoffset 0

transform dash_echo(v, fraction):
    subpixel True
    alpha 0.
    pause (v["windup"]+(v["approach"]-v["windup"])*fraction)
    alpha (.18+.22*fraction)
    xzoom 1.15 yzoom .9
    easeout .115 alpha 0. xzoom .97

transform dash_wave(angle, delay):
    anchor (.5,.5)
    alpha 0. zoom .28 rotate angle
    pause delay
    linear .035 alpha .84 zoom .68
    easeout .12 alpha 0. zoom 1.45

# The two swatches are the trail and the hot edge of a physical strike.
define strike_palettes = {
    "nyra": ("#18dfff", "#c0f9ff"),
    "momo": ("#ff5799", "#ffe1ec"),
    "aurelia": ("#ffbe31", "#fff6cf"),
    "ironclad": ("#ff872a", "#ffe2a1"),
    "embertail": ("#ff3521", "#ffcd55"),
    "lirissa": ("#578fff", "#c9fdff"),
    "riot": ("#ff1686", "#ffabd9"),
}

init python:
    def strike_palette(entity):
        return strike_palettes.get(entity, ("#ff864e", "#ffe3ad"))

    # Bake the shapes once. ATL moves and tints the same masks on every hit.
    def strike_masks():
        paths = {
            "tracer": (210, 48, """
                <path opacity=".36" d="M0 24L166 5Q194 24 166 43Z"/>
                <path d="M18 24L166 17Q184 24 166 31Z"/>"""),
            "wake": (512, 216, """
                <path opacity=".26" d="M0 109L478 77L506 121Z M76 30L411 11L464 37Z M37 190L444 165L498 190Z"/>
                <path d="M1 104L455 89L494 106Z M95 30L413 20L441 29Z M124 59L369 51L349 60Z M63 185L437 175L490 184Z M180 142L371 133L398 140Z"/>
                <path opacity=".75" d="M233 5H368L338 9Z M0 156L210 150L189 156Z M142 211L405 204L375 211Z"/>"""),
            "burst": (320, 320, """
                <path opacity=".32" d="M4 170L107 131L68 49L157 103L259 23L218 129L316 159L216 187L272 270L162 211L83 295L108 193Z"/>
                <path d="M0 173L128 142L51 48L145 120L174 4L184 123L290 44L201 148L318 152L194 179L257 289L165 196L111 318L131 184L41 214L111 174Z"/>"""),
            "cut": (320, 320, """
                <path d="M8 303Q194 221 307 10Q224 233 8 303Z M112 278Q212 237 268 151Q229 229 112 278Z"/>"""),
        }
        template = '<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" fill="white">%s</svg>'
        return {name: im.Data((template % data).encode("ascii"), "strike_"+name+".svg")
                for name, data in paths.items()}

define strike_shapes = strike_masks()

# Local to the moving fighter, so the wake follows the same acceleration
# and perspective as the body even when the target is in another lane.
transform strike_wake(delay, duration, heading, stretch):
    subpixel True
    transform_anchor True
    anchor (1.,.5)
    rotate_pad False
    rotate heading
    alpha 0. xzoom .03
    pause delay
    easeout (duration*.6) alpha .93 xzoom stretch
    linear (duration*.4) alpha .52 xzoom (stretch*.8)

screen strike_trail(v, size, palette):
    $ distance = math.hypot(v["dx"],v["dy"])
    if distance > 30:
        $ angle = math.degrees(math.atan2(v["dy"],v["dx"]))
        $ span = v["approach"] - v["windup"]
        $ length = min(1.35, distance/570.)
        for shade, factor in ((palette[0],1.),(palette[1],.66)):
            add strike_shapes["wake"] pos (.5,.53) matrixcolor TintMatrix(shade) yzoom (min(size)/515.*factor) at strike_wake(v["windup"],span,angle,length*factor)

transform strike_flash(angle=0):
    anchor (.5,.5)
    rotate angle
    zoom .38 alpha 1.
    easeout .045 zoom 1.15
    easeout .12 zoom .42 alpha 0.

transform strike_splinter(angle, radius):
    anchor (.5,.5)
    rotate angle
    subpixel True
    easeout .2 xoffset int(radius*math.cos(math.radians(angle))) yoffset int(radius*math.sin(math.radians(angle))) alpha 0. zoom .4

screen strike_splash(point, palette, reach, facing, blocked=False, secondary=False):
    $ main, edge = ("#65ccff","#defaff") if blocked else palette
    $ tilt = -16 if facing > 0 else 16
    $ mask = "images/ui/combat/spells/ripple.svg" if blocked else strike_shapes["burst"]
    add mask xysize (reach,reach) pos point matrixcolor TintMatrix(main) at strike_flash(tilt)
    add strike_shapes["burst"] xysize (reach//2,reach//2) pos point matrixcolor TintMatrix(edge) at strike_flash(-tilt)
    if not (blocked or secondary):
        add strike_shapes["cut"] xysize (reach,reach) pos point xzoom facing matrixcolor TintMatrix(edge) at strike_flash()
    for n in range(4 if secondary else 9):
        $ radius = reach*(.42+.08*(n%4))
        add Solid(main if n%2 else edge) xysize (reach//6,5) pos point at strike_splinter(n*137+tilt,radius)

transform strike_kick(amount):
    subpixel True
    offset (0,0)
    easeout .035 xoffset amount yoffset 3
    easein .05 xoffset int(-amount*.45) yoffset -2
    easeout .075 offset (0,0)

screen dash_trail(v,art,x,y,w,h,palette):
    $ dx,dy = v["dx"],v["dy"]
    $ angle = math.degrees(math.atan2(dy,dx))
    for i in range(4):
        $ f = .08+i*.18
        $ part = 1.-math.cos(f*math.pi/2.)
        $ px = x+int(v["back_x"]*(1-part)+dx*part)
        $ py = y+int(v["back_y"]*(1-part)+dy*part)
        $ scale = squad_motion_scale(y,py-y)
        fixed at dash_echo(v,f):
            xcenter px
            ypos py
            yanchor 1.
            xysize (w,h)
            add art align (.5,1.) zoom scale
    if dx or dy:
        add "images/ui/combat/dash_wave.svg" matrixcolor TintMatrix(palette[0]) pos (x,y-h//2) at dash_wave(angle,v["windup"])

screen strike_contact(battle,v):
    $ attacker = battle.units[v["actor"]]
    $ palette = strike_palette(attacker["entity"])
    $ ax = squad_battle_position(attacker)[0]
    # A full block need not subtract HP. Secondary targets must actually take damage.
    for victim in [v["target"]] + [k for k in v["recoil"] if k != v["target"]]:
        $ body = battle.units[victim]
        $ secondary = victim != v["target"]
        $ px, py = squad_battle_position(body)
        $ facing = 1 if px >= ax else -1
        $ width, height = squad_battle_sprite_size(body)
        $ center = (px-facing*int(width*.21), py-int(height*.46))
        $ power = 1.28 if v["reactions"].get(victim) == "critical" else 1.
        $ reach = round((152+v["shake"]*7)*power*(.55 if secondary else 1.)*min(1.22,width/515.))
        use strike_splash(center, palette, reach, facing, v["reactions"].get(victim)=="block", secondary)

transform run_stride(delay, step, facing):
    subpixel True
    transform_anchor True
    rotate 0
    ease delay rotate (5*facing)
    parallel:
        ease (step*1.6) rotate (8*facing)
        ease (step*.4) rotate (-4*facing)
    parallel:
        easeout (step*.5) yoffset -18
        easein (step*.5) yoffset 0
        repeat 2

transform run_brake(facing):
    transform_anchor True
    rotate (-4*facing)
    easeout .055 rotate (-6*facing)
    ease .105 rotate 0

transform heel_mark(delay, age, facing):
    anchor (.5,.5)
    xzoom facing
    alpha 0.
    pause delay
    alpha (.46*(1.-age/.32))
    linear (.32-age) alpha 0.

transform heel_cloud(delay, age, facing):
    anchor (.5,1.)
    xzoom facing
    alpha 0.
    pause delay
    zoom (.45+age*4) alpha (.8*(1.-age/.18))
    xoffset int(-facing*280*age) yoffset int(-110*age)
    linear (.18-age) zoom 1.17 alpha 0. xoffset (-50*facing) yoffset -20

screen battle_tracks(v, x, y, facing):
    # The impact screen replaces the approach. Resume each mark at its existing age.
    $ travel = v["approach"]-v["windup"]
    for n in range(3):
        $ part = 1.-math.cos(n*math.pi/4.)
        $ px = x+round(v["back_x"]*(1-part)+v["dx"]*part)
        $ py = y+round(v["back_y"]*(1-part)+v["dy"]*part)+(5 if n==1 else -5)
        if v["impact"]:
            $ elapsed = travel*(1.-n*.5)
            add "images/ui/combat/heel.svg" pos (px,py) at heel_mark(0.,elapsed,facing)
            if elapsed < .18:
                add "images/ui/combat/puff.svg" pos (px-22*facing,py) at heel_cloud(0.,elapsed,facing)
        elif n < 2:
            $ delay = v["windup"]+travel*n*.5
            add "images/ui/combat/heel.svg" pos (px,py) at heel_mark(delay,0.,facing)
            add "images/ui/combat/puff.svg" pos (px-22*facing,py) at heel_cloud(delay,0.,facing)

# Short-lived overlays only. Fixed trajectories keep redraws independent of combat RNG.
transform impact_dust(dx, dy, span, puff_scale):
    anchor (.5,.5)
    subpixel True
    zoom .25 alpha 0.
    parallel:
        easeout span xoffset dx yoffset dy zoom puff_scale
    parallel:
        linear .045 alpha .68
        linear (span-.045) alpha 0.

transform impact_cinder(dx, dy, span):
    anchor (.5,.5)
    subpixel True
    parallel:
        easeout span xoffset dx
    parallel:
        easeout (span*.42) yoffset dy
        easein (span*.58) yoffset 32
    parallel:
        alpha 1. zoom 1.
        linear span alpha 0. zoom .32

screen combat_impact_debris(battle, v):
    $ sparks = strike_palette(battle.units[v["actor"]]["entity"])
    $ strong = v["result"] == "critical" or v["resolved"] in ("heavy", "forgebreaker")
    for victim, direction in v["recoil"].items():
        $ body = battle.units[victim]
        $ px, py = squad_battle_position(body)
        $ w, h = squad_battle_sprite_size(body)
        $ facing = 1 if direction[0] >= 0 else -1
        $ primary = victim == v["target"]
        $ radius = min(165, max(64, int(w*.31))) if primary else 65
        $ span = min(.38 if strong else .29, v["hold"])
        $ center = (px-facing*int(w*.21), py-int(h*.46))
        for n in range(4 if strong and primary else 2):
            $ drift = int(facing*radius*(.55+.34*n))
            add "images/ui/combat/puff.svg" pos center at impact_dust(drift, -28-23*n, span, (1.55 if primary else .85)+.18*n)
        if strong and primary:
            for n in (-1,1):
                add "images/ui/combat/puff.svg" pos (px,py-10) at impact_dust(n*radius,-26,span,1.95)
        for n in range(9 if strong and primary else 5 if primary else 3):
            $ dx = int(facing*radius*(.48+(n*37%13)*.16)) * (-1 if n%4==0 else 1)
            $ dy = -int(radius*(.25+(n*17%9)*.15))
            $ edge = 9+(n%3)*5
            add cast_fragments["star"] matrixcolor TintMatrix(sparks[n%2]) xysize (edge,edge) pos center at impact_cinder(dx,dy,span)
