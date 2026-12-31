# One offscreen texture per affected fighter. Keep floor, HUD and auras outside.
define squad_masks_enabled = True

init -69 python:
    renpy.register_shader("udaa.status_mask", variables="""
        uniform sampler2D tex0;
        uniform vec2 u_model_size;
        uniform float u_time;
        uniform float u_mask_seed;
        uniform float u_head_shift;
        uniform vec3 u_halo;
        uniform vec2 u_eye_offset;
        uniform vec4 u_boon;
        uniform vec4 u_magic;
        uniform vec4 u_ward;
        uniform float u_ward_flash;
        uniform vec4 u_surface;
        uniform vec4 u_bind;
        uniform vec4 u_marks;
        uniform vec2 u_drops;
        uniform vec2 u_sleep_silence;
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
        float ud_smoke(vec2 p, float period) {
            vec2 cell = floor(p);
            vec2 f = fract(p);
            f = f*f*(3.-2.*f);
            // Wrap both rows so interpolation crosses the loop seam.
            vec2 nextRow = vec2(cell.x, mod(cell.y+1.,period));
            cell.y = mod(cell.y,period);
            return mix(mix(ud_hash(cell),ud_hash(cell+vec2(1.,0.)),f.x),
                       mix(ud_hash(nextRow),ud_hash(nextRow+vec2(1.,0.)),f.x),f.y);
        }
        // A strand splits and rejoins under tension. The two thinner
        // fibres bow by different amounts along each length of silk.
        float ud_silk(float y, float x, float pitch, float phase) {
            float lane = floor(y / pitch + .5);
            float d = y - lane * pitch;
            float q = x * 19. + phase + lane * 2.3;
            float flex = sin(q);
            float width = .0025 + .0011 * cos(q * 1.7);
            float core = abs(d) - width;
            float fine = abs(d - .014 * flex - .006 * sin(q * 2.1)) - .001;
            float filament = abs(d + .027 * flex * flex) - .0006;
            return min(core, min(fine,filament));
        }
        // Transparent gaps only carry silk if there is a grip on each
        // side. Use the original sprite alpha, never another status effect.
        float ud_span(vec2 uv, float alpha) {
            if (alpha > .99) return alpha;
            vec2 grip = vec2(0.);
            for (int i=1; i<=7; i++) {
                vec2 dx = vec2(.064 * float(i),0.);
                if (min(grip.x,grip.y) > .99) break;
                grip = max(grip, vec2(
                    texture2D(tex0, max(uv-dx,vec2(0.))).a,
                    texture2D(tex0, min(uv+dx,vec2(1.))).a));
            }
            return max(alpha, min(grip.x,grip.y));
        }
    """, fragment_280="""
        vec2 uv = v_tex_coord;
        float t = mod(u_time, 60.) + u_mask_seed;
        vec2 px = 1.0 / u_model_size;
        float a = gl_FragColor.a;
        vec3 c = gl_FragColor.rgb;
        float rim = 0.;
        if (u_surface.x + u_surface.y + u_surface.w + u_boon.w > 0.) {
            vec2 off = max(px*2., vec2(.009));
            float edge = min(texture2D(tex0,uv+vec2(off.x,0.)).a,texture2D(tex0,uv-vec2(off.x,0.)).a);
            edge = min(edge,min(texture2D(tex0,uv+vec2(0.,off.y)).a,texture2D(tex0,uv-vec2(0.,off.y)).a));
            rim = max(0., a-edge);
        }
        // Buffs share this pass with status masks. Keep the face unobscured.
        float buffCycle = fract((mod(u_time,3.)+u_mask_seed)/3.);
        float beat = 6.2831853*buffCycle;
        vec2 bp = uv-.5;
        float edgeFade = 1.-smoothstep(.44,.5,max(abs(bp.x),abs(bp.y)));
        if (u_boon.z > 0.) {
            // Offset copies stay behind the original silhouette.
            float drift = .055+.023*sin(beat*2.);
            float echo = texture2D(tex0,clamp(uv+vec2(drift,0.),0.,1.)).a;
            echo += .46*texture2D(tex0,clamp(uv+vec2(1.73*drift,.006),0.,1.)).a;
            float alphaEcho = echo*.42*(1.-a)*edgeFade;
            c += vec3(.61,1.,.73)*alphaEcho;
            a += alphaEcho;
        }
        if (u_boon.w > 0.) {
            float heat = .5+.5*sin(beat*3.-uv.y*5.);
            float spread = .015+.022*heat;
            float haze = 0.;
            for (int i=0; i<6; i++) {
                float angle = float(i)*1.04719755;
                vec2 offset = spread*vec2(cos(angle),sin(angle)+.5);
                haze += texture2D(tex0,clamp(uv+offset,0.,1.)).a;
            }
            float blaze = (1.-a)*min(1.,haze*.36)*edgeFade;
            c += vec3(1.,.065,.027)*blaze;
            a += blaze;
            c = mix(c,vec3(1.,.08,.018)*a,.13*heat+.7*rim);
        }
        if (u_boon.y > 0.) {
            // Narrow, staggered streaks accelerate past the fighter.
            vec2 lane = vec2(uv.x,uv.y+.18*uv.x)*vec2(1.,16.);
            float seed = ud_hash(vec2(floor(lane.y),5.));
            float age = fract(buffCycle*3.+seed);
            float dx = uv.x-.04-age*.85;
            float dy = abs(fract(lane.y)-.5);
            float streak = (1.-smoothstep(.037,.105,dy))*smoothstep(-.32,.0,dx)
                *(1.-smoothstep(.0,.025,dx))*sin(age*3.14159)*edgeFade
                *smoothstep(.18,.45,uv.y)*(1.-.67*a);
            c = mix(c,vec3(.24,1.,.93),streak);
            a = mix(a,1.,streak);
        }
        if (u_boon.x > 0.) {
            float age = fract(buffCycle*2.+step(.5,uv.x)*.5);
            float x = abs(abs(bp.x)-.32);
            float y = uv.y-.78+.49*age;
            float d = max(x-.054,abs(y-.76*x)-.009);
            d = min(d,max(x-.043,abs(y-.065-.76*x)-.006));
            float arrow = (1.-smoothstep(-.002,.005,d))*sin(age*3.14159);
            float glow = (1.-smoothstep(.0,.035,d))*sin(age*3.14159);
            c = mix(c,vec3(.91,.035,.09),glow);
            a = mix(a,1.,glow);
            c = mix(c,vec3(1.,.68,.45),arrow);
        }
        // Mana sparks, healing crosses and arcane diamonds use separate lanes.
        if (u_magic.x+u_magic.y+u_magic.z > 0.) {
            for (int i=0; i<3; i++) {
                float activeFx = i==0 ? u_magic.x : (i==1 ? u_magic.y : u_magic.z);
                if (activeFx < .5) continue;
                float lane = floor(uv.x*8.);
                float seed = ud_hash(vec2(lane,float(i)+3.));
                float age = fract(buffCycle*2.+seed);
                vec2 q = vec2(fract(uv.x*8.)-.5,0.)/8.;
                q.x += .018*sin(age*6.28318+seed*13.);
                q.y = uv.y-.89+.64*age;
                q = abs(q);
                float d = max(max(q.x,q.y)-.026,min(q.x,q.y)-.007);
                vec3 color = vec3(.10,1.,.41);
                if (i==1) {
                    d = sqrt(q.x)+sqrt(q.y);
                    d = d*d-.036;
                    color = vec3(.12,.58,1.);
                } else if (i==2) {
                    d = abs(q.x+q.y*.64-.016)-.003;
                    color = vec3(.98,.32,1.);
                }
                float life = sin(age*3.14159)*(1.-.33*a);
                float glow = (1.-smoothstep(.0,.019,d))*life;
                float core = (1.-smoothstep(-.004,.003,d))*life;
                c = mix(c,color,glow);
                a = mix(a,1.,glow);
                c = mix(c,vec3(1.),core*.78);
            }
        }
        if (u_magic.w > 0.) {
            vec2 orbit = vec2(bp.x,(bp.y-.07+u_head_shift)*2.7);
            float angle = atan(orbit.y,orbit.x+.00001)-beat;
            float r = length(orbit);
            float arc = ud_line(r-.39,.003);
            float sector = mod(angle+.392699,.785398)-.392699;
            vec2 q = vec2(sector*.33,r-.33);
            float rune = max(ud_line(abs(q.x)+abs(q.y)*.68-.027,.004),
                             ud_line(q.x,.003)*step(abs(q.y),.052));
            float alphaRune = max(.52*arc,rune)*(1.-a*step(orbit.y,0.));
            c = mix(c,vec3(.77,.61,1.),alphaRune);
            a = mix(a,1.,alphaRune);
        }
        if (u_ward.x+u_ward.y+u_ward.z > 0.) {
            vec2 q = bp*vec2(1.09,1.);
            float r = length(q);
            // Nearest centre of two staggered grids gives a hexagonal cell.
            vec2 pitch = vec2(1.,1.73205);
            vec2 h = q*(8.+6.*r*r);
            vec2 h1 = mod(h,pitch)-.5*pitch;
            vec2 h2 = mod(h+.5*pitch,pitch)-.5*pitch;
            vec2 cell = dot(h1,h1)<dot(h2,h2) ? h1 : h2;
            vec2 v = abs(cell);
            float hex = smoothstep(.456,.50,max(v.x,dot(v,vec2(.5,.866025))));
            float pulse = .5+.5*sin(beat*2.+uv.y*11.);
            if (u_ward.x > 0.) {
                float band = 1.-smoothstep(.045,.136,abs(r-.337));
                float gold = band*(.14+.84*hex)*(.55+.45*sin(beat*2.+h.x+h.y));
                c = mix(c,vec3(1.,.69,.17),gold);
                a = mix(a,1.,gold);
            }
            float hit = u_ward.z*u_ward_flash;
            if (u_ward.y+hit > 0.) {
                float edge = smoothstep(.24,.49,r);
                float shell = 1.-smoothstep(.398,.49,r);
                // Project a truncated icosahedron onto the dome. Fold signs
                // to compare the 12 pentagon and 20 hexagon planes cheaply.
                vec3 n = vec3(q,sqrt(max(0.,.49*.49-r*r)))/.49;
                float tilt = .28+.055*sin(beat);
                n.xz = mat2(cos(tilt),sin(tilt),-sin(tilt),cos(tilt))*n.xz;
                n = abs(n);
                const float phi = 1.618034;
                vec3 pent = (n+phi*n.yzx)/(phi+2.-2./3.);
                float five = max(pent.x,max(pent.y,pent.z));
                vec3 face = (phi*n+(phi-1.)*n.yzx)/(phi+1.);
                float diagonal = (n.x+n.y+n.z)/(phi+1.);
                float best = max(diagonal,max(face.x,max(face.y,face.z)));
                float runner = max(min(diagonal,face.x),min(face.y,face.z));
                runner = max(runner,min(max(diagonal,face.x),max(face.y,face.z)));
                // A seam lies where the two closest planes tie.
                float gap = min(abs(best-five),max(best,five)-runner);
                float seam = 1.-smoothstep(.001,.009,gap);
                float halo = 1.-smoothstep(.0,.028,gap);
                float glass = shell*(.042+.17*edge+.26*hit+.04*step(best,five)
                    +seam*(.27+.18*edge+.15*hit)+halo*(.065+.055*pulse));
                float strength = max(u_ward.y,hit);
                float opacity = min(.95,glass)*strength;
                vec3 tint = mix(vec3(.22,.69,1.),vec3(.92,1.,1.),min(1.,hit+.46*seam));
                c = mix(c,tint,opacity);
                a = mix(a,1.,opacity);
                vec2 fracture = q-vec2(.33,.06);
                float angle = atan(fracture.y,fracture.x+.00001);
                float len = length(fracture);
                float crack = abs(sin(3.*angle+.46*sin(len*76.)+.22*sin(len*153.)))*len;
                float damage = max(u_ward.w,hit*.58);
                float split = ud_line(crack,.003)*shell*strength*damage
                    *(1.-smoothstep(.06,.24,len));
                c = mix(c,vec3(1.),split);
                a = mix(a,1.,split);
            }
        }
        if (u_surface.x > 0.) {
            // Three seconds per cycle. Each noise layer travels a whole
            // number of rows, while individual units start out of phase.
            float cycle = fract((mod(u_time,3.)+u_mask_seed)/3.);
            float angleFire = cycle*6.2831853;
            if (u_surface.y < .5) {
                // Follow the convection up the silhouette, sampling down
                // towards the source. Keep the face and costume legible.
                vec2 flow = vec2(uv.x*16.,uv.y*8.+cycle*8.);
                float curl = ud_smoke(flow,8.)-.5;
                flow.x += curl*1.6;
                float heat = .68*ud_smoke(flow+4.,8.) + .32*ud_smoke(flow*2.375,19.);
                float fade = smoothstep(.0,.085,uv.y);
                c = mix(c, vec3(1.,.16,.015)*a, .055+.39*rim);
                c += vec3(.5,.45,.055)*rim*heat;
                if (a < .999) {
                    float reach = .008+.16*heat*heat*heat + .018*heat;
                    vec2 stepUV = vec2(.042*curl,reach);
                    float fuel = 0.;
                    for (int i=1; i<=5; i++) {
                        float depth = float(i)*.2;
                        vec2 sampleUV = uv + stepUV*depth;
                        fuel += texture2D(tex0,clamp(sampleUV,0.,1.)).a*.2;
                    }
                    float glow = texture2D(tex0,clamp(uv+vec2(.024,.023),0.,1.)).a
                               + texture2D(tex0,clamp(uv+vec2(-.024,.023),0.,1.)).a;
                    float smoke = texture2D(tex0,clamp(uv+stepUV*1.8,0.,1.)).a;
                    float mist = smoke * smoothstep(.18,.75,curl+.5) * .24;
                    float fire = smoothstep(.02,.77,fuel)*(.68+.32*heat);
                    float core = fuel*(.53+.65*heat) + .09*curl;
                    vec3 flame = mix(vec3(.96,.018,.004),vec3(1.,.32,.008),smoothstep(.24,.76,core));
                    flame = mix(flame,vec3(1.,.95,.52),smoothstep(.67,1.04,core));
                    float halo = .11*glow;
                    float space = fade*(1.-a);
                    c += space*(flame*fire+(1.-fire)*(vec3(.38,.32,.34)*mist+vec3(1.,.105,.006)*halo));
                    a += space*(fire+(1.-fire)*(mist+halo));
                }
            }
            // Stagger the birth, drift and lifetime of each ember.
            vec2 dust = uv*vec2(13.,7.) + vec2(.27*sin(angleFire+uv.y*9.),cycle*5.);
            vec2 cell = floor(dust);
            cell.y = mod(cell.y,5.);
            float id = ud_hash(cell);
            vec2 center = .16+.68*vec2(ud_hash(cell+3.),ud_hash(cell+9.));
            float d = length((fract(dust)-center)*vec2(1.,.88));
            float spark = (1.-smoothstep(.009,.046,d)) * smoothstep(.55,.82,id)
                        * smoothstep(.0,.22,uv.y) * (.64+.36*sin(angleFire*3.+id*47.));
            c = mix(c,vec3(1.,.34+.59*id,.28),spark);
            a = mix(a,1.,spark);
        }
        if (u_bind.x > 0. && uv.y > .19) {
            vec2 p = uv - vec2(.5,.5);
            float seed = u_mask_seed;
            float sag = .025 * sin(10.*p.x + 5.*p.y + seed);
            float strand = ud_silk(p.y + .33*p.x + sag, p.x, .166, seed);
            float crosswind = ud_silk(p.y - .57*p.x + .053 - .031*sin(11.*p.x-4.*p.y),
                                      p.x+.7*p.y, .207, 2.+seed);
            float tie = abs(fract(4.3*p.x + 1.8*p.y + .12*sin(p.y*19.+seed))-.5)*.20;
            float gap = min(strand,crosswind);
            float weft = abs(fract((p.y - .23*p.x + .018*sin(13.*p.x+seed))*5.4+.22)-.5)*.185;
            gap = min(gap,weft-.0012);
            float join = max(.0, .028-abs(strand-crosswind));
            gap -= join*join*3.0;
            float lace = tie-.0007 + .005*smoothstep(.026,.081,gap);
            float dist = min(gap,lace);
            float joint = max(.0,.018-abs(gap-lace));
            dist -= joint*joint*5.;
            if (dist < .012) {
                float grip = ud_span(uv,gl_FragColor.a);
                float cover = grip * smoothstep(.19,.365,uv.y);
                cover *= 1. - smoothstep(.925,.99,uv.y)*(1.-gl_FragColor.a);
                float thread = 1.-smoothstep(-.001,.0035,dist);
                float haze = 1.-smoothstep(.0,.012,dist);
                float opacity = u_bind.x*cover*(.67*thread+.17*haze);
                vec3 silk = mix(vec3(.61,.66,.78),vec3(1.,.97,.96),thread);
                c = mix(c,silk,opacity);
                a = mix(a,1.,opacity);
            }
        }
        if (u_surface.y > 0.) {
            float winter = fract((mod(u_time,3.)+u_mask_seed)/3.);
            float phaseIce = winter*6.2831853;
            // As for fire, trace back to the silhouette, but upwards:
            // only downward-facing edges can support hanging ice.
            float glint = pow(max(0.,cos(phaseIce+uv.x*11.+uv.y*6.)),8.);
            c = mix(c,vec3(.18,.65,.94)*a,.075+.41*rim);
            c += vec3(.34,.52,.59)*rim*(.48+.48*glint);
            // Frost grows inwards from exposed fabric and up from the feet.
            // Keep the veins fixed to the sprite; only their highlights move.
            if (gl_FragColor.a > .01 && uv.y > .26) {
                vec2 grain = uv*vec2(10.,8.) + u_mask_seed;
                float drift = ud_smoke(grain,32.);
                float detail = ud_smoke(grain*3.7,64.);
                float reach = .022+.052*drift;
                float exposed = 1.-texture2D(tex0,min(uv+vec2(.0,reach),vec2(1.))).a;
                float feet = smoothstep(.69,.99,uv.y);
                float deposit = smoothstep(.26,.44,uv.y)*smoothstep(.32,.94,
                    .42*drift+.24*detail+.28*exposed+.38*feet);
                float spine = abs(drift+.13*detail-.55);
                float twig = abs(detail-.47);
                float veins = max(1.-smoothstep(.003,.035,spine),
                    (1.-smoothstep(.002,.061,twig))*(1.-smoothstep(.0,.21,spine)));
                float coat = deposit*(.32+.24*detail+.1*glint);
                c = mix(c,vec3(.24,.68,.98)*a,coat);
                c += vec3(.46,.83,1.)*gl_FragColor.a*deposit*veins*(.48+.33*glint);
            }
            if (a < .999) {
                float column = uv.x*22.;
                float id = ud_hash(vec2(floor(column),2.));
                float side = fract(column)-.30-.40*ud_hash(vec2(floor(column),8.));
                float taper = max(0.,1.-abs(side)/(.19+.16*id));
                float small = max(0.,1.-abs(fract(column*1.74)-.5)*3.6);
                float extent = .009+max((.043+.079*id)*taper*taper,.032*small*small);
                float support = 0.;
                for (int i=1;i<=5;i++) {
                    vec2 source = uv-vec2(0.,extent*float(i)*.2);
                    support = max(support,texture2D(tex0,max(source,vec2(0.))).a);
                }
                float border = max(texture2D(tex0,uv+vec2(.006,0.)).a,
                                   texture2D(tex0,uv-vec2(.006,0.)).a);
                float iceAlpha = max(.57*border,.91*support)*(1.-a)
                                 *(1.-smoothstep(.945,.999,uv.y));
                float bevel = 1.-smoothstep(.01,.11,abs(side+.045));
                vec3 iceTint = mix(vec3(.14,.57,.93),vec3(.56,.91,1.),.42+.4*taper);
                iceTint = mix(iceTint,vec3(.94,1.,1.),.62*bevel+.35*glint);
                c += iceTint*iceAlpha;
                a += iceAlpha;
            }

            float fog = ud_smoke(vec2(uv.x*5.+.4*sin(phaseIce),uv.y*13.+winter*2.),2.);
            float mist = smoothstep(.32,.91,fog)*smoothstep(.66,.92,uv.y)
                * (1.-smoothstep(.92,1.,uv.y))*smoothstep(.0,.18,min(uv.x,1.-uv.x))*.28;
            c = mix(c,vec3(.59,.82,.95),mist);
            a = mix(a,1.,mist);

            vec2 snow = uv*vec2(9.,7.)+vec2(.34*sin(phaseIce+uv.y*6.),-winter*3.);
            vec2 cell = floor(snow);
            cell.y = mod(cell.y,3.);
            float seed = ud_hash(cell);
            vec2 q = fract(snow)-.2-.6*vec2(ud_hash(cell+2.),ud_hash(cell+7.));
            float ray = abs(sin(3.*atan(q.y,q.x+.0001)+phaseIce))*length(q);
            float flake = (1.-smoothstep(.009,.033,ray))*(1.-smoothstep(.035,.06+.09*seed,length(q)))
                * smoothstep(.45,.84,seed)*(.63+.32*sin(phaseIce*2.+seed*44.))
                * smoothstep(.0,.12,min(uv.y,1.-uv.y))*(1.-.72*a);
            c = mix(c,vec3(.91,.99,1.),flake);
            a = mix(a,1.,flake);
        }
        if (u_surface.z > 0.) {
            float cycle = fract((mod(u_time,3.)+u_mask_seed)/3.);
            float phase = cycle*6.2831853;
            vec2 flow = uv*vec2(6.,5.)+vec2(.28*sin(uv.y*9.+phase),cycle*3.);
            float swirl = ud_smoke(flow,3.);
            float fine = ud_smoke(flow*2.+vec2(1.4*swirl,0.),6.);
            float vapor = ud_smoke(flow*4.+vec2(fine,swirl),12.);
            float density = .49*swirl+.34*fine+.17*vapor;
            float edge = smoothstep(.01,.2,min(uv.x,1.-uv.x))
                * smoothstep(.0,.13,1.-uv.y)*smoothstep(.12,.66,uv.y);
            float fog = edge*smoothstep(.22,.84,density)*(.72-.48*a);
            vec3 gas = mix(vec3(.03,.25,.18),vec3(.66,1.,.12),smoothstep(.33,.87,density));
            c = mix(c,gas*a,.11*swirl);
            c = mix(c,gas,fog);
            a = mix(a,1.,fog);

            // Alternate sides, dissolving each face before the next rise.
            float side = step(.5,uv.x);
            float age = fract(cycle+.5*side);
            float fade = smoothstep(.07,.2,age)*(1.-smoothstep(.24,.42,age));
            vec2 center = vec2(mix(.17,.83,side)+.03*sin(phase+3.*side),
                               mix(.52,.8,side)-age*.63);
            vec2 q = (uv-center)/(.047+.047*age);
            q += (vec2(fine,vapor)-.5)*(.28+age*.7);
            q.x = abs(q.x);
            float dome = length((q+vec2(0.,.19))*vec2(1.,1.08))-.94;
            float jaw = max(q.x-.49,abs(q.y-.62)-.39);
            float eye = length((q-vec2(.39,.04))*vec2(1.,.85))-.235;
            float nose = length(vec2(q.x,(q.y-.39)*.73))-.105;
            float teeth = max(abs(q.x-.17)-.053,.71-q.y);
            float shape = max(min(dome,jaw),-min(eye,min(nose,teeth)));
            float skull = fade*(1.-smoothstep(-.09,.19,shape))*(.36+.52*fine);
            float glow = fade*(1.-smoothstep(-.3,.74,min(dome,jaw)))*.46;
            c = mix(c,vec3(.06,.52,.16),glow);
            a = mix(a,1.,glow);
            c = mix(c,vec3(.73,1.,.32),skull);
            a = mix(a,1.,skull);
        }
        if (u_surface.w > 0.) {
            float cycle = fract((mod(u_time,3.)+u_mask_seed)/3.);
            float pulse = .5+.5*sin(6.2831853*(uv.y*2.-cycle*4.));
            c += rim*vec3(.19,.41,.92)*(.25+.66*pulse);
            float light = 0.;
            float core = 0.;
            float glow = 0.;
            // Stagger short discharges. Each path changes only while dark.
            for (int i=0; i<3; i++) {
                float lane = float(i);
                float clockArc = cycle*7.+lane*.3333;
                float age = fract(clockArc);
                vec2 id = vec2(mod(floor(clockArc),7.),lane+u_mask_seed);
                float seed = ud_hash(id);
                float life = smoothstep(.0,.16,age)*(1.-smoothstep(.48,1.,age));
                vec2 origin = vec2(.285+.215*lane+.12*(seed-.5),.24+.51*ud_hash(id+5.));
                vec2 q = uv-origin;
                float slope = .95*(ud_hash(id+7.)-.5);
                q.x -= q.y*slope;
                float y = q.y*26.;
                float shift = seed*12.+age*.38;
                // Two angular waves meet at the spark emitter.
                float bend = .061*(abs(fract(y*.47+shift)-.5)-abs(fract(shift)-.5))
                           + .096*(abs(fract(y*.27-shift)-.5)-abs(fract(-shift)-.5));
                float x = q.x-bend;
                float branch = abs(x+q.y*sign(seed-.5)*1.04);
                float d = min(abs(x),branch+.027*abs(q.y)+max(0.,-q.y));
                float fade = life*(1.-smoothstep(.08,.225,abs(q.y+.065-.13*age)));
                glow = max(glow,fade*(1.-smoothstep(.0,.043,d)));
                light = max(light,fade*(1.-smoothstep(.001,.012,d)));
                core = max(core,fade*(1.-smoothstep(.0007,.0049,d)));
                // Short, tapered sparks fly out from the junction.
                vec2 v = uv-origin;
                float r = length(v);
                float angle = atan(v.y,v.x+.00001)+seed*6.28;
                float ray = abs(sin(angle*3.))*r;
                float spark = (1.-smoothstep(.001,.009,ray))
                    * (1.-smoothstep(.0,.023,abs(r-age*(.074+.028*cos(angle*5.)))));
                float flare = life*(1.-smoothstep(.0,.038,r));
                light = max(light,max(flare,life*spark));
                core = max(core,max(flare,life*spark));
            }
            float border = smoothstep(.0,.07,min(uv.y,1.-uv.y));
            glow *= border*(.52+.48*a);
            light *= border;
            core *= border;
            c = mix(c,vec3(.36,.12,1.),glow*.82);
            a = mix(a,1.,glow*.82);
            c = mix(c,vec3(.15,.72,1.),light);
            a = mix(a,1.,light);
            c = mix(c,vec3(.92,1.,1.),core);
            a = mix(a,1.,core);
        }
        if (u_bind.y > 0.) {
            float ground = .944-u_head_shift/.66;
            float height = .435-.72*u_head_shift;
            float rise = ground-uv.y;
            float x = abs(uv.x-.5);
            if (rise>-.055 && rise<height+.11 && x<.48) {
                float side = step(.5,uv.x);
                float phase = 6.2831853*fract((mod(u_time,3.)+u_mask_seed)/3.)+side*2.4;
                float lift = height*(.96+.055*sin(phase));
                // Project a tapered helix on each side. Back turns disappear
                // behind the original silhouette, even with other masks active.
                vec2 p = vec2(x,rise);
                vec2 prev = vec2(.38,0.);
                float best = 8.;
                float along = 0.;
                float across = 0.;
                float front = 0.;
                for (int i=1; i<=28; i++) {
                    float h = float(i)/28.;
                    float turn = h*8.75+.43*h*sin(phase-h*5.);
                    float reach = .118+.04*h*h*sin(phase+h*6.);
                    vec2 point = vec2(.262-.113*h+reach*cos(turn)+.146*smoothstep(.81,1.,h),
                                      lift*h-.034*sin(turn));
                    vec2 dir = point-prev;
                    float u = clamp(dot(p-prev,dir)/dot(dir,dir),0.,1.);
                    float s = h-(1.-u)/28.;
                    float depth = sin(s*(8.75+.43*sin(phase-s*5.)));
                    vec2 delta = p-prev-u*dir;
                    float width = .041-.018*s-.021*smoothstep(.7,1.,s);
                    float dist = length(delta)/width;
                    if (dist<best && (depth>0. || gl_FragColor.a<.5)) {
                        best = dist;
                        along = s;
                        across = dist*sign(dot(delta,vec2(-dir.y,dir.x)));
                        front = depth;
                    }
                    prev = point;
                }
                float body = 1.-smoothstep(.91,1.04,best);
                float roundness = sqrt(max(0.,1.-best*best));
                vec3 tint = mix(vec3(.075,.02,.14),vec3(.53,.15,.61),roundness);
                tint += vec3(.35,.24,.39)*(1.-smoothstep(.0,.24,abs(across-.48)));
                float cup = length(vec2((fract(along*19.)-.5)*.96,(across+.38)*.75));
                float row = (1.-smoothstep(.7,.89,along))*smoothstep(.18,.54,abs(front));
                tint = mix(tint,vec3(.95,.53,.81),row*(1.-smoothstep(.2,.29,cup)));
                tint = mix(tint,vec3(.31,.045,.33),row*(1.-smoothstep(.08,.15,cup)));
                tint *= .68+.32*smoothstep(-.6,.55,front);
                c *= 1.-.38*(1.-smoothstep(.92,1.43,best));
                c = mix(c,tint,body);
                a = mix(a,1.,body);
            }
        }
        if (u_bind.z > 0.) {
            vec2 p = (uv-u_halo.xy)/u_halo.z-u_eye_offset;
            if (abs(p.x)<.34 && abs(p.y)<.15) {
                float cycle = fract((mod(u_time,3.)+u_mask_seed)/3.);
                float phase = cycle*6.2831853;
                float gust = .5+.5*sin(phase*3.-p.x*9.);
                float y = p.y+.013*sin(p.x*18.-phase*2.)+.007*sin(p.x*32.-phase*4.);
                float edge = 1.-smoothstep(.12,.33,abs(p.x));
                edge *= smoothstep(.0,.06,min(uv.x,1.-uv.x));
                // Horizontal flow uses the wrapping axis of the smoke noise.
                vec2 flow = vec2(y*38.+3.,p.x*8.-cycle*9.);
                float dust = ud_smoke(flow,9.);
                float fine = ud_smoke(flow*vec2(2.6,2.)+dust,18.);
                float thick = .54*dust+.46*fine;
                float cloud = edge*(1.-smoothstep(.005,.046+.058*thick,abs(y)))
                    * (.3+.56*thick+.14*gust);
                vec3 sand = mix(vec3(.32,.14,.048),vec3(1.,.79,.43),thick);
                c = mix(c,sand,cloud);
                a = mix(a,1.,cloud);
                // Faster grains and wispy streaks at the edges of the gust.
                vec2 grid = vec2(p.x*19.-cycle*27.,y*78.);
                vec2 cell = floor(grid);
                cell.x = mod(cell.x,27.);
                float seed = ud_hash(cell);
                vec2 q = fract(grid)-.2-.6*vec2(seed,ud_hash(cell+5.));
                float grain = 1.-smoothstep(.045,.19,length(q*vec2(1.7,1.)));
                float streak = smoothstep(.61,.89,fine)*(1.-smoothstep(.01,.065,abs(y)));
                float grit = edge*(1.-smoothstep(.028,.117,abs(y)))
                    * max(grain*step(.56,seed),.78*streak);
                c = mix(c,vec3(1.,.88,.57),grit);
                a = mix(a,1.,grit);
            }
        }
        if (u_bind.w > 0.) {
            float cycle = fract((mod(u_time,3.)+u_mask_seed)/3.);
            vec2 p = (uv-vec2(.727,.51+.009*sin(cycle*6.2831853)))/.081;
            if (abs(p.x)<3. && p.y> -1.6 && p.y<4.6) {
                float age = fract(cycle*2.);
                float impact = smoothstep(.0,.09,age)*(1.-smoothstep(.11,.48,age));
                // Both pieces separate along the same jagged seam.
                float seam = .18-.42*p.y+.97*clamp(p.y+.32,0.,.42)-.38;
                float split = p.x-seam;
                float gap = .055+.107*impact;
                vec2 q = vec2(p.x-sign(split)*gap,p.y);
                float x = abs(q.x);
                float edge = max(x-.87,max(-q.y-1.05+.31*x,q.y+.52*x+.48*x*x-1.16));
                float cut = abs(split)-gap;
                float d = max(edge,-cut);
                float glow = (1.-smoothstep(.0,.32,d))*(.25+.48*impact);
                c = mix(c,vec3(1.,.24,.025),glow);
                a = mix(a,1.,glow);
                float plate = 1.-smoothstep(-.02,.028,d);
                float shine = 1.-smoothstep(.0,.35,abs(q.y+.51*q.x+.35));
                vec3 steel = mix(vec3(.13,.15,.23),vec3(.57,.64,.74),
                    .28+.23*sign(-q.x)+.44*shine);
                vec3 brass = mix(vec3(.77,.29,.045),vec3(1.,.86,.47),
                    clamp(.48-.31*q.y+.19*shine,0.,1.));
                vec3 metal = mix(steel,brass,smoothstep(-.16,-.12,edge));
                metal = mix(metal,vec3(1.,.43+.39*impact,.11),
                    1.-smoothstep(.025,.10+.13*impact,cut));
                c = mix(c,metal,plate);
                a = mix(a,1.,plate);
                // Shards spin outward and accelerate down under gravity.
                for (int i=0; i<7; i++) {
                    float k = float(i);
                    float seed = ud_hash(vec2(k,3.));
                    float h = clamp((age-.045*k)*1.44,0.,1.);
                    float side = mod(k,2.)*2.-1.;
                    vec2 v = p-vec2(side*(.18+h*(.6+seed*1.9)),
                        .18+.68*seed+4.5*h*h-(1.+seed*2.)*h);
                    float spin = 7.*seed+side*h*8.;
                    v = mat2(cos(spin),sin(spin),-sin(spin),cos(spin))*v;
                    float chip = max(abs(v.x)+.43*v.y,-v.y*.57);
                    float size = .045+.08*seed;
                    float opacity = (1.-smoothstep(size,size+.04,chip))
                        *smoothstep(.0,.06,h)*(1.-smoothstep(.63,.96,h));
                    c = mix(c,mix(brass,vec3(1.,.93,.69),step(0.,v.x)),opacity);
                    a = mix(a,1.,opacity);
                }
            }
        }
        // Stun and daze share the head anchor and orbit. Stun takes priority.
        if (u_marks.x + u_marks.y > 0. && abs(uv.y-u_halo.y) < .14) {
            float phase = 6.2831853*fract((mod(u_time,3.)+u_mask_seed)/3.);
            vec2 p = (uv-u_halo.xy)/u_halo.z;
            p.y -= .009*sin(phase*2.);
            p.y -= .105*p.x*sin(phase);
            vec2 ring = p*vec2(1.,3.8);
            float angle = atan(ring.y,ring.x+.00001);
            float turn = angle-2.*phase;
            float d = abs(length(ring)-.215-.014*sin(3.*turn));
            float trail = pow(.5+.5*cos(3.*turn),2.);
            float width = .006+.009*trail;
            float glow = (1.-smoothstep(.0,.052,d))*(.26+.46*trail);
            float line = (1.-smoothstep(width,width+.007,d))*(.24+.76*trail);
            c = mix(c,vec3(1.,.43,.025),glow);
            a = mix(a,1.,glow);
            c = mix(c,vec3(1.,.89,.36),line);
            a = mix(a,1.,line);
            for (int i=0; i<3; i++) {
                float theta = phase*2.+float(i)*2.0943951;
                vec2 delta = p-vec2(.215*cos(theta),.05658*sin(theta));
                if (u_marks.x > 0.) {
                    // Fold each star into ten sectors, then shade one straight edge.
                    float radius = .046+.007*sin(theta);
                    float r = length(delta);
                    float angleStar = atan(delta.x, -delta.y+.00001)+.32*sin(theta+phase);
                    float wedge = abs(mod(angleStar+.62831853,1.25663706)-.62831853);
                    float edgeStar = r*(cos(wedge)+2.3*sin(wedge))-radius;
                    float halo = .76*(1.-smoothstep(.012,.073,r));
                    float outline = 1.-smoothstep(.003,.014,edgeStar);
                    float fill = 1.-smoothstep(-.006,.002,edgeStar);
                    vec3 gold = mix(vec3(1.,.62,.035),vec3(1.,1.,.73),
                                    1.-smoothstep(-.025,.017,delta.y));
                    c = mix(c,vec3(1.,.43,.02),halo);
                    a = mix(a,1.,halo);
                    c = mix(c,mix(vec3(.81,.31,.01),gold,fill),outline);
                    a = mix(a,1.,outline);
                    continue;
                }
                vec2 q = abs(delta);
                float size = .023+.006*sin(theta);
                float ray = sqrt(q.x)+sqrt(q.y);
                float spark = 1.-smoothstep(size,size+.016,ray*ray);
                float halo = 1.-smoothstep(.0,.047,length(q));
                c = mix(c,vec3(1.,.68,.06),halo);
                a = mix(a,1.,halo);
                c = mix(c,vec3(1.,1.,.85),spark);
                a = mix(a,1.,spark);
            }
        }
        if (u_marks.z > 0.) {
            vec2 p = (uv-u_halo.xy)/u_halo.z;
            float cycle = fract((mod(u_time,3.)+u_mask_seed)/3.);
            float phase = cycle*6.2831853;
            float shiver = .006*sin(phase*13.)+.004*sin(phase*17.);
            float chill = 1.-smoothstep(.1,.41,length(p-vec2(0.,.13)));
            c = mix(c,vec3(.092,.044,.22)*a,chill*(.38+.12*sin(phase*3.)));
            // Two apparitions rise beside the head and unravel into smoke.
            float side = step(0.,p.x);
            float age = fract(cycle*2.+.5*side);
            float fade = smoothstep(.0,.24,age)*(1.-smoothstep(.65,1.,age));
            vec2 q = vec2(abs(p.x)-.264+.026*sin(age*6.2831853)+shiver,
                          p.y-.245+.244*age);
            if (abs(q.x)<.19 && abs(q.y)<.36) {
                float mist = ud_smoke(vec2(q.x*25.,q.y*11.+cycle*6.),6.);
                float tail = smoothstep(.0,.28,q.y);
                q.x += tail*(.052*sin(q.y*34.+phase*4.)+.058*(mist-.5));
                float d = length(vec2(q.x*(1.+tail*3.),min(q.y,0.)+max(q.y,0.)*.31));
                float smoke = d+.055*(mist-.5)+tail*.027;
                float edge = fade*smoothstep(.0,.05,min(uv.x,1.-uv.x))
                    * (1.-smoothstep(.23,.355,q.y))
                    * smoothstep(.0,.05,min(uv.y,1.-uv.y));
                float glow = (1.-smoothstep(.04,.15,smoke))*edge;
                float shade = (1.-smoothstep(.053,.088,smoke))*edge;
                c = mix(c,vec3(.53,.21,.95),glow);
                a = mix(a,1.,glow);
                c = mix(c,vec3(.044,.014,.11),shade);
                a = mix(a,1.,shade);
                float eyeX = abs(q.x)-.029;
                float eye = length(vec2(eyeX,(q.y+.29*eyeX)*1.94));
                float blink = smoothstep(.0,.12,abs(age-.47));
                float gaze = edge*(.34*(1.-smoothstep(.0,.043,eye))
                    +.66*(1.-smoothstep(.012,.022,eye)))*(.24+.76*blink);
                c = mix(c,vec3(.98,.68,1.),gaze);
                a = mix(a,1.,gaze);
            }
        }
        if (u_marks.w > 0.) {
            float cycle = fract((mod(u_time,3.)+u_mask_seed)/3.);
            float ground = .925-u_head_shift/.66;
            vec2 p = uv-vec2(.5,ground);
            // Clock dial on the floor. Hide the far arc behind the feet.
            vec2 dial = p*vec2(1.,5.8);
            float radius = length(dial);
            float angle = atan(dial.y,dial.x+.00001);
            float sweep = .5+.5*cos(angle-6.2831853*cycle);
            float tick = (1.-smoothstep(.06,.16,abs(sin(12.*angle))))
                * smoothstep(.234,.25,radius)*(1.-smoothstep(.282,.288,radius));
            float ring = abs(radius-.306);
            float arc = max(tick,1.-smoothstep(.005,.016,ring));
            float shine = (1.-smoothstep(.0,.052,ring))*.34;
            float opacity = (arc*.72+shine)*(.38+.62*sweep)
                * (1.-a*(1.-smoothstep(-.01,.01,p.y)));
            c = mix(c,vec3(.21,.95,.91),opacity);
            a = mix(a,1.,opacity);

            // Cascading chevrons slow down as they approach the dial.
            float x = abs(abs(p.x)-.30);
            if (x < .1 && p.y < .04) {
                float glow = 0.;
                float line = 0.;
                for (int i=0; i<3; i++) {
                    float age = fract(cycle*2.+float(i)/3.);
                    float fade = smoothstep(.0,.28,age)*(1.-smoothstep(.64,1.,age));
                    float y = p.y+.39-.37*age*(1.48-.48*age);
                    float d = max(abs(y+x*.65)-.009,.0)+max(x-.051,.0);
                    glow = max(glow,fade*(1.-smoothstep(.0,.035,d)));
                    line = max(line,fade*(1.-smoothstep(.0,.005,d)));
                }
                c = mix(c,vec3(.025,.41,.62),glow*.86);
                a = mix(a,1.,glow*.86);
                c = mix(c,mix(vec3(.24,.92,.89),vec3(.89,1.,.98),
                    1.-smoothstep(.0,.05,x)),line);
                a = mix(a,1.,line);
            }
        }
        if (u_drops.x + u_drops.y > 0.) {
            // A lane owns one rivulet, falling bead and impact. Alternating
            // lanes keep both liquids visible when the two statuses coexist.
            float lane = floor(uv.x*16.);
            float blood = u_drops.x*(1.-u_drops.y*mod(lane,2.));
            float seed = ud_hash(vec2(lane,3.));
            float x = (lane+.4+.2*seed)/16.;
            float dx = uv.x-x;
            float ground = .974-u_head_shift/.66;
            float cycle = fract((mod(u_time,3.)+u_mask_seed)/3.);
            float age = fract(cycle*(3.-blood)+lane*.381966+.23*seed);
            float start = .26+.33*seed;
            // Only emit from opaque parts of the original sprite.
            float mask = texture2D(tex0,vec2(x,start)).a;
            if (mask < .5) {
                start = .63-.25*seed;
                mask = texture2D(tex0,vec2(x,start)).a;
            }
            float radius = (.0075+.003*blood)*(.83+.32*seed);
            float run = min(.105+.1*seed,(ground-start)*.65);
            float fall = clamp((age-.45)/.33,0.,1.);
            float y = start+run*smoothstep(.0,.45,age)+(ground-start-run)*fall*fall;
            float depth = clamp((uv.y-start)/run,0.,1.);
            float bend = .005*sin(depth*6.2831853)*sin(seed*17.);
            float trail = (1.-smoothstep(.16,.56,abs(dx-bend)/radius))
                * smoothstep(start-.012,start+.01,uv.y)
                * (1.-smoothstep(min(y,start+run),min(y,start+run)+.01,uv.y))
                * (1.-smoothstep(.45,.99,age))*gl_FragColor.a;
            vec2 q = vec2(dx-.005*sin(6.2831853*smoothstep(.0,.45,age))*sin(seed*17.),uv.y-y)/radius;
            q.y /= 1.28+.72*fall;
            float d = length(vec2(q.x*(1.+max(-q.y,0.)*.7),q.y));
            float bead = (1.-smoothstep(.77,1.16,d))*(1.-smoothstep(.76,.8,age));
            float shine = (1.-smoothstep(.12,.46,length(q+vec2(.29,.32))))*bead;
            float hit = clamp((age-.78)/.22,0.,1.);
            vec2 impact = vec2(abs(dx),uv.y-ground);
            float h = dx<0. ? .023 : .036;
            float spray = length(impact-vec2(.021*hit,-4.*h*hit*(1.-hit)));
            float splash = max(1.-smoothstep(.002,.006,spray),
                1.-smoothstep(.003,.009,length(impact*vec2(.44,1.))))
                * smoothstep(.0,.08,hit)*(1.-smoothstep(.35,1.,hit));
            vec3 dark = mix(vec3(.08,.48,.8),vec3(.54,.012,.048),blood);
            vec3 bright = mix(vec3(.55,.93,1.),vec3(1.,.085,.095),blood);
            vec3 liquid = mix(dark,bright,max(bead*(1.-.62*d),splash));
            liquid = mix(liquid,vec3(1.,.99-.48*blood,.97-.54*blood),shine);
            float opacity = max(max(trail*(.58+.33*blood),bead),splash)
                * mask*smoothstep(.0,.09,age)*(.83+.17*blood);
            if (opacity > .001) {
                c = mix(c,liquid,opacity);
                a = mix(a,1.,opacity);
            }
        }
        if (u_sleep_silence.x + u_sleep_silence.y > 0.) {
            vec2 p = (uv-u_halo.xy)/u_halo.z;
            float cycle = fract((mod(u_time,3.)+u_mask_seed)/3.);
            if (u_sleep_silence.x > 0.) {
                float side = u_halo.x > .5 ? -1. : 1.;
                for (int i=0; i<2; i++) {
                    float age = fract(cycle*2.+float(i)*.5);
                    vec2 q = p-vec2(side*(.16+.14*age),.14-.20*age);
                    q /= .028+.025*age;
                    float z = min(abs(abs(q.y)-1.),abs(q.x+.85*q.y));
                    float mark = (1.-smoothstep(.13,.26,z))*step(abs(q.x),1.)
                        *step(abs(q.y),1.18)*sin(age*3.14159265);
                    c = mix(c,vec3(.72,.89,1.),mark);
                    a = mix(a,1.,mark);
                }
            }
            if (u_sleep_silence.y > 0.) {
                vec2 q = p-u_eye_offset-vec2(0.,.067);
                float d = min(abs(length(q)-.058),max(abs(q.x+q.y),length(q)-.058));
                float mark = (1.-smoothstep(.006,.013,d))*(.85+.15*sin(cycle*12.56637));
                c = mix(c,vec3(1.,.36,.39),mark);
                a = mix(a,1.,mark);
            }
        }
        gl_FragColor = vec4(min(c,vec3(a)),a);
    """)

