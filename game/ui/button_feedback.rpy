# Passive overlay. Keep hit rectangles, action dispatch and viewport drags native.
init python:
    import time
    import math
    import pygame_sdl2 as pygame

    class ButtonFeedback(renpy.Displayable):
        def __init__(self):
            super().__init__()
            self.hover = self.down = self.burst = None
            self.entered = self.released = 0.

        def allows_overlay(self, widget):
            # Quest headers already highlight on hover. A zoomed copy over
            # the translucent face leaves the original lettering visible.
            widget_id = getattr(widget, "id", None)
            return not (isinstance(widget_id, str) and (
                widget_id == "quest_tracker_toggle" or widget_id.startswith("quest_row_")))

        def target(self):
            widget = renpy.display.focus.get_focused()
            if not isinstance(widget, renpy.display.behavior.Button) or not widget.clicked:
                return None
            if not self.allows_overlay(widget):
                return None
            x,y,w,h = renpy.display.focus.focus_coordinates()
            if x is None or not (16 <= w <= 1450 and 16 <= h <= 340):
                return None
            # Skip clipped rows, scaled panels and invisible full-screen catchers.
            if getattr(widget, "window_size", None) != (w,h):
                return None
            return tuple(map(int, (x,y,w,h)))

        def event(self, ev, x, y, st):
            if ev.type not in (pygame.MOUSEMOTION, pygame.MOUSEBUTTONDOWN, pygame.MOUSEBUTTONUP):
                return
            rect = self.target()
            now = time.monotonic()
            if rect != self.hover:
                self.hover, self.entered = rect, now
                self.down = None
            if ev.type == pygame.MOUSEBUTTONDOWN and ev.button == 1:
                self.down, self.burst = rect, None
            elif ev.type == pygame.MOUSEBUTTONUP and ev.button == 1:
                if rect and rect == self.down:
                    self.burst, self.released = rect, now
                self.down = None
            renpy.redraw(self, 0)

        def per_interact(self):
            renpy.redraw(self, 0)

        def render(self, width, height, st, at):
            out = renpy.Render(width, height)
            now = time.monotonic()
            age = now-self.released
            rect = self.target()
            if rect and rect == self.hover:
                x,y,w,h = rect
                t = min(1., (now-self.entered)/.10)
                zoom = 1. + .034*t
                light = .105*t
                if self.down == rect:
                    zoom, light = 1., -.23
                elif rect == self.burst and age < .26:
                    zoom += .078*math.sin(age*36)*math.exp(-age*12)
                if t < 1.:
                    renpy.redraw(self, 0)
                widget = renpy.display.focus.get_focused()
                image = Transform(widget, zoom=zoom, matrixcolor=BrightnessMatrix(light))
                layer = renpy.render(image, w,h,st,at)
                rw,rh = layer.get_size()
                out.blit(layer, (x+(w-rw)//2,y+(h-rh)//2), focus=False)
            if self.burst and age < .36:
                renpy.redraw(self, 0)
                x,y,w,h = self.burst
                # Clip the moving highlight to the original face.
                if rect == self.burst and age < .24:
                    face = renpy.Render(w,h)
                    u = int((w+h*.5+54)*age/.24)-54
                    face.canvas().polygon("#fff6d948",[(u,0),(u+54,0),(u+54-int(h*.5),h),(u-int(h*.5),h)])
                    out.blit(face,(x,y))
                p = age/.36
                sparks = renpy.Render(w+128, h+160)
                canvas = sparks.canvas()
                for sx in (-1,1):
                    for sy in (-1,1):
                        for dx,dy in ((48,19),(22,47),(37,36)):
                            d = p*(2-p)
                            a = int(64+w*.5+sx*(w*.48+dx*d))
                            b = int(80+h*.5+sy*(h*.45+dy*d)+16*p*p)
                            r = max(1,round((1-p)*(6 if dx==37 else 4)))
                            canvas.polygon((255,223,144,int(255*(1-p))),[(a-r,b),(a,b-2*r),(a+r,b),(a,b+2*r)])
                out.blit(sparks,(x-64,y-80))
            return out

    config.always_shown_screens.append("button_feedback")

define button_feedback_layer = ButtonFeedback()

screen button_feedback():
    zorder 10000
    add button_feedback_layer
