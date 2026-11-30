# Вы можете расположить сценарий своей игры в этом файле.

# Определение персонажей игры.
define e = Character(_('Эйлин'), color="#c8ffc8")
define nyra = Character("player['name']", dynamic=True, show_is_nyra=True)

init 10 python:
    def restore_game_music_after_load():
        queued = renpy.music.get_loop(channel="music") or []
        if game_music_tracks and not any(renpy.loadable(track) for track in queued):
            renpy.music.play(game_music_tracks, channel="music", loop=True)

    config.after_load_callbacks.append(restore_game_music_after_load)

# Вместо использования оператора image можете просто
# складывать все ваши файлы изображений в папку images.
# Например, сцену bg room можно вызвать файлом "bg room.png",
# а eileen happy — "eileen happy.webp", и тогда они появятся в игре.

# Игра начинается здесь:
label start:

    if game_music_tracks:
        play music game_music_tracks loop

    call screen create_nyra

    if _return == "confirmed":
        jump day_01_start

    return


# Return point retained for saves made during the original introduction.
label _call_academy_intro:
    jump academy_courtyard
