init python:
    import math

    def kitchen_dial_point(position):
        angle = math.pi * position / 100
        return round(560 - 486 * math.cos(angle)), round(540 - 486 * math.sin(angle))

    class KitchenDial(renpy.Displayable):
        def __init__(self, position, left, right, **properties):
            super(KitchenDial, self).__init__(**properties)
            self.position = position
            self.left = left
            self.right = right

        def render(self, width, height, st, at):
            render = renpy.Render(1120, 595)
            canvas = render.canvas()
            track = [kitchen_dial_point(step) for step in range(101)]
            canvas.lines("#4A293D", False, track, 42)
            canvas.lines("#D8AB70", False, track, 23)
            if self.position > 0:
                canvas.lines("#F5D7A0", False, track[:self.position + 1], 23)
            canvas.lines("#67DD9A", False, track[self.left:self.right + 1], 28)
            x, y = track[self.position]
            canvas.polygon("#2A172B", ((x, y-38), (x+33, y), (x, y+38), (x-33, y)))
            canvas.polygon("#FFF1BD", ((x, y-30), (x+25, y), (x, y+30), (x-25, y)))
            return render

screen kitchen_timing(timing):
    modal True
    zorder 180
    key "game_menu" action NullAction()
    key "K_SPACE" action Return(timing.rating())
    key "K_RETURN" action Return(timing.rating())
    timer 0.03 repeat True action Function(timing.tick)

    add "gui/overlay/confirm.png"
    button:
        id "kitchen_timing_hit"
        xysize (config.screen_width, config.screen_height)
        padding (0, 0)
        background None
        alt _("Остановить ромб")
        action Return(timing.rating())
        fixed:
            align (0.5, 0.5)
            xysize (1540, 1020)
            add Frame(inventory_art + "inventory_panel.webp", 85, 85)
            text _("Готовка") align (0.5, 0.08) size 55 color "#FFF1C1"
            text _("Нажми, когда ромб окажется на зелёном участке.") align (0.5, 0.183) size 39 color "#F6E7EE"
            add KitchenDial(timing.position(), timing.center - timing.radius, timing.center + timing.radius) align (0.5, 0.64)
            text (_("Зелёный участок даёт 100%. При 30% и ниже нужно повторить попытку.") if timing.tutorial
                  else _("Зелёный участок даёт 100%. При 30% и ниже блюдо портится.")):
                align (0.5, 0.91)
                size 34
                color "#9FE7AD"
