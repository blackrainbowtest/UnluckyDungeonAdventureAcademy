# Сначала объявляются персонажи (0) и их данные (5), затем общий каталог.
define 10 character_registry = {
    data["id"]: data for data in (
        nyra_data, momo_data, aurelia_data, ironclad_data, liriel_data,
        director_data, instructor_data, merchant_data, unknown_student_data,
        tv_presenter_data, commercial_data, eileen_data, morvel_data,
    )
}

define 20 character_profiles = {
    key: data["profile"] for key, data in character_registry.items()
    if data["relationships"]
}

init 30 python hide:
    for key, data in character_registry.items():
        for pose, fallback in data["fallbacks"].items():
            actual = pose if character_has_sprite(key, pose) else fallback
            path = character_sprite_path(key, actual) or character_sprite_path(key)
            sprite = scene_sprite(key, actual, data["name"], (path,) if path else ())
            renpy.image((key, pose), sprite)
