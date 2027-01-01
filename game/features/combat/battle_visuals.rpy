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
            cast=cast_plan(battle,action,target,school,group,result,shot),
            action=command[0] if command else action, target=target, before=before, before_pose=before_pose, impact=False,
                             support=support, resolved=action,
                             approach=approach, hold=hold, windup=windup, strike=strike, result=result,
                             contact=bool(approach and result not in ("miss","evade")),
                             dx=dx, dy=dy, back_x=back_x, back_y=back_y, shake=shake,
                             recoil=recoil, ally_hit=ally_hit,
                             numbers=numbers, reactions=reactions)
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

transform dash_wind(angle, delay, dx, dy):
    anchor (.5,.5)
    subpixel True
    alpha 0. rotate angle
    pause delay
    linear .035 alpha .82
    easein .095 xoffset dx yoffset dy alpha 0.

transform strike_flash:
    anchor (.5,.5)
    zoom .38 alpha 1.
    easeout .045 zoom 1.15
    easeout .12 zoom .42 alpha 0.

transform strike_splinter(angle, radius):
    anchor (.5,.5)
    rotate angle
    subpixel True
    easeout .16 xoffset int(radius*math.cos(math.radians(angle))) yoffset int(radius*math.sin(math.radians(angle))) alpha 0. zoom .4

transform strike_kick(amount):
    subpixel True
    offset (0,0)
    easeout .035 xoffset amount yoffset 3
    easein .05 xoffset int(-amount*.45) yoffset -2
    easeout .075 offset (0,0)

screen dash_trail(v,art,x,y,w,h):
    $ dx,dy = v["dx"],v["dy"]
    $ angle = math.degrees(math.atan2(dy,dx))
    $ travel = v["approach"]-v["windup"]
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
    add "images/ui/combat/dash_wave.svg" pos (x,y-h//2) at dash_wave(angle,v["windup"])
    for j in (-2,-1,1,2):
        $ length = max(84,min(470,int(math.hypot(dx,dy)*.45)))
        add Solid("#dcf6ff") xysize (length,3 if abs(j)==2 else 6) pos (x+int(dx*.33),y-h//2+65*j) at dash_wind(angle,v["windup"]+travel*.25,int(dx*.38),int(dy*.38))

screen strike_contact(battle,v):
    $ target = battle.units[v["target"]]
    $ tx,ty = squad_battle_position(target)
    $ tw,th = squad_battle_sprite_size(target)
    $ side = 1 if v["dx"]>=0 else -1
    $ cx,cy = tx-side*int(tw*.21),ty-int(th*.46)
    $ color = "#a3eaff" if v["result"]=="block" else "#ffd172"
    $ reach = 80+v["shake"]*6
    add "images/ui/treasure/star.svg" xysize (reach,reach) pos (cx,cy) at strike_flash
    for i in range(10):
        add Solid(color if i%2 else "#fffdeb") xysize (reach//3,6) pos (cx,cy) at strike_splinter(i*36+13,reach*(.7+.3*(i%2)))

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
            add "images/ui/treasure/star.svg" xysize (edge,edge) pos center at impact_cinder(dx,dy,span)
