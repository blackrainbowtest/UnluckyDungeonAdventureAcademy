# Quiet location accents use gaps instead of repeating a short effect continuously.
define campus_accents = {
    "hall": ("hall_steps", "break_time", "bell", "hall_door"),
    "dorm": ("clock", "hall_door"),
    "library": ("quill", "paper", "audio/places/book.ogg"),
    "dining_hall": ("dishes", "forks", "tray", "audio/sfx/ud_cook.ogg"),
    "academy_classroom": ("chalk", "chair", "notebook"),
    "training_grounds": ("practice", "dummy", "arrow"),
    "academy_guild": ("coins", "forms", "stamp", "board"),
    "day": ("sparrow", "finch", "breeze", "leaves"),
    "night": ("crickets", "owl", "nightwind"),
    "shop": ("boxes", "shelf"),
}

init python:
    renpy.music.register_channel("campus_fx", mixer="sfx", loop=True)
    renpy.music.register_channel("store_fx", mixer="sfx", loop=True)

    def campus_audio(location=None, channel="campus_fx"):
        zone = location or ""
        if zone in ("academy_courtyard", "main_gate"):
            zone = "night" if game_calendar["time_of_day"] == "night" else "day"
        elif zone in ("academy_hall", "academy_left_wing", "academy_right_wing", "academy_workshop_hall"):
            zone = "hall"
        elif zone.startswith("dormitory_"):
            zone = "dorm"
        elif zone == "quest_board":
            zone = "academy_guild"
        elif zone == "gym":
            zone = "training_grounds"
        clips = []
        for key in campus_accents.get(zone, ()):
            path = key if "/" in key else "audio/cues/" + key + ".ogg"
            if renpy.loadable(path):
                clips.append(path)
        if not clips:
            renpy.music.stop(channel=channel, fadeout=.5)
            return
        playing = renpy.music.get_loop(channel=channel) or ()
        if playing and set(clips) == set(p for p in playing if not p.startswith("<silence")):
            return
        rng = cue_random.Random()
        playlist = []
        for cycle in range(4):
            rng.shuffle(clips)
            if playlist and len(clips)>1 and clips[0] == playlist[-1]:
                clips.reverse()
            for path in clips:
                gap = rng.uniform(7.,16.) if playlist else rng.uniform(1.,3.)
                playlist.extend(("<silence %.2f>" % gap, path))
        renpy.music.play(playlist, channel=channel, loop=True, fadeout=.5, relative_volume=.24)

    def shop_audio(opened):
        if opened:
            action_cue("shop_bell", volume=.45)
        campus_audio("shop" if opened else None, "store_fx")
