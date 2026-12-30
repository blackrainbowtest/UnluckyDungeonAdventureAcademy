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
