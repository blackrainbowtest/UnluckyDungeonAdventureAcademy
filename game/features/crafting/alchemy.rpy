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

    class AlchemyCircle(renpy.Displayable):
        def __init__(self, potion, preview=False):
            super(AlchemyCircle,self).__init__()
            self.potion = potion
            self.preview = preview
            self.points = alchemy_reference(potion) if preview else []
            self.nodes = []
            self.stroke = []
            self.result = None
            self.settled = False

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
            for i in range(12):
                canvas.circle("#976BAF",circle_node(i,size),8 if self.preview else 22)
            path = self.stroke if len(self.stroke)>1 else self.points
            for a,b in zip(path,path[1:]):
                canvas.line("#91F5DE",a,b,10)
                canvas.circle("#91F5DE",b,5)
            if path:
                canvas.circle("#FFD992",path[0],14)
            if self.stroke:
                canvas.circle("#FFFFFF",self.stroke[-1],10)
                renpy.redraw(self, 1.0/60)
            return rv

        def clear(self):
            self.stroke = []
            self.nodes = []
            self.points = []
            self.result = None
            renpy.redraw(self,0)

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
            if down:
                if math.hypot(x-500,y-500)>500:
                    return
                self.stroke = [(int(x),int(y))]
                renpy.display.focus.set_grab(self)
            elif not self.stroke or not (up or ev.type==pygame.MOUSEMOTION):
                return
            point = (int(x),int(y))
            if math.hypot(x-500,y-500)<=500 and (up or math.dist(point,self.stroke[-1])>=5):
                if len(self.stroke)>=512:
                    self.stroke = self.stroke[::2]
                self.stroke.append(point)
            if up:
                renpy.display.focus.set_grab(None)
                if all(math.dist(self.stroke[0],p)<32 for p in self.stroke) and math.dist(self.stroke[0],point)<32:
                    node = min((circle_node(i,1000) for i in range(12)),key=lambda p:math.dist(p,point))
                    if math.dist(node,point)<=56 and len(self.nodes)<13 and (not self.nodes or self.nodes[-1]!=node):
                        self.nodes.append(node)
                        self.points = self.nodes[:]
                else:
                    self.nodes = []
                    self.points = self.stroke
                self.stroke = []
                self.result = alchemy_shape(self.potion,self.points)
                renpy.restart_interaction()
            renpy.redraw(self,0)
            raise renpy.IgnoreEvent()

screen alchemy_drawing(potion):
    modal True
    zorder 154
    default circle = AlchemyCircle(potion)
    use nyra_player_panel(alchemy_name(potion), _("Закрыть"), Hide("alchemy_drawing"), (2100,1260)):
        add circle pos (90,160) id "alchemy_circle"
        vbox:
            pos (1130,190)
            xsize 830
            spacing 24
            text alchemy_symbols[potion][0] size 48 color "#FFE0A7"
            add AlchemyCircle(potion,True) xalign .5
            text _("Рисуй одним движением или нажимай метки по очереди. Начни с любой метки. Для треугольника пропускай по три точки и замкни контур.") size 32 color "#FFF1DA"
            if circle.result:
                $ quality, turns, extra = alchemy_properties(potion,*circle.result)
                text _("Сила [quality]% · доп. ходов [turns] · бонус [extra]") size 32 color "#91F5DE"
            elif circle.nodes:
                text _("Продолжай соединять метки.") size 32 color "#FFD992"
            elif circle.points:
                text _("Знак не распознан. Нарисуй ещё раз.") size 32 color "#FFABAE"
            hbox:
                spacing 20
                textbutton _("Стереть") id "alchemy_clear" style "modal_action_button" action Function(circle.clear)
                textbutton _("Сварить") id "alchemy_confirm" style "modal_primary_button" sensitive bool(circle.result) action Function(circle.finish)
