define kitchen_minigame_art = "images/ui/kitchen/"

init python:
    import math

    def kitchen_dial_point(position):
        angle = math.radians(28 + 124 * position / 100)
        return round(1280 - 500 * math.cos(angle)), round(775 - 340 * math.sin(angle))

    class KitchenDial(renpy.Displayable):
        def __init__(self, left, right, **properties):
            super(KitchenDial, self).__init__(**properties)
            self.left = left
            self.right = right

        def render(self, width, height, st, at):
            render = renpy.Render(2560, 1440)
            canvas = render.canvas()
            track = [kitchen_dial_point(step) for step in range(101)]
            canvas.lines("#39262D", False, track, 18)
            canvas.lines("#D8AB70", False, track, 5)
            target = track[max(0, self.left):min(100, self.right) + 1]
            canvas.polygon("#76D69E48", [(1280, 775)] + target)
            canvas.lines("#76E6A6", False, target, 23)
            for i in range(0,101,5):
                canvas.circle("#FFE3A4",track[i],6 if i%25==0 else 3)
            for x,y in (target[0],target[-1]):
                canvas.polygon("#FFFACB",[(x,y-19),(x+11,y),(x,y+19),(x-11,y)])
            return render

screen kitchen_timing(timing, dish=None):
    $ sweet = any(k in kitchen_recipes.get(dish, ()) for k in ("apple","cinnamon","honey","blueberries","strawberries","plum","pear","berry_preserves"))
    on "show" action SetField(config, "skipping", None)
    key "skip" action NullAction()
    key "toggle_skip" action NullAction()
    key "fast_skip" action NullAction()
    modal True
    zorder 180
    key "game_menu" action NullAction()
    default submitted_quality = None
    $ released = submitted_quality is not None
    $ toss = SetScreenVariable("submitted_quality", timing.rating())
    if released:
        timer 0.32 action [Function(timing.complete_toss, submitted_quality), SetScreenVariable("submitted_quality", None)]
    else:
        key ["K_SPACE", "K_RETURN"] action toss
        timer 0.03 repeat True action Function(timing.tick)

    button:
        id "kitchen_timing_hit"
        xysize (config.screen_width, config.screen_height)
        padding (0, 0)
        background None
        alt (_("Добавить щепотку сахара") if sweet else _("Бросить щепотку соли"))
        action (NullAction() if released else toss)
        fixed:
            xysize (2560, 1440)
            add kitchen_minigame_art + "station.webp"
            add Solid("#1A101B50")
            add KitchenDial(timing.center - timing.radius, timing.center + timing.radius)
            add Transform(kitchen_minigame_art + "pot.webp", xysize=(570, 570)) pos (995, 558)
            $ hand_x, hand_y = kitchen_dial_point(timing.position())
            if released:
                add Transform(kitchen_minigame_art + "salt_particles.webp", xysize=(120, 120)):
                    at kitchen_salt_toss(hand_x, hand_y)
                if submitted_quality > 30:
                    add Transform(kitchen_minigame_art + "salt_impact.webp", xysize=(220, 220)):
                        pos (1280, 775)
                        anchor (0.5, 0.5)
                        at kitchen_salt_impact
            add Transform(kitchen_minigame_art + ("nayra_salt_release.webp" if released else "nayra_salt_pinch.webp"), xysize=(215, 215)):
                pos (hand_x, hand_y)
                anchor (0.67, 0.86)
            add Transform(kitchen_minigame_art + "pot_front.webp", xysize=(570, 570)) pos (995, 558)
            add Solid("#180E19C0", xysize=(2560, 230))
            add Solid("#180E19C0", xysize=(2560, 160)) yalign 1.0
            text _("Готовка") xalign 0.5 ypos 42 size 55 color "#FFF1C1"
            text (_("Добавь сахар, когда рука окажется в зелёном секторе.") if sweet else _("Брось соль, когда рука окажется в зелёном секторе.")) xalign 0.5 ypos 131 size 39 color "#F6E7EE"
            if timing.required_hits > 1:
                $ hits = timing.hits
                $ required = timing.required_hits
                text _("Попадания: [hits]/[required]") xalign 0.5 ypos 192 size 30 color "#FFD381"
            text (_("Пять точных бросков. Промах можно повторить.") if timing.required_hits == 5 else _("Только зелёный сектор засчитывает попадание. Промах снижает качество блюда.") if timing.required_hits > 1
                  else _("Зелёный участок даёт 100%. При 30% и ниже нужно повторить попытку.") if timing.tutorial
                  else _("Зелёный участок даёт 100%. При 30% и ниже блюдо портится.")):
                align (0.5, 0.91)
                size 34
                color "#9FE7AD"

transform kitchen_salt_toss(x, y):
    anchor (0.5, 0.5)
    pos (x, y)
    easein 0.23 pos (1280, 775)
    linear 0.08 alpha 0.0

transform kitchen_salt_impact:
    alpha 0.0
    pause 0.19
    linear 0.05 alpha 1.0
    linear 0.08 alpha 0.0
