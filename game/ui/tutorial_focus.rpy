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
            shade = Solid("#100A18F5")
            for sx, sy, sw, sh in ((0, 0, width, top), (0, bottom, width, height - bottom),
                                   (0, top, left, bottom - top), (right, top, width - right, bottom - top)):
                if sw > 0 and sh > 0:
                    result.blit(renpy.render(shade, sw, sh, st, at), (sx, sy))
            border = Solid("#FFDC56")
            for bx, by, bw, bh in ((x - 8, y - 8, w + 16, 4), (x - 8, y + h + 4, w + 16, 4),
                                   (x - 8, y - 4, 4, h + 8), (x + w + 4, y - 4, 4, h + 8)):
                result.blit(renpy.render(border, bw, bh, st, at), (bx, by))
            return result

screen tutorial_focus(owner, target, guide="momo"):
    if target:
        $ key = tutorial_focus_key(owner, target)
        $ spotlight = tutorial_focus_misses[0] == key and tutorial_focus_misses[1] >= 2
        add TutorialFocus(owner, target, spotlight) id "tutorial_click_guard"
        if spotlight:
            frame:
                id "tutorial_spotlight_message"
                xalign 0.5
                yalign 1.0
                yoffset -18
                padding (30, 16)
                background Solid("#241633F5")
                hbox:
                    spacing 18
                    $ portrait = character_profile_portrait(guide)
                    if portrait:
                        add Transform(portrait, xysize=(68, 68), fit="contain")
                    $ speaker = aurelia_short_name if guide == "aurelia" else momo_name
                    text _("{speaker} · Вот же она! У ассасинов внимательность тоже прокачивается?").format(speaker=renpy.translate_string(speaker)):
                        yalign 0.5
                        size 37
                        color "#FFF1DA"
