# Chapter I audio. Story and cutscene owners call these at script boundaries.
default bus_title_heard = False

init python:
    renpy.music.register_channel("bus_title", mixer="sfx", loop=False)

    def bus_title_chime():
        global bus_title_heard
        if bus_title_heard:
            return
        # Consume a skipped entrance too, before any interaction or save.
        bus_title_heard = True
        if not renpy.is_skipping():
            renpy.music.play("audio/last_bus/distant_bus.ogg", channel="bus_title",
                             loop=False, relative_volume=.58)

    def bus_title_end():
        renpy.music.stop(channel="bus_title", fadeout=0)

    # Finite wind gusts never loop. Nailed to a different channel from the roof.
    renpy.music.register_channel("bus_scene", mixer="sfx", loop=False)
    renpy.music.register_channel("bus_air", mixer="sfx", loop=False)
    bus_cue_levels = dict(branches=.56, ritual=.48, reply=.62, roof=.56, wind=.43,
                          brakes=.56, shelter=.52, depot=.54, nine=.54, vault=.58)

    def bus_cue(event):
        volume = bus_cue_levels[event]
        channel = "bus_air" if event in ("wind", "ritual", "vault") else "bus_scene"
        if not renpy.is_skipping():
            renpy.music.play("audio/last_bus/" + event + ".ogg", channel=channel,
                             loop=False, fadeout=.08, relative_volume=volume)

    def bus_scene_end():
        bus_title_end()
        for channel in ("bus_scene", "bus_air"):
            renpy.music.stop(channel=channel, fadeout=.18)

default bus_score_name = None
default bus_score_location = None
default bus_score_battle = False
default bus_resume_tracks = ()

init 20 python:
    bus_scores = ("alarm", "chase", "crash", "vishap", "flight", "farewell", "collapse")

    def bus_play_score(fade):
        if bus_score_name == "silence":
            renpy.music.stop(channel="music", fadeout=fade)
        else:
            path = "audio/last_bus/" + bus_score_name + ".ogg"
            renpy.music.play(path, channel="music", loop=True, fadeout=fade,
                             fadein=fade, relative_volume=.65, if_changed=True)

    def bus_score(name):
        global bus_score_name, bus_score_location, bus_score_battle, bus_resume_tracks
        if name not in bus_scores and name != "silence":
            raise ValueError("Unknown chapter score: " + str(name))
        if bus_score_name is None:
            bus_resume_tracks = tuple(renpy.music.get_loop(channel="music") or game_music_tracks)
        previous = bus_score_name
        bus_score_name = name
        bus_score_location = world_state.get("current_location")
        bus_score_battle = squad_battle is not None
        if previous != name:
            bus_play_score(.4 if name == "silence" else .8)

    def bus_audio_end():
        global bus_score_name, bus_score_location, bus_score_battle, bus_resume_tracks
        bus_scene_end()
        if bus_score_name is not None:
            tracks = list(bus_resume_tracks or game_music_tracks)
            if tracks:
                renpy.music.play(tracks, channel="music", loop=True, fadeout=.55, fadein=.8)
            else:
                renpy.music.stop(channel="music", fadeout=.55)
        bus_score_name = bus_score_location = None
        bus_score_battle = False
        bus_resume_tracks = ()

    # The base game restores its playlist at init priority 10 on load.
    def bus_restore_score():
        for channel in ("bus_title", "bus_scene", "bus_air"):
            renpy.music.stop(channel=channel, fadeout=0)
        if bus_score_name is not None:
            bus_play_score(.12)

    config.after_load_callbacks.append(bus_restore_score)

    def bus_check_context():
        global bus_score_battle
        if bus_score_name is None or renpy.context_nesting_level():
            return
        if world_state.get("current_location") != bus_score_location or (
                bus_score_battle and squad_battle is None):
            bus_audio_end()
        elif squad_battle is not None and not bus_score_battle:
            bus_scene_end()
            bus_score_battle = True

    config.start_interact_callbacks.append(bus_check_context)
