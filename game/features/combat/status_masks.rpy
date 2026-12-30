# One offscreen texture per affected fighter. Keep floor, HUD and auras outside.
define squad_masks_enabled = True

init -69 python:
    renpy.register_shader("udaa.status_mask", variables="""
        uniform sampler2D tex0;
        uniform vec2 u_model_size;
        uniform float u_time;
        uniform float u_mask_seed;
        uniform float u_head_shift;
        uniform vec4 u_surface;
        uniform vec4 u_bind;
        uniform vec4 u_marks;
        uniform vec2 u_drops;
        varying vec2 v_tex_coord;
    """, fragment_functions="""
        float ud_hash(vec2 p) {
            vec3 q = fract(p.xyx * vec3(.1031,.11369,.13787));
            q += dot(q, q.yzx + 19.19);
            return fract((q.x + q.y) * q.z);
        }
        float ud_line(float d, float w) {
            return 1.0 - smoothstep(w, w + .004, abs(d));
        }
    """, fragment_280="""
        vec2 uv = v_tex_coord;
        float t = mod(u_time, 60.) + u_mask_seed;
        vec2 px = 1.0 / u_model_size;
        float a = gl_FragColor.a;
        vec3 c = gl_FragColor.rgb;
        float rim = 0.;
        if (u_surface.x + u_surface.y + u_surface.w > 0.) {
            vec2 off = max(px*2., vec2(.009));
            float edge = min(texture2D(tex0,uv+vec2(off.x,0.)).a,texture2D(tex0,uv-vec2(off.x,0.)).a);
            edge = min(edge,min(texture2D(tex0,uv+vec2(0.,off.y)).a,texture2D(tex0,uv-vec2(0.,off.y)).a));
            rim = max(0., a-edge);
        }
        if (u_surface.x > 0.) {
            float wave = sin(uv.x*76.+t*6.+sin(uv.y*32.+t*9.));
            vec2 sampleUV = uv + vec2(.008*wave, .038+.022*wave+.012*sin(uv.x*143.-t*5.));
            float flame = max(0.,texture2D(tex0,clamp(sampleUV,0.,1.)).a-a);
            float hot = .55+.45*sin(uv.y*58.+t*10.+wave);
            if (u_surface.y < .5) {
                c = mix(c, vec3(1.,.29,.035)*a, .12+.38*rim);
                c += vec3(.45,.31,.03)*rim*hot;
                float fire = flame*(.38+.57*hot);
                c += vec3(1.,.12+.47*hot,.018)*fire;
                a += fire;
            }
            vec2 dust = uv*vec2(19.,10.) + vec2(.21*sin(t*3.+uv.y*11.),t*1.8);
            float spark = ud_line(length((fract(dust)-.5)*vec2(1.,.46)),.052)
                * step(.72,ud_hash(floor(dust))) * smoothstep(.0,.28,uv.y);
            c = mix(c,vec3(1.,.72,.12),spark);
            a = mix(a,1.,spark);
        }
        if (u_bind.x > 0.) {
            vec2 p = (uv-vec2(.47,.57))*vec2(1.,1.15);
            float r = length(p);
            float angle = atan(p.y,p.x+.00001) + .12*sin(11.*r);
            float spoke = abs(sin(6.*angle))*r/6.;
            float loop = abs(fract(11.*r + .18*cos(12.*angle))-.5)/11.;
            float silk = max(ud_line(spoke,.0015), ud_line(loop,.001));
            float cord = ud_line(abs(p.y+.24*p.x+.022*sin(p.x*9.))-.12,.005);
            float web = max(.78*silk,.94*cord)*smoothstep(.14,.38,uv.y);
            c = mix(c,vec3(.82,.94,1.)*a,web);
        }
        if (u_surface.y > 0.) {
            vec2 ice = uv*vec2(14.,10.);
            float facet = ud_hash(floor(ice)+step(fract(ice.x),fract(ice.y)));
            float frost = .22+.24*facet+.35*rim;
            c = mix(c,vec3(.46,.83,1.)*a,frost);
            float needle = pow(max(0.,cos(uv.x*148.)),6.);
            float icicle = max(0.,texture2D(tex0,max(vec2(0.),uv-vec2(0.,needle*.055))).a-a);
            c += vec3(.46,.87,1.)*icicle;
            a += icicle;
            vec2 snow = uv*8.;
            float seed = ud_hash(floor(snow));
            vec2 q = fract(snow)-.5;
            float ray = abs(sin(3.*atan(q.y,q.x+.0001)))*length(q);
            float flake = (1.-smoothstep(.012,.038,ray))*(1.-smoothstep(.08,.11+.09*seed,length(q)))
                * smoothstep(.54,.9,seed)*(.5+.5*sin(3.*t+seed*44.));
            c = mix(c,vec3(.91,.99,1.),flake);
            a = mix(a,1.,flake);
        }
        if (u_surface.z > 0.) {
            vec2 mist = vec2(uv.x*10.+.16*sin(uv.y*15.+t*4.),uv.y*6.);
            float seed = ud_hash(floor(mist));
            float age = fract(t*.64+seed*7.);
            vec2 p = fract(mist)-vec2(.5,.74-.48*age);
            float radius = (.07+.13*seed)*smoothstep(0.,.5,age);
            float d = length(p*vec2(1.,1.65));
            float bubble = (1.-smoothstep(.015,.046,abs(d-radius))) * step(.62,seed)
                * smoothstep(0.,.2,age)*(1.-smoothstep(.8,1.,age));
            c = mix(c,vec3(.38,.85,.08)*a,.12+.09*sin(mist.x+t*4.));
            c = mix(c,vec3(.68,1.,.13),bubble);
            a = mix(a,1.,bubble);
        }
        if (u_surface.w > 0.) {
            float j = floor(t*6.);
            float run = uv.x+.036*sin(uv.y*47.+j)+.015*sin(uv.y*100.);
            float bolt = ud_line(abs(run-.5)-.258,.003);
            bolt = max(bolt,ud_line(run+.27*uv.y-.87,.001)*step(.28,uv.y)*step(uv.y,.59));
            float flash = (.4+.6*ud_hash(vec2(j,2.))) * smoothstep(.02,.23,uv.y) * (1.-smoothstep(.78,.98,uv.y));
            c += vec3(.4,.42,.1)*rim*flash;
            c = mix(c,vec3(1.,.93,.38),bolt*flash);
            a = mix(a,1.,bolt*flash);
        }
        if (u_bind.y > 0.) {
            float h = uv.y+.09*sin(uv.x*6.+.24*sin(t*3.));
            float d = abs(abs(h-.62)-.119);
            float vine = 1.-smoothstep(.029,.036,d);
            vec3 tint = mix(vec3(.24,.06,.33),vec3(.87,.35,.78),1.-smoothstep(.0,.026,d));
            float ring = length(vec2(fract(uv.x*19.)-.5,d*19.));
            tint += vec3(.38,.36,.18)*(1.-smoothstep(.025,.08,abs(ring-.2)));
            c = mix(c,tint*a,vine);
        }
        if (u_bind.z > 0.) {
            float blink = ud_line(uv.y-.26-u_head_shift+.015*sin(uv.x*16.),.037);
            c = mix(c,vec3(.035,.012,.081)*a,blink*.94);
        }
        if (u_bind.w > 0.) {
            vec2 p = (uv-vec2(.68,.56))*vec2(1.,.9);
            float shield = ud_line(max(abs(p.x)-.066, max(-p.y-.067, p.y+.59*abs(p.x)-.091)),.005);
            float crack = ud_line(p.x-.012*sin(p.y*87.),.004)*step(abs(p.y),.075);
            float mark = max(shield,crack);
            c = mix(c,vec3(1.,.56,.21),mark);
            a = mix(a,1.,mark);
        }
        if (u_marks.x + u_marks.y > 0.) {
            vec2 p = (uv-vec2(.5,.109+u_head_shift))*vec2(1.,2.75);
            float angle = atan(p.y,p.x+.00001);
            float r = length(p);
            float turn = angle-2.25*t;
            vec2 q = vec2(r-.166,.166*(mod(turn+1.0472,2.0944)-1.0472));
            q.y *= 1.65;
            float star = 1.-smoothstep(.032,.041,length(q)*(.95+.36*cos(5.*atan(q.y,q.x+.0001))));
            float orbit = ud_line(r-.213-.018*sin(3.*turn),.005)*step(.23,fract(turn*.63662));
            float mark = max(u_marks.x*star,u_marks.y*orbit);
            c = mix(c,vec3(1.,.86,.19),mark);
            a = mix(a,1.,mark);
        }
        if (u_marks.z > 0.) {
            vec2 p = vec2(abs(uv.x-.5)+.005*sin(t*23.),uv.y);
            float line = ud_line(p.x+.12*p.y-.25,.006);
            line = max(line,ud_line(p.x+.13*p.y-.29,.004));
            float dread = line*smoothstep(.08,.19,p.y)*(1.-smoothstep(.28,.44,p.y));
            c = mix(c,vec3(.10,.024,.17),dread);
            a = mix(a,1.,dread);
        }
        if (u_marks.w > 0.) {
            vec2 p = vec2(abs(uv.x-.5)-.25,uv.y-.69+u_head_shift-.07*sin(t*3.));
            float arrow = ud_line(abs(p.x)+p.y-.034,.007)*step(abs(p.x),.053);
            c = mix(c,vec3(.55,.78,1.),arrow);
            a = mix(a,1.,arrow);
        }
        if (u_drops.x + u_drops.y > 0.) {
            vec2 v = uv*vec2(10.,5.);
            vec2 cell = floor(v);
            float seed = ud_hash(cell);
            float h = fract(t*1.3+seed);
            vec2 p = fract(v)-vec2(.5,.18+.64*h);
            float d = length(p*vec2(1.,1.35))+.59*max(-p.y,0.);
            float red = u_drops.y < .5 ? 1. : u_drops.x*step(.5,seed);
            float drop = (1.-smoothstep(.083,.121,d))*step(.46,ud_hash(cell.yx+3.))*sin(h*3.14159);
            c = mix(c,mix(vec3(.24,.78,1.),vec3(1.,.07,.13),red)*a,drop);
        }
        gl_FragColor = vec4(min(c,vec3(a)),a);
    """)

