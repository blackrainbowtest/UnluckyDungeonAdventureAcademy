default alchemy_discovered = []

init python:
    import pygame_sdl2 as pygame

    def alchemy_grade(key):
        if key in tonic_items:
            return item_database[key]["rarity"]
        return "rare" if key in alchemy_variants else "common"

    def alchemy_known(key):
        return (key in ("health_potion","mana_potion") or key in alchemy_discovered
                or (key == "energy_drink" and "alchemy" in academy_completed_subjects))

    def alchemy_learn(key):
        if key not in alchemy_discovered:
            alchemy_discovered.append(key)
            renpy.notify(renpy.translate_string(_("Открыт рецепт")) + " · " + alchemy_name(key))

    def alchemy_name(key):
        return renpy.translate_string(alchemy_variants[key][1]) if key in alchemy_variants else forge_item_name(key)

    def circle_node(i, size):
        angle = i * math.pi / 6
        return (round(size*(.5+.42*math.sin(angle))),round(size*(.5-.42*math.cos(angle))))

    def alchemy_reference(key):
        return [circle_node(i,400) for i in alchemy_symbols[key][1]]

    def alchemy_vertices(points, tolerance):
        # Разбиение ломаной по максимальному расстоянию до отрезка.
        if len(points) <= 2:
            return points
        x,y = points[0]
        dx,dy = points[-1][0]-x,points[-1][1]-y
        def distance(p):
            t = max(0,min(1,((p[0]-x)*dx+(p[1]-y)*dy)/float(max(1,dx*dx+dy*dy))))
            return math.hypot(p[0]-x-t*dx,p[1]-y-t*dy)
        gap,i = max((distance(points[i]),i) for i in range(1,len(points)-1))
        if gap <= tolerance:
            return [points[0],points[-1]]
        return alchemy_vertices(points[:i+1],tolerance)[:-1]+alchemy_vertices(points[i:],tolerance)

    def alchemy_shape(key, points):
        if len(points)<3:
            return None
        span = max(max(axis)-min(axis) for axis in zip(*points))
        if span < 60:
            return None
        vertices = alchemy_vertices(points,span*.055)
        if not 3 <= len(vertices) <= 12:
            return None
        # Все попарные расстояния сохраняют развороты, ветвления и замыкания.
        def signature(path):
            lengths = [math.hypot(x-u,y-v) for i,(x,y) in enumerate(path) for u,v in path[:i]]
            scale = max(lengths) or 1
            return [n/scale for n in lengths]
        target = alchemy_reference(key)
        n = len(target)
        closed = target[0]==target[-1]
        expected = [signature(target)]
        if closed:
            ring = target[:-1]
            expected = [signature(ring[i:]+ring[:i+1]) for i in range(len(ring))]
        error = 1.
        for i in range(len(vertices)-n+1):
            part = vertices[i:i+n]
            if closed and math.dist(part[0],part[-1]) > .15*span:
                continue
            for path in (part,part[::-1]):
                actual = signature(path)
                for pattern in expected:
                    error = min(error,sum(abs(a-b) for a,b in zip(actual,pattern))/len(pattern))
        if error > .24:
            return None
        return max(31,round(100-260*error)), min(3,len(vertices)-n)

    # Undirected chords. A retraced arrowhead counts only once.
    def alchemy_edges(path):
        return frozenset((min(a,b),max(a,b)) for a,b in zip(path,path[1:]) if a != b)

    def alchemy_node(point):
        distance, i = min((math.dist(point,circle_node(i,1000)),i) for i in range(12))
        return i if distance <= 72 else None

    def alchemy_patterns(key):
        path = alchemy_symbols[key][1]
        seen = set()
        for direction in (1,-1):
            for offset in range(12):
                nodes = [(offset+direction*i)%12 for i in path]
                edges = alchemy_edges(nodes)
                if edges not in seen:
                    seen.add(edges)
                    yield edges

    def alchemy_match(key, edges):
        # Allow one misplaced vertex, preserving every connection and closure.
        close = None
        for pattern in alchemy_patterns(key):
            if pattern <= edges:
                return 100, pattern
            if close or len(pattern)>len(edges) or key in master_glyphs:
                continue
            nodes = set(i for edge in pattern for i in edge)
            for old in nodes:
                if any(old not in e and e not in edges for e in pattern):
                    continue
                for new in ((old-1)%12,(old+1)%12):
                    if new in nodes:
                        continue
                    moved = frozenset(tuple(sorted(new if i==old else i for i in e)) for e in pattern)
                    if moved <= edges:
                        close = (75,moved)
        return close

    def alchemy_guides(key):
        signs = ("health_potion","mana_potion","energy_drink","rose","mist","spark")
        primary = next(k for k in signs if alchemy_symbols[k][1]==alchemy_symbols[key][1])
        return (primary,) + tuple(k for k in signs if k != primary) + tuple(master_glyphs)

    def alchemy_analyze(key, edges):
        edges = frozenset(edges)
        signs = alchemy_guides(key)
        primary = signs[0]
        main = alchemy_match(primary,edges)
        if not main:
            return None, ()
        score, used = main
        found = [primary]
        hp = mp = turns = 0
        # Prefer exact matches. A second sign needs at least two distinct chords.
        candidates = []
        for sign in signs:
            if sign != primary:
                match = alchemy_match(sign,edges)
                if match:
                    candidates.append((match[0],len(match[1]),sign,match[1]))
        for accuracy, count, sign, pattern in sorted(candidates,reverse=True):
            if len(pattern-used) < (count//2+1 if sign in master_glyphs else 2):
                continue
            used = used | pattern
            found.append(sign)
            value = (2*count*accuracy)//100
            if sign in master_glyphs:
                kind = master_glyphs[sign][2]
                hp += 4*count if kind=="hp" else 0
                mp += 4*count if kind=="mp" else 0
                turns += 3 if kind=="time" else 0
            elif sign in ("health_potion","rose"):
                hp += value
            elif sign in ("mana_potion","mist"):
                mp += value
            else:
                turns += 1
        # Only meaningful detail raises potency. Random extra lines dilute it.
        detail = max(0,len(used)-3-len(edges-used))
        turns = min(6,turns+detail//3)
        return (score,turns,min(48,hp),min(48,mp),detail), tuple(found)

    def alchemy_extras(traits):
        return traits[3:5] if len(traits)>=5 else (0,0)

    def alchemy_restore(traits):
        hp,mp = alchemy_extras(traits)
        if hp:
            change_player_hp(hp)
        if mp:
            change_player_mp(mp)

    def alchemy_caption(traits,item=None):
        strength,turns,extra = traits[:3]
        hp,mp = alchemy_extras(traits)
        parts = ["{}%".format(strength),renpy.translate_string(_("Ходы +{}")).format(turns)]
        if extra:
            legacy = {"health_potion":"+3 MP","mana_potion":"+3 HP","energy_drink":"+1"}
            parts.append(legacy.get(item,"+4 " + renpy.translate_string(_("Барьер"))))
        if hp:
            parts.append("+{} HP".format(hp))
        if mp:
            parts.append("+{} MP".format(mp))
        return "  ·  ".join(parts)

    class AlchemyCircle(renpy.Displayable):
        def __init__(self, potion, preview=False):
            super(AlchemyCircle,self).__init__()
            self.potion = potion
            self.preview = preview
            self.points = alchemy_reference(potion) if preview else []
            self.edges = []
            self.anchor = None
            self.found = ()
            self.stroke = []
            self.result = None
            self.settled = False
            self.sparks = []

        def scatter(self, st, burst):
            for i in range(16 if burst else 3):
                angle = i*2.4+st*7
                speed = (80+i*10) if burst else 65
                self.sparks.append((st,self.cursor,speed*math.cos(angle),speed*math.sin(angle),burst))
            self.sparks = self.sparks[-72:]

        def per_interact(self):
            if not self.preview:
                renpy.redraw(self, 0)

        def render(self,width,height,st,at):
            size = 400 if self.preview else 1000
            rv = renpy.Render(size,size)
            canvas = rv.canvas()
            center = (size//2,size//2)
            canvas.circle("#21132F",center,size//2)
            canvas.circle("#EABE78",center,size//2-4,4)
            for radius in (.36,.46,.48):
                canvas.circle("#654369",center,int(size*radius),2)
            for tick in range(60):
                a = tick*math.pi/30
                canvas.line("#C79762",*(tuple(round(size*(.5+d*f)) for f in (math.cos(a),math.sin(a))) for d in (.48,.455 if tick%5==0 else .47)),2)
            for i in range(12):
                canvas.circle("#EAC282",circle_node(i,size),11 if self.preview else 26)
                canvas.circle("#976BAF",circle_node(i,size),8 if self.preview else 22)
            paths = [self.points] if self.preview else [[circle_node(i,size) for i in edge] for edge in self.edges]
            for path in paths:
                for a,b in zip(path,path[1:]):
                    canvas.line("#386279",a,b,9 if self.preview else 19)
                    canvas.line("#91F5DE",a,b,4 if self.preview else 9)
                    canvas.line("#EAFFFF",a,b,2)
            if self.anchor is not None:
                canvas.circle("#FFD992",circle_node(self.anchor,size),18)
            if self.stroke:
                canvas.line("#FFFFFF",circle_node(self.stroke[-1],size),self.cursor,6)
            for born,(x,y),vx,vy,burst in getattr(self,"sparks",()):
                t = st-born
                if 0 <= t < .42:
                    canvas.circle("#FFE492" if burst else "#98FFFF",(int(x+t*vx),int(y+t*vy+155*t*t)),max(1,int(8-18*t)))
                    renpy.redraw(self,.025)
            return rv

        def refresh(self):
            self.result, self.found = alchemy_analyze(self.potion,self.edges)
            renpy.redraw(self,0)
            renpy.restart_interaction()

        def clear(self):
            self.stroke = []
            self.edges = []
            self.anchor = None
            self.refresh()

        def undo(self):
            self.anchor = None
            if self.edges:
                self.edges.pop()
            self.refresh()

        def connect(self,a,b):
            edge = (min(a,b),max(a,b))
            if a != b and edge not in self.edges and len(self.edges)<16:
                self.edges.append(edge)
                forge_fx("link")

        def finish(self):
            if self.result and not self.settled:
                if alchemy_brew(self.potion,shape=self.result):
                    self.settled = True
                    renpy.hide_screen("alchemy_drawing")

        def event(self,ev,x,y,st):
            if self.preview or self.settled:
                return
            down = ev.type == pygame.MOUSEBUTTONDOWN and ev.button == 1
            up = ev.type == pygame.MOUSEBUTTONUP and ev.button == 1
            if not (down or up or ev.type == pygame.MOUSEMOTION):
                return
            self.cursor = (int(x),int(y))
            if down:
                node = alchemy_node(self.cursor)
                if node is None:
                    return
                self.stroke = [node]
                self.dragged = False
                renpy.display.focus.set_grab(self)
            elif self.stroke and (up or ev.type == pygame.MOUSEMOTION):
                node = alchemy_node(self.cursor)
                if node is None:
                    self.dragged = True
                if node is not None and node != self.stroke[-1]:
                    self.connect(self.stroke[-1],node)
                    self.stroke = [node]
                    self.dragged = True
                if not hasattr(self,"sparks"):
                    self.sparks = []
                self.scatter(st,up)
                if up:
                    renpy.display.focus.set_grab(None)
                    if self.dragged:
                        self.anchor = None
                    elif node == self.anchor:
                        self.anchor = None
                    else:
                        if self.anchor is not None:
                            self.connect(self.anchor,node)
                        self.anchor = node
                    self.stroke = []
                    self.refresh()
            else:
                return
            renpy.redraw(self,0)
            raise renpy.IgnoreEvent()

screen alchemy_drawing(potion):
    on "show" action SetField(config, "skipping", None)
    key "skip" action NullAction()
    key "toggle_skip" action NullAction()
    key "fast_skip" action NullAction()
    modal True
    zorder 154
    default circle = AlchemyCircle(potion)
    default guide = 0
    $ guides = alchemy_guides(potion)
    use nyra_player_panel(alchemy_name(potion), _("Закрыть"), Hide("alchemy_drawing"), (2100,1260)):
        add circle pos (90,160) id "alchemy_circle"
        vbox:
            pos (1130,160)
            xsize 830
            spacing 10
            hbox:
                spacing 24
                text alchemy_symbols[guides[guide]][0] size 40 color "#FFE0A7" yalign .5
                textbutton _("Следующий знак") style "modal_button" action SetScreenVariable("guide",(guide+1)%len(guides))
            add AlchemyCircle(guides[guide],True) xalign .5
            text _("Соединяй точки отдельными штрихами или касаниями. Повторное касание снимает выбор. Совмещай знаки для бонусов.") size 28 color "#FFF1DA"
            text _("Треугольник и ромб дают HP, стрелка и звезда — MP. Молния и зигзаг продлевают эффект.") size 26 color "#FFD992"
            if circle.result:
                $ traits = alchemy_properties(potion,*circle.result)
                $ symbols = " + ".join(renpy.translate_string(alchemy_symbols[k][0]) for k in circle.found)
                text symbols size 27 color "#FFE0A7"
                text alchemy_caption(traits) size 29 color "#91F5DE"
            else:
                $ main_sign = renpy.translate_string(alchemy_symbols[potion][0])
                text _("Основной знак — [main_sign]. До 16 линий.") size 28 color "#FFD992"
            hbox:
                spacing 12
                textbutton _("-1") style "modal_action_button" action Function(circle.undo)
                textbutton _("Стереть") id "alchemy_clear" style "modal_action_button" action Function(circle.clear)
                textbutton _("Сварить") id "alchemy_confirm" style "modal_primary_button" sensitive bool(circle.result) action Function(circle.finish)
