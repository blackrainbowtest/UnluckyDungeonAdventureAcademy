# Две половины одного эллипса. Дальняя рисуется до бойца, ближняя после.
# Геометрия в долях ширины спрайта, высота столбиков в тех же единицах.
init -69 python:
    renpy.register_shader("udaa.buff_aura", glsl=100, variables="""
        attribute vec2 a_tex_coord;
        uniform vec2 u_model_size;
        uniform float u_time;
        uniform vec3 u_aura_side;
        uniform vec3 u_aura_a;
        uniform vec3 u_aura_b;
        uniform vec3 u_aura_c;
        uniform vec3 u_aura_d;
        varying vec2 v_aura_pos;
        varying vec2 v_aura_cycle;
    """, vertex_50="""
        v_aura_pos = (a_tex_coord - vec2(0.5)) * u_model_size / u_model_size.x;
        v_aura_cycle = vec2(mod(u_time, 16.0) / 16.0 + u_aura_side.z,
                            mod(u_time, 4.0) * 1.5707963);
    """, fragment_200="""
        vec2 p = v_aura_pos;
        float side = u_aura_side.x;
        float depth = 0.21;
        float pi = 3.14159265;
        float aa = 0.85 / u_model_size.x;
        vec2 q = vec2(p.x, p.y / depth);
        float rad = length(q);
        // Signed distance approximation keeps the line weight even at the tips.
        float scale = rad / max(0.001, length(vec2(q.x, q.y / depth)));
        float outer = abs(rad - 0.445) * scale;
        float inner = abs(rad - 0.401) * scale;
        float split = smoothstep(-aa, aa, p.y * side);
        float band = 1.0 - smoothstep(0.001, 0.003 + aa, outer);
        float fine = 1.0 - smoothstep(0.0005, 0.002 + aa, inner);
        float glow = 1.0 - smoothstep(0.0, 0.016, outer);
        float ring = split * max(0.67 * fine, 0.91 * band + 0.09 * glow);

        // Snap the foot of each vertical bar to the projected circumference.
        float angle = acos(clamp(p.x / 0.445, -1.0, 1.0));
        float slot = floor(min(15.999, angle * (16.0 / pi))) + 0.5;
        float a = slot * (pi / 16.0);
        vec2 foot = vec2(cos(a), side * depth * sin(a)) * 0.445;
        float pulse = 0.5 + 0.32 * sin(v_aura_cycle.y * 3.0 + slot * 2.3 + side)
                          + 0.18 * sin(v_aura_cycle.y * 5.0 + slot * 1.2);
        float barHeight = 0.010 + 0.026 * pulse;
        float dx = abs(p.x - foot.x);
        float dy = foot.y - p.y;
        float bars = (1.0 - smoothstep(0.002, 0.005 + aa, dx))
            * smoothstep(-aa, aa, dy) * (1.0 - smoothstep(barHeight - aa, barHeight + aa, dy));

        // Eight hollow diamonds rotate on the outer orbit. Size is screen-aligned.
        float turn = atan(abs(q.y), q.x + 0.00001) * side / (2.0 * pi);
        float tick = floor((turn - v_aura_cycle.x) * 8.0 + 0.5);
        float orbit = (tick / 8.0 + v_aura_cycle.x) * (2.0 * pi);
        vec2 mark = abs(p - vec2(cos(orbit), depth * sin(orbit)) * 0.469);
        float diamond = split * (1.0 - smoothstep(0.001, 0.003 + aa,
                                    abs(mark.x + 0.65 * mark.y - 0.011)));
        float sector = floor(fract(turn - v_aura_cycle.x) * u_aura_side.y);
        vec3 tint = sector < 1.0 ? u_aura_a : (sector < 2.0 ? u_aura_b :
                   (sector < 3.0 ? u_aura_c : u_aura_d));
        float light = max(max(ring, diamond), bars * 0.88);
        float alpha = max(light, split * glow * 0.30);
        vec3 rgb = mix(tint, vec3(1.0), 0.37 * max(diamond, band * split));
        gl_FragColor = vec4(rgb * alpha, alpha);
    """)

init python:
    def squad_aura_model(channels, width, seed, front):
        colors = [Color(squad_stream_styles[key][0]).rgb for key in channels]
        model = Model(size=(width, round(width * .29))).grid_mesh(2, 2).shader("udaa.buff_aura")
        model.uniform("u_aura_side", (1.0 if front else -1.0, float(len(colors)), seed))
        for i, suffix in enumerate("abcd"):
            model.uniform("u_aura_" + suffix, colors[i % len(colors)])
        return model

    def squad_aura_clearance(unit, visual):
        if not squad_visible_streams(unit, visual):
            return 0
        size = squad_battle_sprite_size(unit)
        return round(size[0] * .125 - min(size) * .035)
