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
        if renpy.loadable(path):
            academy_instructor_art[subject] = Transform(path, xysize=(960, 1020), fit="contain", yalign=1.0)
        else:
            academy_instructor_art[subject] = Fixed(
                Text(renpy.translate_string(name), size=47, color="#E9B2FF", align=(0.5, 0.46)),
                xysize=(500, 1020),
            )
