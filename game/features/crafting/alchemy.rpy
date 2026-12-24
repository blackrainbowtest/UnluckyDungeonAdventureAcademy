default alchemy_discovered = []

init python:
    import pygame_sdl2 as pygame

    def alchemy_grade(key):
        if key in tonic_items:
            return item_database[key]["rarity"]
        return "rare" if key in alchemy_variants else "common"

    def alchemy_known(key):
        if key in tonic_items:
            return key in alchemy_discovered or ("alchemy" in academy_completed_subjects and
                (len(alchemy_recipes[key])==2 or craft_mastery_level("alchemy")>=2))
        return ("alchemy" in academy_completed_subjects if key in ("health_potion","mana_potion","energy_drink")
                else key in alchemy_discovered)

    def alchemy_learn(key):
        if key not in alchemy_discovered:
            alchemy_discovered.append(key)
            renpy.notify(_("Открыт рецепт") + " · " + alchemy_name(key))

    def alchemy_name(key):
        return renpy.translate_string(alchemy_variants[key][1]) if key in alchemy_variants else forge_item_name(key)

    def alchemy_reference(key):
        return [(200 + round(168*math.sin(i*math.pi/6)), 200 - round(168*math.cos(i*math.pi/6)))
                for i in alchemy_symbols[key][1]]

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
            return [n/max(lengths) for n in lengths]
        target = alchemy_reference(key)
        n = len(target)
        expected = signature(target)
        error = 1.
        for i in range(len(vertices)-n+1):
            part = vertices[i:i+n]
            for path in (part,part[::-1]):
                error = min(error,sum(abs(a-b) for a,b in zip(signature(path),expected))/len(expected))
        if error > .24:
            return None
        return max(31,round(100-260*error)), min(3,len(vertices)-n)

    class AlchemyCircle(renpy.Displayable):
        def __init__(self, potion, preview=False):
            super(AlchemyCircle,self).__init__()
            self.potion = potion
            self.preview = preview
            self.points = alchemy_reference(potion) if preview else []
            self.result = None
            self.settled = False

        def render(self,width,height,st,at):
            size = 400 if self.preview else 1000
            rv = renpy.Render(size,size)
            canvas = rv.canvas()
            center = (size//2,size//2)
            canvas.circle("#21132F",center,size//2)
            canvas.circle("#EABE78",center,size//2-4,4)
            for a,b in zip(self.points,self.points[1:]):
                canvas.line("#91F5DE",a,b,8)
            if self.points:
                canvas.circle("#FFD992",self.points[0],12)
            return rv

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
                self.points = []
                self.result = None
                renpy.display.focus.set_grab(self)
            elif renpy.display.focus.get_grab() is not self or not (up or ev.type==pygame.MOUSEMOTION):
                return
            if math.hypot(x-500,y-500)<=500 and len(self.points)<512:
                if not self.points or math.hypot(x-self.points[-1][0],y-self.points[-1][1])>=6:
                    self.points.append((int(x),int(y)))
            if up:
                renpy.display.focus.set_grab(None)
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
            text _("Начни с золотой метки. Нарисуй знак одним движением в любом месте круга. Добавь штрихи на конце для длительного эффекта.") size 32 color "#FFF1DA"
            if circle.result:
                $ quality, turns, extra = alchemy_properties(potion,*circle.result)
                text _("Сила [quality]% · доп. ходов [turns] · бонус [extra]") size 32 color "#91F5DE"
            elif circle.points:
                text _("Знак не распознан. Нарисуй ещё раз.") size 32 color "#FFABAE"
            textbutton _("Сварить") style "modal_primary_button" sensitive bool(circle.result) action Function(circle.finish)
