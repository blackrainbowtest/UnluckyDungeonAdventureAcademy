# Вы можете расположить сценарий своей игры в этом файле.


# Вместо использования оператора image можете просто
# складывать все ваши файлы изображений в папку images.
# Например, сцену bg room можно вызвать файлом "bg room.png",
# а eileen happy — "eileen happy.webp", и тогда они появятся в игре.

# Игра начинается здесь:
label start:
    $ generated_equipment_save = True
    $ market_refresh_all()

    $ start_game_music(remember_start=True)

    show screen create_nyra_tutorial
    call screen create_nyra

    if _return == "confirmed":
        $ nyra_starting_strength = player["stats"]["atk"] + player["stats"]["vit"]
        jump day_01_start

    return
