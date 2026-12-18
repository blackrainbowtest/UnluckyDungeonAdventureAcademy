init python:
    def day01_play_sound(path):
        if renpy.loadable(path):
            renpy.sound.play(path)

    def day01_background(filename, title, fallback=None, period=None):
        path = "images/locations/{}.png".format(filename)
        fallback_path = "images/locations/{}.png".format(fallback) if fallback else None
        return location_backdrop(path, title, period=period, fallback=fallback_path)

    def day01_sprite(character_id, emotion, name, png_files, mirror=None, fallback=None):
        path = "images/characters/" + character_id + "/sprites/"
        if mirror is None:
            mirror = character_id != "nyra"

        def asset_for(attribute):
            filename = character_id + "_" + attribute + ".png"
            if path + filename in png_files:
                return path + filename
            return next(
                (candidate for candidate in png_files
                 if candidate.startswith(path) and candidate.endswith("/" + filename)),
                None,
            )

        asset = asset_for(emotion) or asset_for("neutral")
        if asset:
            return Transform(
                asset,
                xysize=(960, 1020),
                fit="contain",
                yalign=1.0,
                xzoom=-1.0 if mirror else 1.0,
            )

        if fallback is not None:
            return fallback
        return Fixed(
            Text(name, size=44, color="#E9B2FF", align=(0.5, 0.35),
                 outlines=[(2, "#160D22", 0, 0)]),
            xysize=(500, 1020),
        )
