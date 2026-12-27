define academy_instructor_names = {
    "orientation": _("Ивар"),
    "magic": lirissa_name,
    "monsters": vyrazitha_name,
    "alchemy": morvel_name,
    "combat": tideborn_name,
    "history": cael_name,
}

init 2 python:
    academy_instructor_art = {}
    for subject, name in academy_instructor_names.items():
        if subject == "monsters":
            academy_instructor_art[subject] = "vyrazitha neutral"
            continue
        if subject == "history":
            academy_instructor_art[subject] = "cael neutral"
            continue
        if subject == "magic":
            academy_instructor_art[subject] = "lirissa neutral"
            continue
        if subject == "combat":
            academy_instructor_art[subject] = "tideborn neutral"
            continue
        if subject == "alchemy":
            academy_instructor_art[subject] = "morvel neutral"
            continue
        path = "images/characters/instructors/{}/neutral.webp".format(subject)
        if subject == "orientation" and not renpy.loadable(path):
            path = "images/characters/instructor/sprites/instructor_neutral.webp"
        academy_instructor_art[subject] = Transform(path, xysize=(960, 1020), fit="contain", yalign=1.0) if renpy.loadable(path) else Null()
