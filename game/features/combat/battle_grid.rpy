# Размер в клетках (глубина, число полос). Боевые роли задаются в enemy_growth.
define enemy_footprints = {
    "slime": (1,1), "beetle": (1,1), "cave_rat": (1,1), "cave_bat": (1,1),
    "cave_moth": (1,1), "mana_wisp": (1,1), "rootling": (1,1), "sporecap": (1,1),
    "venom_spider": (1,1), "silk_spider": (1,1), "moss_slug": (1,1),
    "ember_lizard": (2,1), "frost_crawler": (2,1), "blade_stalker": (2,1),
    "shade_hound": (2,1), "acid_centipede": (3,1), "ash_salamander": (2,1),
    "crystal_crab": (2,2), "cave_mimic": (2,2), "stone_guardian": (2,2),
    "basalt_construct": (3,2), "forest_queen": (3,2), "sewer_weaver": (3,2),
    "vishap": (3,3),
}

# The boss room steps end near y=760. Keep the far edge below them
# and leave room for the action panel (y=1120) at the near edge.
define squad_horizon = 268
define squad_floor_near = 1132

init python:
    def squad_cells(unit):
        # Allies and battles saved before multi-cell formations have only an anchor.
        return unit.get("cells") or (unit["cell"],)

    def squad_touching(a, b):
        return any(abs(x-u) + abs(y-v) == 1
                   for x,y in squad_cells(a) for u,v in squad_cells(b))

    def squad_enemy_layout(enemies):
        # Pack large rectangles first, retaining the original turn and reward keys.
        if not 1 <= len(enemies) <= 9:
            raise ValueError("A formation must contain 1 to 9 enemies")
        sizes = [enemy_footprints.get(key, (1,1)) for key, depth in enemies]
        placed = [None] * len(enemies)

        def pack(order, used, large):
            if not order:
                return True
            i = order[0]
            w,h = sizes[i]
            depth = enemies[i][1] if len(enemies) > 1 else 0
            lane = (1,0,2)[i % 3]
            starts = [(d,l) for d in range(4-w) for l in range(4-h)]
            # Avoid placing a small support directly in front of a large silhouette.
            def priority(p):
                d,l = p
                # Keep escorts beside tall units whenever a free column exists.
                # A valid tile behind a large sprite can still be invisible.
                stacked = any(d <= x < d+w for x,y in large)
                covered = any(d <= x < d+w and y < l for x,y in large)
                return stacked, (depth == 0 and d != 0), covered, abs(d-min(depth, 3-w)), abs(2*(l-lane)+h-1)
            starts.sort(key=priority)
            for d,l in starts:
                cells = tuple((x,y) for y in range(l,l+h) for x in range(d,d+w))
                if not used.isdisjoint(cells):
                    continue
                occupied = used.union(cells)
                if pack(order[1:], occupied, large.union(cells) if len(cells)>1 else large):
                    placed[i] = cells
                    return True
            return False

        # Oversized custom packs keep every participant. Compact support before the leader.
        smaller = {(3,3):(3,2), (3,2):(2,2), (2,2):(2,1), (3,1):(2,1), (2,1):(1,1)}
        while True:
            order = sorted(range(len(sizes)), key=lambda i: (-sizes[i][0]*sizes[i][1], enemies[i][1], i))
            if sum(w*h for w,h in sizes) <= 9 and pack(order, set(), set()):
                return placed
            i = max(i for i,size in enumerate(sizes) if size in smaller)
            sizes[i] = smaller[sizes[i]]

    # Lane 0 is farthest from the camera. Both sides share the same horizon.
    def squad_floor_scale(lane):
        return 1.0 / (1.0 + .22 * (3 - lane))

    def squad_floor_point(side, depth, lane):
        scale = squad_floor_scale(lane)
        # Shared corners keep the mirrored wedge and click masks aligned.
        offset = (54 + 382 * depth) * scale
        return round(1280 + (-offset if side == "ally" else offset)), round(squad_horizon + (squad_floor_near - squad_horizon) * scale)

    def squad_motion_scale(y, offset):
        return 1.0 + offset / float(y - squad_horizon)

    def squad_unit_lane(unit):
        lane = max(l for d,l in squad_cells(unit))
        return lane + (.55, .60, .82)[lane]

    def squad_battle_position(unit):
        cells = squad_cells(unit)
        depth = sum(d for d,l in cells) / float(len(cells)) + .5
        first = min(l for d,l in cells)
        last = max(l for d,l in cells)
        if first != last:
            # Center in the projected bounds. The inner extreme lies on
            # the far edge, the outer one on the wider near edge.
            far = squad_floor_point(unit["side"], min(d for d,l in cells), first)
            near = squad_floor_point(unit["side"], max(d for d,l in cells)+1, last + 1)
            return (far[0]+near[0])//2, (far[1]+near[1])//2
        return squad_floor_point(unit["side"], depth, squad_unit_lane(unit))

    def squad_battle_sprite_size(unit):
        width,height = {1:(515,590), 2:(670,635), 3:(890,890), 4:(760,725), 6:(970,790),
                        9:(1110,850)}[len(squad_cells(unit))]
        # Мимик выглядит как мелкий наземный противник независимо от площади группы.
        if unit["entity"] == "cave_mimic":
            width, height = 515, 590
        scale = squad_floor_scale(squad_unit_lane(unit)) / squad_floor_scale(2.5)
        return round(width * scale), round(height * scale)

    def squad_footprint_width(unit):
        depths = [d for d, lane in squad_cells(unit)]
        lane = squad_unit_lane(unit)
        left = squad_floor_point(unit["side"], min(depths), lane)[0]
        right = squad_floor_point(unit["side"], max(depths)+1, lane)[0]
        return abs(right-left)

    def squad_art_key(unit):
        return "cave_beetle" if unit["entity"] == "beetle" else unit["entity"]

    def squad_render_size(unit):
        # Keep the logical box for movement and HUD. Scale all living poses
        # together so an extended blade never makes the attacker shrink.
        w, h = squad_battle_sprite_size(unit)
        # Vishap owns the full enemy field. Allow the horns and tail past
        # the tile edges, reserving room for recoil and the selection pulse.
        if unit["entity"] == "vishap" and len(squad_cells(unit)) == 9:
            side = round(h * 1.40)
            return side, side
        aspect, span, height = squad_standing_bounds.get(squad_art_key(unit), (1., 1., 1.))
        if unit["side"] == "ally":
            # Match standing height within each row. A shield, tail or weapon
            # may extend past the cell without shrinking the entire fighter.
            scale = min(1., .83 / height)
            return round(w*scale), round(h*scale)
        scale = min(1., squad_footprint_width(unit)*.98 / (min(w, h*aspect)*span))
        return round(w*scale), round(h*scale)

    def squad_visible_hp(unit, visual):
        # Damage has already been resolved while the strike is still travelling.
        if visual and not visual["impact"]:
            return visual["before"][unit["key"]][0]
        return unit["hp"]

    def squad_sprite_order(units, visual, moving):
        # Stable sort preserves perspective within each layer.
        return sorted(units, key=lambda u: 2 if u["key"] == moving else
                      int(bool(squad_visible_hp(u, visual) or u.get("rebirth"))))

    def squad_fallen_layout(unit, x, y, size):
        entity = unit["entity"]
        bounds = squad_defeated_bounds.get(squad_art_key(unit))
        if not bounds:
            return x, y + round(min(size)*squad_bottom_padding.get(entity, 0)), size
        aspect, span, center, floor = bounds
        side = unit["side"]
        if side == "enemy":
            center = 1. - center
        # Limit the silhouette, not transparent margins. Never enlarge a small
        # body to fill a boss footprint. Keep the source aspect even on mobile.
        width = min(size[0], size[1]*aspect, squad_footprint_width(unit)*.96/span)
        w, h = round(width), round(width/aspect)
        return x + round((.5-center)*w), y + round((1.-floor)*h), (w,h)

    # Center the falloff in local UVs, independent of the device's canvas scale.
    renpy.register_shader("udaa.ground_shadow", variables="""
        attribute vec2 a_tex_coord;
        varying vec2 v_ground_pos;
    """, vertex_200="""
        v_ground_pos = a_tex_coord * 2.0 - 1.0;
    """, fragment_200="""
        float r2 = dot(v_ground_pos, v_ground_pos);
        float alpha = .48 * (1.0 - smoothstep(.0, 1.0, r2))
                    + .25 * (1.0 - smoothstep(.0, .24, r2));
        gl_FragColor = vec4(vec3(0.086, 0.055, 0.149) * alpha, alpha);
    """)

    def SquadGroundShadow(span):
        return Model(size=(span, span // 7)).grid_mesh(2, 2).shader("udaa.ground_shadow")

    class SquadTile(renpy.Displayable):
        # Render and hit-test the same four projected corners.
        def __init__(self, side, cell, color=None, edges=(), accent=None, **kwargs):
            super(SquadTile, self).__init__(**kwargs)
            d,l = cell
            vertices = [squad_floor_point(side, d+u, l+v) for u,v in ((0,0),(1,0),(1,1),(0,1))]
            left = min(x for x,y in vertices)-4
            top = vertices[0][1]-4
            self.origin = (left, top)
            self.points = [(x-left, y-top) for x,y in vertices]
            self.bounds = (max(x for x,y in self.points)+5, self.points[2][1]+5)
            self.color, self.edges = color, edges
            self.accent = accent

        def render(self, width, height, st, at):
            rv = renpy.Render(*self.bounds)
            canvas = rv.canvas()
            points = self.points
            canvas.polygon(self.color or "#ffffff", points)
            if not self.color:
                return rv
            for i in range(4):
                if i not in self.edges:
                    canvas.line("#e8eaff58", points[i], points[(i+1)%4], 3)
                canvas.circle("#fff4d994", points[i], 4)
            for i in self.edges:
                canvas.line(self.color[:7]+"9c", points[i], points[(i+1)%4], 4)
            if self.accent:
                # Inner glow follows the perimeter, keeping shared cell borders thin.
                for i in self.edges:
                    a, b = points[i], points[(i+1)%4]
                    canvas.line(self.accent+"88", a, b, 8)
                    canvas.line(self.accent+"ff", a, b, 4)
                    for x,y in (a,b):
                        tip = (round(x+(a[0]+b[0]-2*x)*.13), round(y+(a[1]+b[1]-2*y)*.13))
                        canvas.line("#fff2ca", (x,y), tip, 4)
            return rv

    def squad_grid_tiles(battle, selected, affected):
        owners = {(u["side"], cell): u for u in battle.living() for cell in squad_cells(u)}
        for side in ("ally","enemy"):
            for d in range(3):
                for l in range(3):
                    unit = owners.get((side,(d,l)))
                    color = "#ffffff0b"
                    edges = ()
                    accent = None
                    if unit:
                        key = unit["key"]
                        color = "#75dbc62b" if side == "ally" else "#ff92742d"
                        if key == battle.actor:
                            color = combat_turn_colors[side] + "48"
                        if unit in affected:
                            color = "#65ebad66" if side == "ally" else "#ff924948"
                        if (unit is selected or key == getattr(battle,"hover_unit",None)
                                or (not selected and battle.selection and battle.selection[0] == key)):
                            color = "#ffda7555"
                        if side == "enemy" and selected is not None and (unit is selected or unit in affected):
                            accent = "#ff4761" if unit is selected else "#ffb535"
                            color = accent + ("85" if unit is selected else "65")
                        neighbors = ((d,l-1),(d+1,l),(d,l+1),(d-1,l))
                        edges = tuple(i for i,c in enumerate(neighbors) if c not in squad_cells(unit))
                    yield SquadTile(side,(d,l),color,edges,accent)

# Secondary damage uses the victim's defence and never rolls another weapon proc.
define heavy_patterns = {
    "cross": (_("Крест"), 50),
    "square": (_("Квадрат"), 35),
    "pierce": (_("На клетку за целью"), 60),
}

init python:
    def heavy_pattern(actor):
        serial = equipment_loadout(actor["key"]).get("main_hand")
        gear = gear_instances.get(serial)
        if gear and (not gear.get("durability_enabled", True) or gear.get("durability_current")):
            key = gear["template_id"]
            kind = item_database.get(key, {}).get("weapon_type") or forge_blank_kind(key)
            if "rapier" in key or kind in ("dagger", "bow", "spear", "rapier"):
                return "pierce"
            if kind == "hammer" or key == "gear_guild_fists":
                return "square"
            return "cross"
        if actor["key"] == "riot":
            return "pierce"
        return "square" if actor["key"] == "ironclad" else "cross"

    def heavy_neighbors(battle, actor, target):
        shape = heavy_pattern(actor)
        if shape == "cross":
            return battle.adjacent_enemies(target)
        offsets = ((1, 0),) if shape == "pierce" else tuple(
            (dx, dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1))
        zone = {(x+dx, y+dy) for x,y in squad_cells(target) for dx,dy in offsets}
        return [u for u in battle.living("enemy")
                if u is not target and not zone.isdisjoint(squad_cells(u))]

    def heavy_secondary_damage(battle, actor, enemy):
        base, miss = battle.ally_attack_values(actor, enemy, "heavy")
        return max(1, base * heavy_patterns[heavy_pattern(actor)][1] // 100)

    def squad_secondary_targets(battle, actor, target, action):
        if not target or target["side"] != "enemy":
            return []
        if action in combat_passives.get(actor["key"],{}):
            return technique_neighbors(battle,target,combat_passive_effect(actor["key"],action))
        if action in ("forgebreaker", "iron_bomb"):
            return battle.adjacent_enemies(target)
        if action == "heavy" and not (battle.aim_part and battle.can_aim_part(action, target)):
            return heavy_neighbors(battle, actor, target)
        return []

transform squad_target_glow:
    alpha 1.
    ease .65 alpha .73
    ease .65 alpha 1.
    repeat
