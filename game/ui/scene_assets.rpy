define -90 missing_art = "gui/shared/missing.svg"

define -90 shared_action_icons = {
    "bus_supplies": "forge_supply",
    "bus_repair": "forge_anvil",
    "shared_room_to_corridor": "room_door",
    "academy_route_main_gate": "academy_to_main_gate",
    "corridor_dormitory_5_bathroom": "take_shower",
    "academy_to_school_shower": "take_shower",
    "corridor_courtyard": "academy_to_academy_courtyard",
}

init -80 python:
    def action_icon_path(key):
        # A dedicated replacement overrides shared artwork.
        base = "images/ui/actions/" + key
        for ext in (".webp", ".png"):
            if renpy.loadable(base + ext):
                return base + ext
        if key in ("invite_riot","invite_lirissa"):
            return character_registry[key[7:]]["portrait"]
        if key == "embertail_visit":
            return "images/characters/embertail/avatars/embertail.webp"
        if key == "cael_visit":
            return "images/characters/cael/avatars/cael.webp"
        return "images/ui/actions/" + shared_action_icons.get(key, key) + ".webp"

    def game_art(path):
        return path if path and renpy.loadable(path) else missing_art

    def missing_art_file(filename):
        if filename != missing_art and filename.lower().endswith((".webp",".png",".jpg",".jpeg",".svg",".avif")):
            return im.Image(missing_art)

    def missing_art_show(name, what, layer):
        return Image(missing_art)

    config.missing_image_callback = missing_art_file
    config.missing_show = missing_art_show

init python:
    def day01_play_sound(path):
        if renpy.loadable(path):
            renpy.sound.play(path)

    def day01_background(filename, title, fallback=None, period=None):
        path = "images/locations/{}.webp".format(filename)
        fallback_path = "images/locations/{}.webp".format(fallback) if fallback else None
        return location_backdrop(path, title, period=period, fallback=fallback_path)

    def scene_sprite(character_id, emotion, name, sprite_files, mirror=None, fallback=None, fallback_pose=None):
        path = "images/characters/" + character_id + "/sprites/"
        if mirror is None:
            mirror = character_id != "nyra"

        def asset_for(attribute):
            for extension in (".png", ".webp"):
                filename = character_id + "_" + attribute + extension
                if path + filename in sprite_files:
                    return path + filename
                candidate = next(
                    (candidate for candidate in sprite_files
                     if candidate.startswith(path) and candidate.endswith("/" + filename)),
                    None,
                )
                if candidate:
                    return candidate
            return None

        asset = asset_for(emotion)
        if not asset and fallback_pose:
            emotion = fallback_pose
            asset = asset_for(emotion)
        if asset:
            return Transform(
                clean_sprite_matte(asset, character_id, emotion),
                xysize=(960, 1020),
                fit="contain",
                yalign=1.0,
                xzoom=-1.0 if mirror else 1.0,
            )

        return Transform(missing_art, xysize=(500, 860), yalign=1.0)
