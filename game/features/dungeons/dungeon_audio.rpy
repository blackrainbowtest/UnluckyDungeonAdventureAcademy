# First clip is the continuous bed. Detail clips can be shared across zones.
define dungeon_sound_layers = {
    "cave": ("cave_wind", "cave_drops", "cave_stones", "cave_stream", "cave_bats",
             "rat_run", "rat_squeaks", "rat_gnaw", "bat_colony", "bat_pass",
             "cave_fall", "cave_echo", "cave_crawl", "cave_pool"),
    "sewer": ("sewer_flow", "sewer_drain", "sewer_pipe", "sewer_splash", "sewer_grate",
              "sewer_leak", "rat_squeaks", "rat_run", "rat_gnaw", "cave_drops", "cave_crawl"),
    "toxic": ("toxic_hiss", "toxic_acid", "toxic_sludge", "toxic_vent", "toxic_fumes",
              "rat_run", "cave_crawl", "cave_drops"),
    "lava": ("lava_magma", "lava_burst", "lava_crust", "lava_ember", "lava_tremor",
             "cave_fall", "cave_stones", "cave_echo"),
}

init python:
    import random as dungeon_audio_random

    renpy.music.register_channel("dungeon_air", mixer="sfx", loop=True)
    renpy.music.register_channel("dungeon_details", mixer="sfx", loop=True)

    def dungeon_room_sound(room):
        theme = room.get("background", "").rsplit("/", 1)[-1].split("_", 1)[0]
        if theme in ("acid", "toxic"):
            return "toxic"
        if theme == "lava":
            return "lava"
        # Plain corridors inherit the room's original habitat even after combat.
        if theme == "plain":
            enemy = room.get("enemy")
            if enemy in ("acid_centipede", "sporecap"):
                return "toxic"
            if enemy in ("ember_lizard", "ash_salamander"):
                return "lava"
        return "cave"

    def dungeon_ambience(zone=None, opening=None):
        if zone is None:
            for channel in ("dungeon_air", "dungeon_details"):
                renpy.music.stop(channel=channel, fadeout=.65)
            return

        prefix = "audio/dungeons/"
        bed, *accents = dungeon_sound_layers[zone]
        path = prefix + bed + ".ogg"
        # Opening the map, returning from combat or walking to a similar
        # room must not restart the wind or the detail sequence.
        if tuple(renpy.music.get_loop(channel="dungeon_air") or ()) == (path,):
            return

        # Keep cosmetic randomness independent of drops and combat rolls.
        rng = dungeon_audio_random.Random()
        sequence = []
        first = previous = None
        cycles = max(2, 24 // len(accents))
        for cycle in range(cycles):
            rng.shuffle(accents)
            if cycle == 0 and opening in accents:
                accents.remove(opening)
                accents.insert(0, opening)
            if accents[0] == previous:
                accents[0], accents[1] = accents[1], accents[0]
            if cycle == cycles - 1 and accents[-1] == first:
                accents[-1], accents[1] = accents[1], accents[-1]
            first = first or accents[0]
            previous = accents[-1]
            for cue in accents:
                gap = rng.uniform(3.0, 8.0) if sequence else rng.uniform(.8, 2.0)
                if not sequence and opening == cue:
                    gap = .25
                sequence.extend(("<silence {:.2f}>".format(gap), prefix + cue + ".ogg"))

        renpy.music.play(path, channel="dungeon_air", loop=True, fadein=.85, fadeout=.5, relative_volume=.29)
        renpy.music.play(sequence, channel="dungeon_details", loop=True, fadeout=.4, relative_volume=.34)
