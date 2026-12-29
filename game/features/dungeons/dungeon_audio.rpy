# The first layer loops continuously. The other four alternate over it.
define dungeon_sound_layers = {
    "cave": ("wind", "drops", "stones", "stream", "bats"),
    "toxic": ("hiss", "acid", "sludge", "vent", "fumes"),
    "lava": ("magma", "burst", "crust", "ember", "tremor"),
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

    def dungeon_ambience(zone=None):
        if zone is None:
            for channel in ("dungeon_air", "dungeon_details"):
                renpy.music.stop(channel=channel, fadeout=.65)
            return

        prefix = "audio/dungeons/" + zone + "_"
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
        for cycle in range(5):
            rng.shuffle(accents)
            if accents[0] == previous:
                accents[0], accents[1] = accents[1], accents[0]
            if cycle == 4 and accents[-1] == first:
                accents[-1], accents[1] = accents[1], accents[-1]
            first = first or accents[0]
            previous = accents[-1]
            for cue in accents:
                gap = rng.uniform(3.0, 8.0) if sequence else rng.uniform(.8, 2.0)
                sequence.extend(("<silence {:.2f}>".format(gap), prefix + cue + ".ogg"))

        renpy.music.play(path, channel="dungeon_air", loop=True, fadein=.85, fadeout=.5, relative_volume=.29)
        renpy.music.play(sequence, channel="dungeon_details", loop=True, fadeout=.4, relative_volume=.34)
