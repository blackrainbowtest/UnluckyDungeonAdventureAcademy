init python:
    import math
    import pygame_sdl2 as pygame

    def alchemy_edges(path):
        return {tuple(sorted(pair)) for pair in zip(path, path[1:])}

    class AlchemyCircle(renpy.Displayable):
        def __init__(self, potion, preview=False):
            super(AlchemyCircle, self).__init__()
            self.potion = potion
            self.preview = preview
            self.errors = 0
            self.settled = False
            self.size = 400 if preview else 1000
            center = self.size // 2
            radius = 168 if preview else 420
            self.nodes = [(center + round(radius * math.sin(i * math.pi / 6)),
                           center - round(radius * math.cos(i * math.pi / 6))) for i in range(12)]
            self.target = alchemy_edges(alchemy_symbols[potion][1])
            self.clear()

        def clear(self):
            self.edges = set()
            self.last = None
            self.pointer = None
            self.wrong = False

        def render(self, width, height, st, at):
            size = self.size
            half = size // 2
            rv = renpy.Render(size, size)
            canvas = rv.canvas()
            center = (half, half)
            radius = half - self.nodes[0][1]
            canvas.circle("#21132F", center, radius + size // 16)
            canvas.circle("#946287", center, radius + size // 16, 3)
            canvas.circle("#EABE78", center, radius, 4)
            canvas.circle("#503553", center, radius * 3 // 4, 2)
            edges = self.target if self.preview else self.edges
            active = {i for edge in edges for i in edge}
            for a, b in edges:
                color = "#91F5DE" if (a, b) in self.target else "#FF8588"
                canvas.line(color, self.nodes[a], self.nodes[b], size // 65)
            if self.pointer is not None:
                canvas.line("#F6D39E", self.nodes[self.last], self.pointer, 7)
            for i, pos in enumerate(self.nodes):
                lit = i in active or i == self.last
                r = 14 if self.preview else 48
                canvas.circle("#FFE2A5" if lit else "#AE80A8", pos, r)
                canvas.circle("#5ED5CA" if lit else "#482C59", pos, r - (3 if self.preview else 6))
                canvas.circle("#FFF0C8", pos, r // 4)
            return rv

        def connect(self, node):
            if self.last is not None and node != self.last:
                edge = tuple(sorted((self.last, node)))
                self.edges.add(edge)
                self.wrong = edge not in self.target
                if self.wrong:
                    self.errors = getattr(self,"errors",0)+1
            self.last = node

        def event(self, ev, x, y, st):
            if self.preview or getattr(self,"settled",False):
                return
            down = ev.type == pygame.MOUSEBUTTONDOWN and ev.button == 1
            up = ev.type == pygame.MOUSEBUTTONUP and ev.button == 1
            if not down and (self.pointer is None or not (up or ev.type == pygame.MOUSEMOTION)):
                return
            # У ребра стрелки до соседней точки всего 56 пикселей.
            hit_radius = 48 if ev.type == pygame.MOUSEMOTION else 78+3*(craft_mastery_level("alchemy")-1)
            node = next((i for i, (nx, ny) in enumerate(self.nodes)
                         if (x - nx)**2 + (y - ny)**2 <= hit_radius**2), None)
            if down:
                if node is None:
                    return
                if self.wrong:
                    self.clear()
                renpy.display.focus.set_grab(self)
            if node is not None and not self.wrong:
                self.connect(node)
            self.pointer = None if up else (int(x), int(y))
            renpy.redraw(self, 0)
            if up:
                renpy.display.focus.set_grab(None)
                if self.edges == self.target:
                    self.clear()
                    renpy.hide_screen("alchemy_drawing")
                    self.settled = True
                    alchemy_brew(self.potion,errors=getattr(self,"errors",0))
                renpy.restart_interaction()
            raise renpy.IgnoreEvent()

screen alchemy_drawing(potion):
    modal True
    zorder 154
    default circle = AlchemyCircle(potion)
    $ title = renpy.translate_string(alchemy_symbols[potion][0])
    use nyra_player_panel(forge_item_name(potion), _("Закрыть"), Hide("alchemy_drawing"), (2100, 1260)):
        add circle pos (90, 160) id "alchemy_circle"
        fixed:
            pos (1120, 170)
            xysize (880, 1000)
            text title xalign 0.5 size 54 color "#FFE0A7"
            add AlchemyCircle(potion, True) xalign 0.5 ypos 90
            text _("Повтори знак слева. Веди по точкам или нажимай на них по очереди."):
                xalign 0.5 ypos 515 xsize 830 text_align 0.5 size 40 color "#FFF1DA"
            if circle.wrong:
                text _("Лишняя линия. Коснись точки, чтобы начать заново.") id "alchemy_retry" xalign 0.5 ypos 695 xsize 840 text_align 0.5 size 38 color "#FFABAE"
            else:
                text "{} / {}".format(len(circle.edges), len(circle.target)) xalign 0.5 ypos 710 size 46 color "#91F5DE"
            hbox:
                xalign 0.5 ypos 830 spacing 22
                textbutton _("Очистить") style "modal_action_button" xsize 390 id "alchemy_clear" action SetScreenVariable("circle", AlchemyCircle(potion))
                textbutton _("Назад") style "modal_action_button" xsize 390 id "alchemy_back" action Hide("alchemy_drawing")
