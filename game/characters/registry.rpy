# Сначала объявляются персонажи (0) и их данные (5), затем общий каталог.
define 10 character_registry = {
    data["id"]: data for data in (
        nyra_data, momo_data, aurelia_data, ironclad_data, embertail_data, riot_data, sylviel_data, liriel_data,
        director_data, instructor_data, tideborn_data, lirissa_data, cael_data, vyrazitha_data, merchant_data, unknown_student_data,
        marta_data, nami_data, lunetta_data, til_data, nella_data, brann_data, orren_data, veyla_data, sorenna_data,
        selma_data, zeyra_data, aelyn_data,
        *campus_people,
        tv_presenter_data, commercial_data, eileen_data, morvel_data,
    )
}

define 20 character_profiles = {
    key: data["profile"] for key, data in character_registry.items()
    if data["relationships"]
}

init 30 python hide:
    for key, data in character_registry.items():
        for pose in data["poses"]:
            path = character_sprite_path(key, pose) or character_sprite_path(key)
            source_pose = path.rsplit("/", 1)[-1][len(key)+1:].rsplit(".", 1)[0] if path else pose
            sprite = scene_sprite(key, source_pose, data["name"], (path,) if path else ())
            renpy.image((key, pose), sprite)
