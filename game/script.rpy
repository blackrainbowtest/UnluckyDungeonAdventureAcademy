# Вы можете расположить сценарий своей игры в этом файле.

# Определение персонажей игры.
define e = Character(_('Эйлин'), color="#c8ffc8")
define nyra = Character("player['name']", dynamic=True, show_is_nyra=True)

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
