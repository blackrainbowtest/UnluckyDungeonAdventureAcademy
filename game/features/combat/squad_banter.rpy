init python:
    import pygame_sdl2 as banter_input
    import random as banter_random

    class SquadBanter(renpy.Displayable):
        """Passive listener above the controls. Never consume gameplay events."""
        def __init__(self, battle):
            super(SquadBanter, self).__init__()
            self.battle = battle
            self.reset(0.)

        def reset(self, st):
            self.due = st + 6.
            self.exchange = ()
            self.current = None

        def choose(self):
            speakers = {u["key"] for u in self.battle.living("ally")
                        if not any(k in u["effects"] for k in ("freeze","stun","silence"))}
            length = min(len(speakers), 2)
            pool = [i for i, lines in enumerate(squad_banter_lines)
                    if len(lines) == length and all(k in speakers for k, line in lines)]
            if not pool:
                return ()
            recent = getattr(self.battle, "recent_banter", ())
            fresh = [i for i in pool if i not in recent]
            # Keep cosmetic choices out of the combat RNG stream.
            index = banter_random.choice(fresh or pool)
            self.battle.recent_banter = (recent + (index,))[-3:]
            return squad_banter_lines[index]

        def event(self, ev, x, y, st):
            previous = self.current
            if ev.type in (banter_input.MOUSEMOTION, banter_input.MOUSEBUTTONDOWN,
                           banter_input.MOUSEBUTTONUP, banter_input.KEYDOWN, banter_input.KEYUP,
                           banter_input.JOYBUTTONDOWN) or not banter_input.key.get_focused():
                self.reset(st)
            elif st >= self.due:
                if self.current and not self.exchange:
                    self.reset(st)
                    self.due += 5.
                else:
                    if not self.exchange:
                        self.exchange = self.choose()
                    if self.exchange:
                        self.current, self.exchange = self.exchange[0], self.exchange[1:]
                        self.due = st + 3.8
                    else:
                        self.reset(st)
            if previous != self.current:
                renpy.redraw(self, 0)
            renpy.timeout(max(.01, self.due - st))
            return None

        def render(self, width, height, st, at):
            rv = renpy.Render(width, height)
            if not self.current:
                return rv
            key, line = self.current
            unit = self.battle.units[key]
            x, y = squad_battle_position(unit)
            bottom = max(300, y - squad_battle_sprite_size(unit)[1] + 18)
            label = Text(unit["name"] + " · " + renpy.translate_string(line),
                         size=31, color="#fff4d6", substitute=False, text_align=.5)
            glyphs = renpy.render(label, 500, 250, st, at)
            w, h = glyphs.get_size()
            left = min(max(24, x - w//2 - 20), width - w - 64)
            top = bottom - h - 46
            canvas = rv.canvas()
            canvas.polygon("#efc574", [(x-14,bottom-18),(x+14,bottom-18),(x,bottom)])
            canvas.rect("#efc574", (left,top,w+40,h+30))
            canvas.rect("#201833fa", (left+2,top+2,w+36,h+26))
            rv.blit(glyphs, (left+20, top+15))
            return rv
