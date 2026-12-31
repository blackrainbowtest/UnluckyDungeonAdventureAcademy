# Build a reusable vector web from the unmirrored source, never from the framebuffer.
# A moving reflection across the silk only. No changes to attachment points.
init -69 python:
    renpy.register_shader("udaa.silk_glint", variables="""
        uniform float u_time;
        varying vec2 v_tex_coord;
    """, fragment_280="""
        float a = gl_FragColor.a;
        float phase = dot(v_tex_coord, vec2(9., 5.)) + 0.55*sin(18.*v_tex_coord.y)
            - mod(u_time, 6.) * 6.2831853 / 6.;
        float shine = smoothstep(.80,1.,cos(phase));
        gl_FragColor.rgb = mix(gl_FragColor.rgb,vec3(a),.72*shine);
        gl_FragColor *= .94 + .06*shine;
    """)

transform silk_glint:
    mesh True
    shader "udaa.silk_glint"
    pause .05
    repeat

init python:
    import functools as silk_cache
    import math as silk_math
    import pygame_sdl2 as silk_pg

    def silk_geometry(alpha):
        n = len(alpha)
        body = [(x,y) for y,row in enumerate(alpha) for x,v in enumerate(row) if v >= 112]
        if not body:
            return None
        # Summed alpha at three scales favours the broad core over a dense hand.
        sums = [[0]*(n+1)]
        for row in alpha:
            line = [0]
            for x,v in enumerate(row):
                line.append(line[-1]+v+sums[-1][x+1]-sums[-1][x])
            sums.append(line)
        def density(point):
            x,y = point
            total = 0
            for radius, weight in ((5,3),(11,2),(18,1)):
                l,r = max(0,x-radius), min(n,x+radius+1)
                t,b = max(0,y-radius), min(n,y+radius+1)
                total += weight*(sums[b][r]-sums[t][r]-sums[b][l]+sums[t][l])
            return total
        center = max(body,key=density)
        cx,cy = center
        # Peaks in the radial envelope catch hands, feet, ears and curled tails.
        rays = [(0,center)]*48
        for x,y in body:
            dx,dy = x-cx,y-cy
            i = round(silk_math.atan2(dy,dx)*24/silk_math.pi)%48
            rays[i] = max(rays[i], (dx*dx+dy*dy,(x,y)))
        chosen = []
        for i in sorted(range(48),key=lambda j:rays[j][0],reverse=True):
            if rays[i][0] >= 25 and all(min(abs(i-j),48-abs(i-j))>=4 for j in chosen):
                chosen.append(i)
        anchors = [rays[i][1] for i in sorted(chosen)]

        # A persistent gap between two opaque runs is a candidate for a bridge.
        gaps = []
        for vertical in (False,True):
            candidates = []
            for i,row in enumerate(zip(*alpha) if vertical else alpha):
                runs = []
                start = None
                for j,v in enumerate(tuple(row)+(0,)):
                    if v>=112 and start is None:
                        start = j
                    elif v<112 and start is not None:
                        if j-start >= 2:
                            runs.append((start,j-1))
                        start = None
                for left,right in zip(runs,runs[1:]):
                    a,b = left[1],right[0]
                    if 4 <= b-a <= n*.52:
                        candidates.append((i,a,b))
            for i,a,b in reversed(candidates):
                if not any(j==i-2 and abs(l-a)+abs(r-b)<7 for j,l,r in candidates):
                    continue
                # Follow the opposite edge back a few rows. Keep both ends
                # inside the silhouette, including narrow ankles and tail tips.
                span = min(6, 2+(b-a)//5)
                j,l,r = min((row for row in candidates if 0 <= i-row[0] <= span
                             and abs(row[1]-a)+abs(row[2]-b) <= 9),key=lambda row:row[0])
                ends = ((i,a-1),(j,r+1)) if len(gaps)%2 else ((j,l-1),(i,b+1))
                p,q = ends if vertical else tuple((y,x) for x,y in ends)
                if all((p[0]-u[0])**2+(p[1]-u[1])**2 > 80 for u,v in gaps):
                    gaps.append((p,q))
        return center,anchors,gaps

    def silk_vector(center, anchors, gaps, alpha, crown=False):
        # Stable local variation: never advance the game's rollback RNG.
        lines = []
        film = []
        seed = center[0]*73 + center[1]*97 + len(anchors)
        def noise():
            nonlocal seed
            seed = (seed*1664525+1013904223) & 0xffffffff
            return seed / 4294967296.
        def mix(p,q,f):
            return (p[0]+(q[0]-p[0])*f, p[1]+(q[1]-p[1])*f)
        def point(curve,t):
            p,c,q = curve
            return mix(mix(p,c,t),mix(c,q,t),t)
        def strand(p,c,q,width,opacity=.92):
            lines.append('<path d="M%.2f %.2f Q%.2f %.2f %.2f %.2f" stroke-width="%.3f" opacity="%.2f"/>' %
                         (*p,*c,*q,width,opacity))
            return p,c,q
        def membrane(curve, f, end, link, reach):
            # Exact quadratic sub-arcs on both threads, pulled inward on the free edge.
            origin = point(curve,f)
            for scale,opacity in ((1.48,.21), (1.,.38), (.58,.54)):
                u = min(1., max(0., f+(end-f)*scale))
                v = min(1., reach*scale)
                p,q = point(curve,u),point(link,v)
                # Polar form of a quadratic Bezier gives the sub-arc control point.
                ctrl = mix(mix(curve[0],curve[1],f),mix(curve[1],curve[2],f),u)
                lip = mix(origin,mix(p,q,.5),.28)
                film.append('<path d="M%.2f %.2f Q%.2f %.2f %.2f %.2f Q%.2f %.2f %.2f %.2f Q%.2f %.2f %.2f %.2fZ" opacity="%.2f"/>' %
                            (*origin,*ctrl,*p,*lip,*q,*mix(origin,link[1],v),*origin,opacity))
        def drape(p,q,width,slack):
            # Gravity acts vertically regardless of facing. Keep slack off the floor.
            dx,dy = q[0]-p[0],q[1]-p[1]
            x,y = mix(p,q,.37+.26*noise())
            drop = min(63-y,abs(dx)*slack)
            curve = strand(p,(x,min(63,y+drop)),q,width)
            if width > .22:
                for sign in (-1,1):
                    spread = sign*(.045+.092*noise())
                    edge = strand(p,(x-dy*spread,min(63,y+drop+dx*spread)),q,width*(.26+.24*noise()),.82)
                    for f in (.12,.42,.72):
                        a = f+.12*noise()
                        strand(point(curve,a),point(curve,a+.065),point(edge,a+.11),.105,.74)
            return curve
        def join(curve,f,to,weight):
            # Split the strand into a small fan around its attachment.
            origin = point(curve,f)
            x,y = mix(origin,to,.48)
            bend = (x+(noise()-.5)*3., y+abs(origin[0]-to[0])*.2)
            link = strand(origin,bend,to,weight)
            for sign in (-1,1):
                end = max(0.,min(1.,f+sign*(.055+.09*noise())))
                corner = point(curve,end)
                reach = .32+.25*noise()
                membrane(curve,f,end,link,reach)
                strand(corner,mix(origin,corner,.08),point(link,reach),.16)
                strand(mix(origin,corner,.52),origin,point(link,.24),.105)
            return link

        rows = {}
        for y,row in enumerate(alpha):
            xs = [x for x,v in enumerate(row) if v>=112]
            if xs:
                rows[y] = ((xs[0],y),(xs[-1],y))
        top,bottom = min(rows),max(rows)
        height = bottom-top
        def hook(f,side):
            y = top+height*f
            choices = [pair[side] for j,pair in rows.items() if abs(j-y)<max(2,height*.08)]
            if not choices:
                return rows[min(rows,key=lambda j:abs(j-y))][side]
            return max(choices,key=lambda p:abs(p[0]-center[0])-1.2*abs(p[1]-y))
        # Stagger the load across the upper body, flank and hips.
        bands = []
        for l,r in ((.25,.33),(.355,.515),(.565,.38),(.59,.60),(.745,.685),(.79,.89)):
            p,q = hook(l+.05*noise(),0),hook(r+.045*noise(),1)
            if q[0]-p[0] < 5:
                continue
            band = drape(p,q,.29+.21*noise(),.16+.30*noise())
            if bands:
                prev = bands[-1]
                f = .11+.09*noise()
                while f < .92:
                    other = max(.09,min(.91,f+.34*(noise()-.5)))
                    a,b = point(prev,f),point(band,other)
                    if silk_math.dist(a,b)>3:
                        link = join(prev,f,b,.13+.16*noise())
                        join(band,other,point(link,.44),.14)
                    f += .155+.16*noise()
            bands.append(band)
        # Loose filament forks between unevenly loaded spans.
        for upper, lower in zip(bands, bands[1:]):
            f = .24+.5*noise()
            a = point(upper,f)
            b = point(lower,1.-f)
            if silk_math.dist(a,b) > 7:
                link = join(upper,f,b,.24)
                join(lower,1.-f,point(link,.4),.18)
                join(link,.48,point(lower,f),.13)
        # Short, separate catches over projecting limbs. No central wheel.
        for p in anchors:
            if not bands or p[1] < top+.145*height:
                continue
            distance,i,f = min((silk_math.dist(p,point(b,t)),i,t) for i,b in enumerate(bands)
                        for t in (.12,.32,.55,.76,.89))
            if 2 < distance < 19:
                tether = join(bands[i],f,p,.21+.16*noise())
                if distance > 7:
                    join(tether,.63,point(bands[i],.18+.56*f),.17)
        for p,q in gaps:
            if max(p[1],q[1]) < top+.24*height:
                continue
            bridge = drape(p,q,.27+.12*noise(),.10+.22*noise())
            if bands:
                mid = point(bridge,.54)
                distance,i,f = min((silk_math.dist(mid,point(b,t)),i,t) for i,b in enumerate(bands)
                                   for t in (.17,.44,.68,.86))
                if 3 < distance < 13:
                    join(bridge,.54,point(bands[i],f),.16)
        if crown and bands:
            def edge(f, side):
                return rows[min(rows,key=lambda y:abs(y-top-f*height))][side]
            left,right = edge(.065,0),edge(.085,1)
            if right[0]-left[0] >= 5:
                fringe = drape(left,right,.16,.12)
                temple = edge(.155,0)
                join(fringe,.12,temple,.13)
                join(bands[0],.08,temple,.17)
        return ('<svg xmlns="http://www.w3.org/2000/svg" width="896" height="896" viewBox="0 0 64 64">'
                '<g fill="#f4e8ed" transform="translate(.5 .5)">' + ''.join(film) + '</g>'
                '<g fill="none" stroke="#f6e9ef" opacity=".92" stroke-linecap="round" transform="translate(.5 .5)">'
                + ''.join(lines) + '</g></svg>').encode("ascii")

    @silk_cache.lru_cache(maxsize=48)
    def silk_texture(path):
        source = renpy.load_surface(path)
        small = silk_pg.transform.smoothscale(source,(64,64))
        alpha = [[small.get_at((x,y))[3] for x in range(64)] for y in range(64)]
        geometry = silk_geometry(alpha)
        if not geometry:
            return None
        crown = path.rsplit("/",1)[-1].startswith(("nyra_combat_", "momo_combat_", "aurelia_combat_", "embertail_combat_"))
        return im.Data(silk_vector(*geometry,alpha,crown),"silk.svg"), source.get_size()

    def squad_silk_layer(art, size):
        child,flip = art,1
        while isinstance(child,Transform):
            if child.state.xzoom < 0:
                flip = -flip
            child = child.child
        path = getattr(child,"filename",None)
        if not path or not renpy.loadable(path):
            return None
        silk = silk_texture(path)
        if not silk:
            return None
        texture, (w,h) = silk
        scale = min(size[0]/w,size[1]/h)
        return silk_glint(Transform(texture,xysize=(round(w*scale),round(h*scale)),xzoom=flip))
