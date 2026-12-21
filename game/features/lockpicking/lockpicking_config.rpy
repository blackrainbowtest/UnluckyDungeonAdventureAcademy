define lockpicking_art = "images/ui/lockpicking/"
define lockpicking_audio = "audio/sfx/lockpicking/"

define lockpicking_difficulties = {
    "common":    {"name": _("Обычный"),      "stages": 1, "success_zone": 20.0, "hint_zone": 40.0, "reduction": 0.90},
    "uncommon":  {"name": _("Необычный"),    "stages": 2, "success_zone": 14.0, "hint_zone": 32.0, "reduction": 0.75},
    "rare":      {"name": _("Редкий"),       "stages": 5, "success_zone":  8.0, "hint_zone": 22.0, "reduction": 0.55},
    "epic":      {"name": _("Эпический"),    "stages": 5, "success_zone":  6.0, "hint_zone": 17.0, "reduction": 0.40},
    "legendary": {"name": _("Легендарный"),  "stages": 6, "success_zone":  4.0, "hint_zone": 12.0, "reduction": 0.20},
}

define lockpicking_tuning = {
    "min_angle": -90.0,
    "max_angle": 90.0,
    "target_spacing": 22.0,
    "keyboard_degrees": 3.0,
    "drag_degrees_per_pixel": 0.24,
    "evasion_weight": 0.6,
    "speed_weight": 0.4,
    "baseline_power": 5.0,
    "stat_bonus": 0.025,
    "min_reduction": 0.05,
    "max_reduction": 0.98,
    "max_amplitude": 6.0,
    "frequencies": (24.0, 39.0),
    "animation_refresh": 1.0 / 45.0,
    "timer_interval": 0.04,
    "hint_interval": 0.48,
    "hint_volume": 0.48,
}

define lockpicking_animation = {
    "seconds": {"attempting": 0.30, "stage_success": 0.28, "pick_breaking": 0.37,
                "pick_replacing": 0.26, "completed": 0.58},
    "success_turn": 48.0,
    "resistance_turn": 16.0,
    "open_turn": 93.0,
    "break_rotation": -43.0,
    "break_drift": (-74.0, 120.0),
    "replace_drop": -35.0,
}

# The centers and tool pivots are relative to the supplied PNG canvases.
define lockpicking_geometry = {
    "panel": (1640, 1300),
    "touch_panel": (1840, 1300),
    "board": (1240, 790),
    "center": (620, 465),
    "body": {"file": "lock_body.webp", "size": 632, "pivot": (0.50, 0.50), "rotation": 0.0},
    "core": {"file": "lock_core.webp", "size": 507, "pivot": (0.50, 0.50), "rotation": 0.0},
    "wrench": {"file": "tension_wrench.webp", "size": 284, "pivot": (0.057, 0.613), "rotation": 0.0},
    "pick": {"file": "lockpick.webp", "size": 360, "pivot": (0.878, 0.127), "rotation": 135.0},
    "wrench_inset": 28.0,
}

define lockpicking_sounds = {
    "hint": "lockpick_hint.ogg",
    "turn": "lock_turn.ogg",
    "stage": "lockpick_success.ogg",
    "resistance": "lock_resistance.ogg",
    "break": "lockpick_break.ogg",
    "replace": "lockpick_replace.ogg",
    "open": "lock_open.ogg",
}
