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
        renpy.music.stop(channel="bus_title", fadeout=.12)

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