transform squad_mask_pass(surface, bindings, marks, drops, sleep_silence, boon, magic, ward, seed, head_shift=0., halo=(.5,.112,1.), eye_offset=(0.,.18)):
    mesh True
    shader "udaa.status_mask"
    u_boon boon
    u_magic magic
    u_ward ward
    u_surface surface
    u_bind bindings
    u_marks marks
    u_drops drops
    u_sleep_silence sleep_silence
    u_mask_seed seed
    u_head_shift head_shift
    u_halo halo
    u_eye_offset eye_offset
    parallel:
        u_ward_flash (ward[2])
        easeout .24 u_ward_flash 0.0
    parallel:
        pause .033
        repeat

# Halo centre and scale in displayed UV space, after enemy facing.
# Defaults follow combat_debuff. Override per pose when the head moves.
define squad_halos = {
    # Enemies without combat_debuff use the mirrored idle sprite.
    "blacktail_assassin": (.285,.10,.68), "blacktail_heavy": (.59,.10,.69),
    "blacktail_scout": (.49,.10,.63), "cult_leader": (.49,.11,.69),
    "cultist_archer": (.46,.10,.63), "cultist_mage": (.48,.10,.67),
    "cultist_swordsman": (.44,.10,.68), "cursed_miner": (.46,.10,.77),
    "ghost_conductor": (.51,.10,.59), "ghost_passenger": (.41,.10,.64),
    "glass_ray": (.36,.55,.67), "ore_elemental": (.53,.13,.73),
    "possessed_guard": (.48,.10,.59), "predatory_plant": (.27,.16,.92),
    "shade_hound_alpha": (.21,.16,.67),
    "nyra": (.67,.097,.79), "aurelia": (.69,.105,.72),
    "embertail": (.63,.133,.78), "ironclad": (.69,.18,.65),
    "lirissa": (.61,.105,.76), "momo": (.65,.133,.78), "riot": (.55,.11,.76),
    "acid_centipede": (.20,.49,.62), "ash_salamander": (.22,.42,.72),
    "basalt_construct": (.32,.12,.77), "blade_stalker": (.28,.37,.81),
    "cave_bat": (.40,.29,.77), "beetle": (.25,.52,.67),
    "cave_mimic": (.50,.20,1.), "cave_moth": (.39,.40,.69),
    "cave_rat": (.24,.44,.68), "crystal_crab": (.33,.32,.82),
    "ember_lizard": (.20,.49,.65), "forest_queen": (.40,.52,.75),
    "frost_crawler": (.21,.51,.62), "mana_wisp": (.5,.28,.82),
    "moss_slug": (.23,.39,.7), "rootling": (.36,.21,.86),
    "sewer_weaver": (.32,.29,.64), "shade_hound": (.23,.44,.67),
    "silk_spider": (.41,.61,.62), "slime": (.48,.26,.91),
    "sporecap": (.50,.20,.88), "stone_guardian": (.45,.21,.8),
    "venom_spider": (.36,.49,.72), "vishap": (.22,.46,.67),
}

