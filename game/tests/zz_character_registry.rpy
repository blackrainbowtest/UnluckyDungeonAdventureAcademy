testcase character_registry_smoke:
    assert eval set(character_profiles) == {"momo", "aurelia", "ironclad", "director", "unknown_student", "liriel", "merchant", "instructor", "tv_presenter", "morvel"}
    assert eval character_registry["morvel"]["character"] is morvel and character_has_profile("morvel")
    assert eval character_registry["director"]["character"] is academy_director
    assert eval character_registry["liriel"]["character"] is liriel
    assert eval quest_subject_name("talk", "liriel") == character_name("liriel")
    assert eval not character_has_profile("nyra") and character_has_profile("momo")
    assert eval character_sprite("commercial") is None
    assert eval character_sprite("momo", "missing") == missing_art and renpy.loadable(missing_art)
    assert eval all(renpy.has_image((key, pose), exact=True) for key, data in character_registry.items() for pose in data["poses"])
    assert eval character_has_sprite("nyra", "trapped") and character_has_sprite("nyra", "love_potion")
    assert eval character_sprite("nyra", "holding_map") == "nyra holding_map"
    assert eval character_avatars("nyra") and character_short_name("aurelia")
    assert eval all(set(data) == set(nyra_data) for data in character_registry.values())
    assert eval all(set(data["profile"]) == set(ironclad_profile) for data in character_registry.values())
    assert eval all(set(data["profile"][field]) == {"liked", "neutral", "disliked"} for data in character_registry.values() for field in ("replies", "night_replies", "new_food_replies"))
    assert eval "trail_sandwich" in liriel_profile["likes"] and not momo_profile["materials"] and "mithril_ore" in ironclad_profile["materials"]
    assert eval character_food_affinity("momo", "lemon") == "disliked" and character_food_affinity("ironclad", "hunter_pita") == "liked"

init python:
    def check_food_reply_cycles():
        for key, data in character_registry.items():
            profile = data["profile"]
            assert not set(profile["likes"]).intersection(profile["dislikes"])
            for field in ("likes", "dislikes"):
                assert len(set(profile[field]).intersection(kitchen_recipes)) >= 3, key
                assert all(item_database[item].get("edible") for item in profile[field]), key
            for group in ("replies", "night_replies", "new_food_replies"):
                for affinity, options in profile[group].items():
                    if not options and group != "replies":
                        continue
                    assert len(set(options)) >= 3 and all(options), (key, group, affinity)
                    previous = None
                    for cycle in range(3):
                        batch = [character_reply(key, group, affinity) for _ in options]
                        assert set(batch) == set(options) and previous != batch[0]
                        previous = batch[-1]
        return True

testcase food_reply_cycles:
    assert eval check_food_reply_cycles()
