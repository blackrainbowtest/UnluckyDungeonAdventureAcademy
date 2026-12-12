init python:
    from math import cos as lockpick_cos, radians as lockpick_radians, sin as lockpick_sin

    def lockpicking_motion(piece, session, phase, trans, st, at):
        if piece == "body":
            return None
        timing = lockpicking_animation
        base = lockpicking_geometry[piece]["rotation"]
        duration = timing["seconds"].get(phase)
        t = min(1.0, session.elapsed() / duration) if duration else 0.0
        eased = t * t * (3.0 - 2.0 * t)
        rotation = 0.0
        xoffset = 0.0
        yoffset = 0.0
        alpha = 1.0

        if piece in ("core", "wrench"):
            if phase == "attempting":
                limit = timing["success_turn"] if session.success else timing["resistance_turn"]
                rotation = limit * eased
            elif phase == "stage_success":
                rotation = timing["success_turn"] * (1.0 - eased)
            elif phase == "pick_breaking":
                rotation = timing["resistance_turn"] * (1.0 - eased)
            elif phase == "completed":
                rotation = timing["success_turn"] + (timing["open_turn"] - timing["success_turn"]) * eased
            if piece == "wrench":
                inset = lockpicking_geometry["wrench_inset"]
                radians = lockpick_radians(rotation)
                xoffset = -inset * lockpick_sin(radians)
                yoffset = inset * lockpick_cos(radians)
        else:
            rotation = session.angle
            if phase == "searching":
                amplitude = lockpicking_amplitude(session.angle, session.record["target_angle"], session.difficulty)
                first, second = lockpicking_tuning["frequencies"]
                rotation += amplitude * (0.7 * lockpick_sin(st * first) + 0.3 * lockpick_sin(st * second))
            elif phase == "attempting" and not session.success:
                first = lockpicking_tuning["frequencies"][0]
                rotation += lockpicking_tuning["max_amplitude"] * t * lockpick_sin(st * first * 2)
            elif phase == "pick_breaking":
                rotation += timing["break_rotation"] * eased
                dx, dy = timing["break_drift"]
                xoffset = dx * eased
                yoffset = dy * eased
                alpha = 1.0 - t
            elif phase == "pick_replacing":
                yoffset = timing["replace_drop"] * (1.0 - eased)
                alpha = eased
            elif phase == "no_lockpicks":
                alpha = 0.0

        trans.rotate = base + rotation
        trans.xoffset = xoffset
        trans.yoffset = yoffset
        trans.alpha = alpha
        if duration or (piece == "pick" and phase == "searching"):
            return lockpicking_tuning["animation_refresh"]
        return None

transform lockpicking_piece(piece, session, phase):
    pos lockpicking_geometry["center"]
    anchor lockpicking_geometry[piece]["pivot"]
    xysize (lockpicking_geometry[piece]["size"], lockpicking_geometry[piece]["size"])
    rotate lockpicking_geometry[piece]["rotation"]
    rotate_pad False
    transform_anchor True
    function renpy.curry(lockpicking_motion)(piece, session, phase)
