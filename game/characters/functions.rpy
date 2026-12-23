define 1 character_sprite_files = sorted(
    path for path in renpy.list_files()
    if path.startswith("images/characters/") and "/sprites/" in path
    and path.endswith((".webp", ".png"))
)

init python:
    def character_data(key, name, speaker, role, short_name, avatars, profile,
                       relationships, required_poses, fallbacks):
        folder = "images/characters/{}/sprites/".format(key)
        sprites = {}
        prefix = key + "_"
        for path in character_sprite_files:
            filename = path.rsplit("/", 1)[-1]
            if path.startswith(folder) and filename.startswith(prefix):
                sprites.setdefault(filename[len(prefix):].rsplit(".", 1)[0], path)

        variants = dict.fromkeys(required_poses.split(), "neutral") if role != "voice" else {}
        variants.update(dict.fromkeys(sprites, "neutral"))
        variants.update(fallbacks)
        avatar = "images/characters/{0}/avatars/{0}.webp".format(key)
        return {
            "portrait": avatar if renpy.loadable(avatar) else None,
            "short_name": short_name,
            "id": key, "name": name, "character": speaker, "type": role,
            "profile": profile, "relationships": relationships,
            "avatars": avatars, "sprite_folder": folder,
            "sprites": sprites, "fallbacks": variants,
        }

    def character_name(key):
        data = character_registry.get(key)
        if data is None:
            return key
        if data["type"] == "player" and player.get("name"):
            return player["name"]
        return renpy.translate_string(data["name"])

    def character_short_name(key):
        short = character_registry[key]["short_name"]
        return renpy.translate_string(short) if short else character_name(key)

    def character_avatars(key):
        return character_registry[key]["avatars"]

    def character_sprite_path(key, pose="neutral"):
        return character_registry[key]["sprites"].get(pose)

    def character_has_sprite(key, pose):
        return character_sprite_path(key, pose) is not None

    def character_has_profile(key):
        return key in character_profiles

    def character_portrait(key):
        data = character_registry.get(key)
        if not data:
            return None
        if data["type"] == "player":
            return data["avatars"].get(player.get("avatar"))
        portrait = data["portrait"]
        if portrait:
            return portrait
        return data["sprites"].get("neutral")

    def character_sprite(key, pose="neutral"):
        variants = character_registry[key]["fallbacks"]
        if not variants:
            return None
        return key + " " + (pose if pose in variants else "neutral")
