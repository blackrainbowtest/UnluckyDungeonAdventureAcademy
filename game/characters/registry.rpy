# Сначала объявляются персонажи (0) и их данные (5), затем общий каталог.
define 10 character_registry = {
    data["id"]: data for data in (
        nyra_data, momo_data, aurelia_data, ironclad_data, liriel_data,
        director_data, instructor_data, merchant_data, unknown_student_data,
        tv_presenter_data, commercial_data, eileen_data,
    )
}

define 20 character_profiles = {
    key: data["profile"] for key, data in character_registry.items()
    if data["profile"] is not None
}

# Старые имена изображений остаются доступны для сохранённых сцен.
define 20 legacy_sprite_tags = {
    "director": "day01_director_sprite",
    "momo": "day01_momo_sprite",
    "unknown_student": "day01_unknown_student_sprite",
    "tv_presenter": "day01_tv_presenter_sprite",
    "nyra": "day01_nyra_sprite",
    "liriel": "guild_liriel_sprite",
    "aurelia": "aurelia_dormitory_sprite",
}

init 30 python hide:
    for key, data in character_registry.items():
        for pose, fallback in data["fallbacks"].items():
            actual = pose if pose in data["sprites"] else fallback
            path = data["sprites"].get(actual) or data["sprites"].get("neutral")
            files = (path,) if path and renpy.loadable(path) else character_sprite_files
            sprite = day01_sprite(key, actual, data["name"], files)
            renpy.image((key, pose), sprite)
            if key in legacy_sprite_tags:
                renpy.image((legacy_sprite_tags[key], pose), sprite)