transform squad_mask_pass(surface, bindings, marks, drops, seed, head_shift=0.):
    mesh True
    shader "udaa.status_mask"
    u_surface surface
    u_bind bindings
    u_marks marks
    u_drops drops
    u_mask_seed seed
    u_head_shift head_shift
    pause .033
    repeat

init python:
    def squad_mask_flags(effects, baked=None):
        return tuple(tuple(float(k != baked and effects.get(k,0) > 0) for k in group)
                     for group in (("burn","freeze","poison","shock"),
                                   ("web","tentacles","blind","armor_break"),
                                   ("stun","daze","fear","slow"),("bleed","wet")))

    def squad_mask_art(art, unit, visual, living, resting=False):
        if not squad_masks_enabled or not living:
            return art
        effects = unit["effects"]
        if visual and not visual["impact"]:
            effects = visual.get("before_pose",{}).get(unit["key"],{}).get("effects",effects)
        if not effects:
            return art
        # Only suppress the mark present in the actual legacy frame.
        pose = combat_pose(None if resting else visual, dict(unit,effects=effects))
        baked = None
        if pose in squad_status_frames and pose != "combat_debuff":
            entity = unit["entity"]
            if unit["side"] == "ally":
                embedded = squad_ally_frame(entity,pose) == pose
            else:
                embedded = not (entity=="stone_guardian" and not unit["arm"]) and enemy_combat_art(entity,pose) is not None
            if embedded:
                baked = next((k for k,p in squad_status_poses if p==pose and k in effects),None)
        flags = squad_mask_flags(effects,baked)
        if not any(map(any,flags)):
            return art
        seed = sum(map(ord,unit["key"])) % 19 * .13
        shift = squad_bottom_padding.get(unit["entity"], 0.) * .66
        return squad_mask_pass(*flags, seed, shift)(art)
