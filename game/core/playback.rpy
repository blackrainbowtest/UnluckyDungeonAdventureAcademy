init python:
    def normal_scene_speed():
        # Stop an active skip, then block Ctrl, Tab and Skip() until this
        # call returns. Nested cutscenes retain the enclosing battle's lock.
        renpy.stop_skipping()
        renpy.dynamic(_skipping=False)

# Direct scene previews and restored battles can bypass dungeon_combat.
# Only release a lock acquired here, never the controller's dynamic lock.
default battle_screen_skip_lock = False

init python:
    def battle_screen_visible():
        return bool(renpy.get_screen("squad_battle_scene") or renpy.get_screen("squad_battle_controls"))

    def sync_battle_skip():
        global battle_screen_skip_lock, _skipping
        if renpy.context_nesting_level():
            return
        if battle_screen_visible():
            renpy.stop_skipping()
            if _skipping:
                battle_screen_skip_lock = True
                _skipping = False
        elif battle_screen_skip_lock:
            renpy.stop_skipping()
            battle_screen_skip_lock = False
            _skipping = True

    config.start_interact_callbacks.append(sync_battle_skip)
