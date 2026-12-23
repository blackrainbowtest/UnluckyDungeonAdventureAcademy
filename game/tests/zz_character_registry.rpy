testcase character_registry_smoke:
    assert eval set(character_profiles) == {"momo", "aurelia", "ironclad"}
    assert eval character_registry["director"]["character"] is academy_director
    assert eval character_registry["liriel"]["character"] is liriel
    assert eval quest_subject_name("talk", "liriel") == character_name("liriel")
    assert eval not character_has_profile("nyra") and character_has_profile("momo")
    assert eval character_sprite("commercial") is None
    assert eval character_sprite("momo", "missing") == "momo neutral"
    assert eval all(renpy.has_image((key, pose), exact=True) for key, data in character_registry.items() for pose in data["fallbacks"])
    assert eval character_has_sprite("nyra", "trapped") and character_has_sprite("nyra", "love_potion")
    assert eval character_sprite("nyra", "holding_map") == "nyra holding_map"
    assert eval character_avatars("nyra") and character_short_name("aurelia")
    assert eval all(set(data) == set(nyra_data) for data in character_registry.values())
    assert eval all(set(data["profile"]) == set(ironclad_profile) for data in character_registry.values())
    assert eval all(set(data["profile"][field]) == {"liked", "neutral", "disliked"} for data in character_registry.values() for field in ("replies", "night_replies", "new_food_replies"))
    assert eval not liriel_profile["likes"] and not momo_profile["materials"] and "mithril_ore" in ironclad_profile["materials"]
    assert eval character_food_affinity("momo", "lemon") == "disliked" and character_food_affinity("ironclad", "hunter_pita") == "liked"
