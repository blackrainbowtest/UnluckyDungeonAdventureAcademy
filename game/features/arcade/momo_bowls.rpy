define momo_bowl_art = "images/ui/minigames/cookie_bowl_"
define momo_bowl_names = (_("Левая миска"), _("Средняя миска"), _("Правая миска"))

init python:
    def momo_bowl_round():
        # Slots are 1-based. Keep the cookie under the same physical bowl.
        start = cookie = renpy.random.randint(1, 3)
        moves = []
        pairs = ((1, 2), (2, 3), (1, 3))
        for duration in (1.10, .96, .84, .73, .63, .55, .48, .42):
            choices = [pair for pair in pairs if not moves or pair != moves[-1][:2]]
            if not moves:
                choices = [pair for pair in choices if cookie in pair]
            left, right = renpy.random.choice(choices)
            moves.append((left, right, duration))
            if cookie in (left, right):
                cookie = left + right - cookie
        return start, tuple(moves), cookie

    def momo_bowl_motion(origin, moves, trans, st, at):
        slot = origin
        for left, right, duration in moves:
            target = left + right - slot if slot in (left, right) else slot
            if st < duration:
                t = st / duration
                ease = t * t * (3 - 2 * t)
                trans.xoffset = round(680 * (slot - origin + (target - slot) * ease))
                # Opposite arcs clear the stationary middle bowl on long swaps.
                height = 290 if right - left == 2 else 168
                direction = 0 if target == slot else (1 if slot == left else -1)
                trans.yoffset = round(direction * height * 4 * t * (1 - t))
                return 0
            st -= duration
            slot = target
        trans.xoffset = (slot - origin) * 680
        trans.yoffset = 0
        return None

transform momo_bowl_slide(origin, moves):
    function renpy.curry(momo_bowl_motion)(origin, moves)

screen momo_bowl_table(phase, cookie=None, moves=(), picked=None):
    modal True
    zorder 205
    add Solid("#100b24ea")
    text _("Три миски") xalign .5 ypos 70 size 72 color "#ffda90"
    if phase == "look":
        $ hint = _("Запомни, где печенье")
    elif phase == "shuffle":
        $ hint = _("Следи за миской!")
    elif phase == "choose":
        $ hint = _("Под какой миской печенье?")
    else:
        $ hint = _("Угадала!") if picked == cookie else _("Вот где было печенье!")
    text hint xalign .5 ypos 184 size 48 color "#fff4df"

    for slot in (1, 2, 3):
        $ cx = 1280 + (slot - 2) * 680
        if phase == "choose":
            button:
                background None
                padding (0, 0)
                pos (cx, 766) anchor (.5, .5)
                xysize (600, 560)
                hover_background Solid("#ffda901a")
                action Return(slot)
                add momo_bowl_art + "covered.webp" align (.5, .5)
                text momo_bowl_names[slot-1] align (.5, 1.) size 40 color "#ffda90"
        elif phase == "shuffle":
            add momo_bowl_art + "covered.webp" pos (cx, 766) anchor (.5, .5) at momo_bowl_slide(slot, moves)
        else:
            $ face = "revealed" if cookie == slot else "empty"
            add momo_bowl_art + face + ".webp" pos (cx, 766) anchor (.5, .5)
            if slot == picked:
                text _("Твой выбор") xpos cx xanchor .5 ypos 1080 size 44 color "#ffda90"

    if phase == "look":
        timer 2.1 action Return()
    elif phase == "shuffle":
        timer (sum(move[2] for move in moves) + .15) action Return()
    elif phase == "result":
        timer 1.85 action Return()
