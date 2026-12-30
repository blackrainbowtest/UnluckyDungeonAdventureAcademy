# Build a reusable vector web from the unmirrored source, never from the framebuffer.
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

    def silk_vector(center, anchors, gaps):
        # Coordinates in a 64-cell square. Each strand has a core and a fine edge.
        lines = []
        def mix(p,q,f):
            return (p[0]+(q[0]-p[0])*f, p[1]+(q[1]-p[1])*f)
        def cord(p,q,control,width,opacity=.9):
            lines.append('<path d="M%.2f %.2f Q%.2f %.2f %.2f %.2f" stroke-width="%.3f" opacity="%.2f"/>' %
                         (*p,*control,*q,width,opacity))
        def bundle(p,q,sag,width):
            mid = mix(p,q,.5)
            for factor,thick in ((1.,1.),(-.58,.46),(.1,.28)):
                cord(p,q,(mid[0]+sag[0]*factor,mid[1]+sag[1]*factor),width*thick)
            for f in (.14,.28,.74,.86):
                point = mix(p,q,f)
                offset = 2*f*(1-f)
                cord(mix(point,(point[0]+sag[0],point[1]+sag[1]),offset),
                     mix(point,(point[0]-sag[0],point[1]-sag[1]),offset*.58),mix(p,q,f+.075),.12,.76)
        for i,p in enumerate(anchors):
            q = anchors[(i+1)%len(anchors)]
            dx,dy = p[0]-center[0],p[1]-center[1]
            width = (.41,.19,.29,.16,.34)[i%5]
            if i%3 == 1:
                cord(center,p,mix(center,p,.5),width,.77)
            else:
                bundle(center,p,(-dy*.095,dx*.095),width)
            for k,f in enumerate((.31,.62,.91)):
                if k==2 and silk_math.dist(p,q)>23:
                    continue
                a = mix(center,p,f+.058*silk_math.sin(i*7.4+k))
                b = mix(center,q,f+.058*silk_math.sin(((i+1)%len(anchors))*7.4+k))
                mid = mix(a,b,.5)
                cord(a,b,mix(mid,center,.24),(.15,.24,.31)[k],.84)
                cord(a,b,mix(mid,center,.37),.105,.72)
                # Curved gussets where the cross threads meet the spokes.
                for end in (a,b):
                    cord(mix(end,center,.19),mix(end,mid,.37),mix(end,center,.045),.14)
                    cord(mix(end,center,.11),mix(end,mid,.21),end,.095)
        for i,(p,q) in enumerate(gaps):
            bundle(p,q,(-(q[1]-p[1])*.13,(q[0]-p[0])*.13),.33 if i%2 else .43)
            cord(mix(p,q,.5),mix(center,q,.76),q,.16)
        return ('<svg xmlns="http://www.w3.org/2000/svg" width="896" height="896" viewBox="0 0 64 64">'
                '<g fill="none" stroke="#f6e9ef" opacity=".92" stroke-linecap="round" transform="translate(.5 .5)">'
                + ''.join(lines) + '</g></svg>').encode("ascii")

    @silk_cache.lru_cache(maxsize=48)
    def silk_texture(path):
        source = renpy.load_surface(path)
        small = silk_pg.transform.smoothscale(source,(64,64))
        geometry = silk_geometry([[small.get_at((x,y))[3] for x in range(64)] for y in range(64)])
        if not geometry:
            return None
        return im.Data(silk_vector(*geometry),"silk.svg"), source.get_size()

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
        return Transform(texture,xysize=(round(w*scale),round(h*scale)),xzoom=flip)