# From halo centre to eyes, in units of halo scale after facing.
define squad_eye_offsets = {
    "nyra": (.048,.212), "beetle": (-.02,.26),
    "embertail": (.04,.157), "ironclad": (.025,.135),
    "lirissa": (.036,.163), "riot": (.036,.17), "momo": (.045,.20),
    "aurelia": (.02,.14),
}

define squad_pose_halos = {
    "nyra": {
        "combat": (.59,.095,.77), "combat_attack": (.55,.10,.78),
        "combat_buff": (.55,.10,.78), "combat_cast_magic": (.60,.10,.78),
        "combat_critical": (.58,.10,.78), "combat_defend": (.58,.10,.78),
        "combat_dodge": (.76,.28,.75), "combat_fast_attack": (.68,.21,.76),
        "combat_heavy_attack": (.67,.24,.76),
        "combat_hurt": (.61,.11,.77), "combat_skill": (.50,.10,.77),
    },
}

init python:
    def squad_mask_flags(effects):
        flags = tuple(tuple(float(effects.get(k,0) > 0) for k in group)
                     for group in (("burn","freeze","poison","shock"),
                                   ("web","tentacles","blind","armor_break"),
                                   ("stun","daze","fear","slow"),("bleed","wet"),
                                   ("sleep","silence")))
        # Reuse the web channel for intensity. Count only other visible debuffs.
        bindings = flags[1]
        if bindings[0]:
            others = int(sum(map(sum, flags))) - 1
            intensity = (1., .90, .80, .70, .60)[min(others, 4)]
            return (flags[0], (intensity,) + bindings[1:]) + flags[2:]
        return flags

    def squad_boon_flags(unit):
        active = squad_active_buffs(unit)
        rage = unit.get("side") == "enemy" and Enrage.bonus(unit) > 0
        dodge = "eva" in active or unit.get("guard") == "evade"
        boon = (float("atk" in active), float("spd" in active), float(dodge), float(rage))
        magic = tuple(float(k in active) for k in ("hp","mp","matk","mdef"))
        hp = unit.get("barrier",0)
        # Warn when only a few absorption points remain.
        damage = max(0., 1.-hp/8.) if hp > 0 else 0.
        ward = (float("def" in active), float(hp > 0), 0., damage)
        return boon, magic, ward

    def squad_visible_boons(unit, visual, resting=False):
        prior = visual.get("before_pose",{}).get(unit["key"],{}) if visual else {}
        if visual and not visual["impact"] and "boon_flags" in prior:
            return prior["boon_flags"]
        boon, magic, ward = squad_boon_flags(unit)
        if visual and visual["impact"] and not resting:
            absorbed = unit.get("barrier_absorbed",0)
            if absorbed > prior.get("absorbed",absorbed):
                ward = (ward[0],ward[1],1.,ward[3] if ward[1] else 1.)
        return boon, magic, ward

    def squad_mask_art(art, unit, visual, living, resting=False):
        if not squad_masks_enabled or not living:
            return art
        effects = unit["effects"]
        if visual and not visual["impact"]:
            effects = visual.get("before_pose",{}).get(unit["key"],{}).get("effects",effects)
        flags = squad_mask_flags(effects) + squad_visible_boons(unit,visual,resting)
        silk = None
        intensity = flags[1][0]
        if intensity:
            layer = squad_silk_layer(art, squad_battle_sprite_size(unit))
            if layer is not None:
                silk = Transform(layer, alpha=intensity)
                # A faint shader underlay fills gaps between the anchored curves.
                flags = (flags[0], (.18*intensity,) + flags[1][1:]) + flags[2:]
        if not any(map(any,flags)):
            return Fixed(art,silk,fit_first=True) if silk is not None else art
        seed = sum(map(ord,unit["key"])) % 19 * .13
        shift = squad_bottom_padding.get(unit["entity"], 0.) * .66
        entity = unit["entity"]
        halo = squad_halos.get(entity, (.5,.112+shift,1.))
        if entity in squad_pose_halos and (any(flags[2][:3]) or flags[1][2] or any(flags[4])):
            pose = combat_pose(None if resting else visual, dict(unit,effects=effects))
            frame = squad_ally_frame(entity,pose) if unit["side"] == "ally" else pose
            halo = squad_pose_halos[entity].get(frame, halo)
        eye_offset = squad_eye_offsets.get(entity, (0.,.18))
        masked = squad_mask_pass(*flags, seed, shift, halo, eye_offset)(art)
        return Fixed(masked,silk,fit_first=True) if silk is not None else masked
