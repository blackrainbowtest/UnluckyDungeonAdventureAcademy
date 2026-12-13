# Вы можете расположить сценарий своей игры в этом файле.

# Определение персонажей игры.
define e = Character(_('Эйлин'), color="#c8ffc8")
define nyra = Character("player['name']", dynamic=True, show_is_nyra=True)

default persistent.last_game_music_start = None

init 10 python:
    from renpy.rollback import UnfreezeException

    class ContinueWithGameMusic(Continue):
        def __call__(self):
            try:
                return super().__call__()
            except UnfreezeException:
                # A successful Continue resets the store, but keeps session data.
                renpy.session["continue_game_music"] = True
                raise

    def start_game_music(remember_start=False):
        if not game_music_tracks:
            return

        candidates = game_music_tracks
        if remember_start and len(game_music_tracks) > 1:
            candidates = [track for track in game_music_tracks
                          if track != persistent.last_game_music_start]

        first_track = renpy.random.choice(candidates)
        first = game_music_tracks.index(first_track)
        tracks = game_music_tracks[first:] + game_music_tracks[:first]
        renpy.music.play(tracks, channel="music", loop=True)

        if remember_start:
            persistent.last_game_music_start = first_track
            renpy.save_persistent()

    def restore_game_music_after_load():
        if renpy.session.pop("continue_game_music", False):
            start_game_music(remember_start=True)
            return

        queued = renpy.music.get_loop(channel="music") or ()
        if sorted(queued) != sorted(game_music_tracks):
            start_game_music()

    config.after_load_callbacks.append(restore_game_music_after_load)

# Вместо использования оператора image можете просто
# складывать все ваши файлы изображений в папку images.
# Например, сцену bg room можно вызвать файлом "bg room.png",
# а eileen happy — "eileen happy.webp", и тогда они появятся в игре.

# Игра начинается здесь:
label start:

    $ start_game_music(remember_start=True)

    show screen create_nyra_tutorial
    call screen create_nyra

    if _return == "confirmed":
        $ nyra_starting_strength = player["stats"]["atk"] + player["stats"]["vit"]
        jump day_01_start

    return


# Return point retained for saves made during the original introduction.
label _call_academy_intro:
    jump academy_courtyard
