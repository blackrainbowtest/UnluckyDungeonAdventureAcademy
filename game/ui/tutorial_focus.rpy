default tutorial_focus_misses = (None, 0)

init python:
    import pygame_sdl2 as pygame

    def tutorial_focus_key(owner, target):
        return (owner, target, world_state["current_location"])

    def tutorial_focus_miss(owner, target):
        global tutorial_focus_misses
        key = tutorial_focus_key(owner, target)
        previous, count = tutorial_focus_misses
        tutorial_focus_misses = (key, count + 1 if previous == key else 1)
        renpy.restart_interaction()

    def tutorial_focus_reset():
        global tutorial_focus_misses
        tutorial_focus_misses = (None, 0)

    class TutorialFocus(renpy.Displayable):
        def __init__(self, owner, target, spotlight):
            super().__init__()
            self.owner = owner
            self.target = target
            self.spotlight = spotlight
            self.down = None

        def target_rect(self):
            widget = renpy.get_widget(self.owner, self.target)
            # Ren'Py's rendered focus rectangles include nested transforms and viewport clipping.
            for focus in renpy.display.focus.focus_list:
                if widget is not None and focus.widget is widget and focus.x is not None:
                    return (int(focus.x), int(focus.y), int(focus.w), int(focus.h))
            return None

        def place_message(self, trans, st, at):
            rect = self.target_rect()
            above = rect and rect[1] + rect[3] / 2 > config.screen_height / 2
            trans.yalign = 0.0 if above else 1.0
            trans.yoffset = 32 if above else -32
            trans.alpha = 1.0 if rect else 0.0
            return .1

        def event(self, ev, x, y, st):
            if ev.type == pygame.MOUSEBUTTONDOWN and ev.button == 1:
                self.down = (x, y)
            elif ev.type == pygame.MOUSEBUTTONUP and ev.button == 1:
                down = self.down
                self.down = None
                if down is not None and max(abs(x - down[0]), abs(y - down[1])) > 18:
                    return
                rect = self.target_rect()
                if rect:
                    left, top, width, height = rect
                    if not (left <= x < left + width and top <= y < top + height):
                        tutorial_focus_miss(self.owner, self.target)
                        raise renpy.IgnoreEvent()
                    tutorial_focus_reset()
            elif ev.type in (pygame.KEYDOWN, pygame.KEYUP) and renpy.display.behavior.map_event(ev, "button_select"):
                widget = renpy.get_widget(self.owner, self.target)
                if widget and renpy.display.focus.get_focused() is not widget:
                    tutorial_focus_miss(self.owner, self.target)
                    raise renpy.IgnoreEvent()

        def render(self, width, height, st, at):
            width, height = config.screen_width, config.screen_height
            result = renpy.Render(width, height)
            if not self.spotlight:
                return result
            renpy.redraw(self, 0.1)
            rect = self.target_rect()
            if not rect:
                return result
            x, y, w, h = rect
            left, top = max(0, x - 8), max(0, y - 8)
            right, bottom = min(width, x + w + 8), min(height, y + h + 8)
            shade = Solid("#100A18D9")
            for sx, sy, sw, sh in ((0, 0, width, top), (0, bottom, width, height - bottom),
                                   (0, top, left, bottom - top), (right, top, width - right, bottom - top)):
                if sw > 0 and sh > 0:
                    result.blit(renpy.render(shade, sw, sh, st, at), (sx, sy))
            border = Solid("#FFDC56")
            for bx, by, bw, bh in ((x - 8, y - 8, w + 16, 4), (x - 8, y + h + 4, w + 16, 4),
                                   (x - 8, y - 4, 4, h + 8), (x + w + 4, y - 4, 4, h + 8)):
                result.blit(renpy.render(border, bw, bh, st, at), (bx, by))
            # Point from the free side, outside the target hitbox.
            below = y + h / 2 < height / 2
            arrow = renpy.Render(72, 44)
            points = [(1, 42), (36, 1), (71, 42)]
            if not below:
                points = [(px, 43 - py) for px, py in points]
            arrow.canvas().polygon("#FFDC56", points)
            result.blit(arrow, (max(0, min(width - 72, x + w // 2 - 36)), bottom + 8 if below else top - 52))
            return result

screen tutorial_focus(owner, target, guide="momo"):
    if target:
        $ key = tutorial_focus_key(owner, target)
        $ spotlight = tutorial_focus_misses[0] == key and tutorial_focus_misses[1] >= 2
        $ guard = TutorialFocus(owner, target, spotlight)
        add guard id "tutorial_click_guard"
        if spotlight:
            frame:
                id "tutorial_spotlight_message"
                xalign 0.5
                at Transform(function=guard.place_message)
                xmaximum 1820
                padding (30, 16)
                background modal_surface("#241633", "#B78C55", "#FFDC56")
                hbox:
                    spacing 18
                    $ portrait = character_portrait(guide)
                    if portrait:
                        add Transform(portrait, xysize=(68, 68), fit="contain")
                    $ speaker = character_short_name(guide)
                    text renpy.translate_string(_("{speaker} · Вот же она! У ассасинов внимательность тоже прокачивается?")).format(speaker=speaker):
                        yalign 0.5
                        xmaximum 1620
                        size 37
                        color "#FFF1DA"
