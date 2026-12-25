# Durations and offsets refer to the 2560 × 1440 virtual canvas.
define battle_motion = {
    "quick": (0.17, 0.28, 0.0, 0, 300, 8),
    "normal": (0.26, 0.34, 0.0, 0, 275, 12),
    "heavy": (0.43, 0.42, 0.13, 34, 270, 19),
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

    def squad_resolve_visual(battle, command=None):
        # Only the script loop invokes this. Screens consume the completed resolution.
        before = {key: (unit["hp"], unit["mp"]) for key, unit in battle.units.items()}
        if battle.selection:
            battle.selection = (None, battle.selection[1])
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
        combat_fx(action,result)
        physical = "normal" if action == "part" else action
        approach, hold, windup, backswing, distance, shake = battle_motion.get(
            physical, (0, battle_visual_timing["effect"], 0, 0, 0, battle_motion["normal"][-1]))
        dx = dy = back_x = back_y = 0
        if approach:
            x, y = squad_battle_position(battle.units[actor])
            tx, ty = squad_battle_position(battle.units[target])
            length = ((tx - x) ** 2 + (ty - y) ** 2) ** 0.5
            if length:
                nx, ny = (tx - x) / length, (ty - y) / length
                travel = max(0, length - distance)
                dx, dy = int(nx * travel), int(ny * travel)
                back_x, back_y = int(-nx * backswing), int(-ny * backswing)

        numbers = {}
        reactions = {}
        for key, stat, delta in changes:
            if delta < 0 and stat in ("hp", "part"):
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
        if action in ("talent", "charge", "spell", "forgebreaker"):
            reactions.setdefault(actor, "ready" if action == "charge" else "spell")
        if not (reactions or battle.feedback):
            return used
        if not reactions:
            hold = battle_visual_timing["feedback"]
        battle.visual = dict(actor=actor, action=command[0] if command else action, target=target, before=before, impact=False,
                             approach=approach, hold=hold, windup=windup,
                             dx=dx, dy=dy, back_x=back_x, back_y=back_y, shake=shake,
                             numbers=numbers, reactions=reactions)
        return used

    def squad_sprite_reaction(visual, key, living):
        kind = visual["reactions"].get(key)
        faded = 1.0 if living else battle_visual_style["fallen_alpha"]
        if kind in ("hit", "critical", "block"):
            critical = kind == "critical"
            shake = visual["shake"] + (battle_visual_style["critical_bonus"] if critical else 0)
            return battle_hit_shake(battle_visual_timing["critical" if critical else "hit"], shake, faded)
        if not living:
            return battle_fall(battle_visual_timing["critical"], faded)
        if kind == "evade":
            direction = 1 if visual["dx"] >= 0 else -1
            return battle_dodge(battle_visual_timing["evade"], direction * battle_visual_style["evade_distance"])
        if kind in ("hp", "mp", "spell", "ready"):
            return battle_glow(battle_visual_timing["effect"], battle_visual_style[kind], battle_visual_style["effect_zoom"])
        return Transform()

transform battle_lunge(approach, windup, back_x, back_y, dx, dy):
    xoffset 0 yoffset 0
    easeout windup xoffset back_x yoffset back_y
    easein (approach - windup) xoffset dx yoffset dy

transform battle_lunge_return(duration, dx, dy):
    xoffset dx yoffset dy
    easeout duration xoffset 0 yoffset 0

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
