define academy_instructor_names = {
    "orientation": _("Ивар"),
    "magic": _("Селена"),
    "monsters": _("Рута"),
    "alchemy": _("Тавин"),
    "combat": _("Мира"),
    "history": _("Леон"),
}

init 2 python:
    academy_instructor_art = {}
    for subject, name in academy_instructor_names.items():
        path = "images/characters/instructors/{}/neutral.webp".format(subject)
        if subject == "orientation" and not renpy.loadable(path):
            path = "images/characters/instructor/sprites/instructor_neutral.webp"
        academy_instructor_art[subject] = Transform(path, xysize=(960, 1020), fit="contain", yalign=1.0) if renpy.loadable(path) else Null()
