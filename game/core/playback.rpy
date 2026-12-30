init python:
    def normal_scene_speed():
        # Stop an active skip, then block Ctrl, Tab and Skip() until this
        # call returns. Nested cutscenes retain the enclosing battle's lock.
        renpy.stop_skipping()
        renpy.dynamic(_skipping=False)
