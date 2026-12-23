define momo_sprite_aliases = {"happy": "smile"}

init python:
    def day01_play_sound(path):
        if renpy.loadable(path):
            renpy.sound.play(path)

    def day01_background(filename, title, fallback=None, period=None):
        path = "images/locations/{}.webp".format(filename)
        fallback_path = "images/locations/{}.webp".format(fallback) if fallback else None
        return location_backdrop(path, title, period=period, fallback=fallback_path)

    def scene_sprite(character_id, emotion, name, sprite_files, mirror=None, fallback=None):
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

        if character_id == "momo":
            emotion = momo_sprite_aliases.get(emotion, emotion)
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


init python:
    def guild_passer():
        paths = sorted(path for path in renpy.list_files()
                       if path.startswith("images/locations/guild_passers/") and path.lower().endswith((".png", ".webp")))
        if not paths:
            return Null()
        renpy.random.shuffle(paths)
        sprites = tuple(guild_passer_steps(Transform(path, xysize=(320, 480), fit="contain")) for path in paths)
        return DynamicDisplayable(_guild_passer_frame, sprites, renpy.random.uniform(9.0, 15.0))

    def _guild_passer_frame(st, at, sprites, duration):
        interval = duration + 2.0
        index, elapsed = divmod(st, interval)
        if elapsed >= duration:
            return Null(), interval - elapsed
        start = -220
        end = config.screen_width + 220
        x = int(start + (end - start) * elapsed / duration)
        return Transform(sprites[int(index) % len(sprites)], xcenter=x, yalign=0.78), 1.0 / 30

transform guild_passer_steps:
    yoffset 0
    easeout 0.22 yoffset -12
    easein 0.22 yoffset 0
    repeat
