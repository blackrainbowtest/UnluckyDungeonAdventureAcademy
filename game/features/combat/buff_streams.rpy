# Порядок, цвет, период, смещение фазы и радиус не зависят от соседних потоков.
# Шаг 4/9 исключает совпадение фаз даже для пар со вторым витком.
define squad_stream_styles = {
    "atk": ("#FF5959", 1.6, 0/9., .34),
    "spd": ("#42E5DE", 1.0, 4/9., .40),
    "hp":  ("#73E98A", 2.0, 8/9., .31),
    "mp":  ("#579BFF", 2.4, 3/9., .37),
    "matk": ("#EA87FF", 1.7, 7/9., .36),
    "def": ("#FFC357", 2.1, 2/9., .41),
    "mdef": ("#A695FF", 2.3, 6/9., .39),
    "eva": ("#D3FF89", 1.2, 1/9., .33),
    "barrier": ("#FFF2B4", 2.6, 5/9., .42),
}

init python:
    def squad_active_buffs(unit):
        active = set()
        if unit.get("effects", {}).get("rally", 0) > 0:
            active.add("atk")
        for source in ("tonics", "blessings"):
            for stat, (amount, turns) in unit.get(source, {}).items():
                if stat in spell_buff_stats and amount > 0 and turns > 0:
                    active.add(stat)
        if unit.get("buff_turns", 0) > 0:
            for stat, amount in combat_talent_bonuses.get(unit.get("buff"), {}).items():
                if stat in spell_buff_stats and amount > 0:
                    active.add(stat)
        for stat, turns in unit.get("infusions", {}).items():
            if stat in ("hp", "mp") and turns > 0:
                active.add(stat)
        if unit.get("barrier", 0) > 0:
            active.add("barrier")
        return active

    def squad_buff_channels(unit):
        if unit.get("hp", 1) <= 0:
            return ()
        active = squad_active_buffs(unit)
        # Ярость усиливает удар без записи в effects.
        if unit.get("side") == "enemy" and "rage" in enemy_behaviors(unit) and Enrage.bonus(unit):
            active.add("atk")
        # The aura shader accepts four colors. All statuses remain in inspect.
        return tuple(key for key in squad_stream_styles if key in active)[:4]

    def squad_visible_streams(unit, visual):
        if visual and not visual["impact"]:
            prior = visual.get("before_pose", {}).get(unit["key"], {})
            if "streams" in prior:
                return prior["streams"]
        return squad_buff_channels(unit)

# Узкая лента вместо полноэкранной текстуры. Вершины описывают спираль,
# фрагменты рисуют штрих и знак. Обе половины используют одни часы GPU.
init -69 python:
    renpy.register_shader("udaa.buff_stream", variables="""
        attribute vec2 a_tex_coord;
        uniform vec2 u_model_size;
        uniform float u_time;
        uniform vec4 u_stream_path;
        uniform vec4 u_stream_color;
        uniform vec2 u_stream_kind;
        varying vec4 v_stream;
    """, vertex_50="""
        float rise = 1.0 - a_tex_coord.y;
        float phase = mod(u_time, u_stream_path.x) / u_stream_path.x;
        float orbit = u_stream_path.y + mod(u_time, 4.0) * 0.25;
        float angle = 6.2831853 * (rise + orbit);
        float head = fract(phase - u_stream_path.y + 0.90);
        float headX = u_stream_path.z * cos(6.2831853 * (head + orbit)) * (1.0 - 0.24 * head);
        float offset = a_tex_coord.x - 0.5;
        gl_Position.x = u_model_size.x * (0.5 + offset * 0.22
            + u_stream_path.z * cos(angle) * (1.0 - 0.24 * rise));
        // Keep the icon upright even at the steepest point on the ribbon.
        v_stream = vec4(offset, rise, sin(angle), (gl_Position.x / u_model_size.x - 0.5 - headX) / 0.16);
    """, fragment_200="""
        float x = v_stream.w;
        float h = v_stream.y;
        float phase = mod(u_time, u_stream_path.x) / u_stream_path.x;
        float t = fract(h - phase + u_stream_path.y);
        float side = smoothstep(-0.08, 0.08, v_stream.z * u_stream_path.w);
        float fade = smoothstep(0.0, 0.13, h) * (1.0 - smoothstep(0.75, 1.0, h));
        float tail = smoothstep(0.18, 0.86, t) * (1.0 - smoothstep(0.88, 0.96, t));
        float d = abs(v_stream.x);
        float kind = u_stream_kind.x;
        if (kind == 1.0) d = abs(d - 0.072);
        float core = 1.0 - smoothstep(0.014, 0.054, d);
        float halo = 1.0 - smoothstep(0.04, 0.17, d);
        float y = (t - 0.90) * u_stream_kind.y;
        float mark;
        if (kind == 0.0) {
            mark = max(abs(x) + y * 0.48 - 0.085, abs(y) - 0.18);
        } else if (kind == 1.0) {
            mark = max(abs(abs(x) + y - 0.08) - 0.042, abs(x) - 0.19);
        } else if (kind == 2.0) {
            mark = max(min(abs(x), abs(y)) - 0.055, max(abs(x), abs(y)) - 0.16);
        } else if (kind >= 4.0) {
            mark = abs(abs(x) + abs(y) - 0.15) - 0.036;
        } else {
            mark = length(vec2(x, y + 0.035)) - 0.125 + 0.42 * max(y, 0.0);
        }
        float glyph = 1.0 - smoothstep(-0.012, 0.018, mark);
        float strength = max(glyph, (0.36 + 0.64 * tail) * (0.68 * core + 0.23 * halo));
        float alpha = strength * side * fade * u_stream_color.a;
        gl_FragColor = vec4(mix(u_stream_color.rgb * (0.48 + 0.52 * core), vec3(1.0), 0.38 * glyph) * alpha, alpha);
    """)

init python:
    def squad_stream_offsets(count):
        # Второй виток с противоположной стороны. Основная фаза не меняется.
        return (0.0, 0.5) if count <= 2 else (0.0,)

    def squad_stream_model(channel, size, front, count, seed):
        color, period, phase, radius = squad_stream_styles[channel]
        width, height = size
        opacity = (.78 if front else .52) / (1.0 + .1 * (count - 1))
        if count <= 2:
            opacity *= .74
        # Only the narrow, curved strip is shaded. No copy of the fighter texture.
        return (Model(size=size).grid_mesh(2, 41).shader("udaa.buff_stream")
            .uniform("u_stream_path", (period, phase + seed, radius, 1.0 if front else -1.0))
            .uniform("u_stream_color", Color(color).rgb + (opacity,))
            .uniform("u_stream_kind", (float(tuple(squad_stream_styles).index(channel)), height / (.16 * width))))

transform squad_stream_clock:
    pause .033
    repeat

screen squad_stream_layer(channels, size, base, seed, front):
    add squad_aura_model(channels, size[0], seed, front) at squad_stream_clock:
        xalign .5
        ypos 1.0
        yanchor .5
        yoffset -base
    for channel index channel in channels:
        for offset index offset in squad_stream_offsets(len(channels)):
            add squad_stream_model(channel, size, front, len(channels), seed + offset) at squad_stream_clock:
                xalign .5
                yalign 1.0
                yoffset -base
