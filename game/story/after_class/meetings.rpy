default after_class_seen = set()
default after_class_memory = {}
define after_class_scenes = {}

init python:
    def after_class_options(room):
        if web_stage != "done" or squad_battle is not None or momo_morning_stage:
            return []
        return [(renpy.translate_string(title), key)
                for key, (place, day, title, ready) in after_class_scenes.items()
                if room == place and bus_day >= day and key not in after_class_seen and ready()]

label after_class:
    $ after_options = after_class_options(world_state["current_location"])
    if after_options:
        $ after_choice = renpy.display_menu(after_options + [(_("В другой раз"), "leave")])
        if after_choice in dict((key, title) for title, key in after_options):
            $ exit_scene_sprites()
            window auto
            call expression "after_" + after_choice from after_scene_done
            if _return != "later":
                $ after_class_seen.add(after_choice)
            $ exit_scene_sprites()
    jump academy_location

init python:
    def after_cycle(key, lines):
        index = after_class_memory.get(key, 0) % len(lines)
        after_class_memory[key] = (index + 1) % len(lines)
        return lines[index]
