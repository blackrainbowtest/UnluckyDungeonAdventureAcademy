testcase character_registry_smoke:
    assert eval set(character_profiles) == {"momo", "aurelia", "ironclad"}
    assert eval character_registry["director"]["character"] is academy_director
    assert eval character_registry["liriel"]["character"] is liriel
    assert eval quest_subject_name("talk", "liriel") == character_name("liriel")
    assert eval not character_has_profile("nyra") and character_has_profile("momo")
    assert eval character_sprite("commercial") is None
    assert eval character_sprite("momo", "missing") == "momo neutral"
    assert eval all(renpy.has_image((key, pose), exact=True) for key, data in character_registry.items() for pose in data["fallbacks"])
    assert eval all(renpy.has_image((tag, pose), exact=True) for key, tag in legacy_sprite_tags.items() for pose in character_registry[key]["fallbacks"])
