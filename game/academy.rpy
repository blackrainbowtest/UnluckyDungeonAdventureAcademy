#   ____  ____  _     ___ _____ ____  _   _    _    ____  ____    ____ _____ _   _ ____ ___ ___
#  / ___||  _ \| |   |_ _|_   _/ ___|| | | |  / \  |  _ \|  _ \  / ___|_   _| | | |  _ \_ _/ _ \
#  \___ \| |_) | |    | |  | | \___ \| |_| | / _ \ | |_) | | | | \___ \ | | | | | | | | | | | | |
#   ___) |  __/| |___ | |  | |  ___) |  _  |/ ___ \|  _ <| |_| |  ___) || | | |_| | |_| | | |_| |
#  |____/|_|   |_____|___| |_| |____/|_| |_/_/   \_\_| \_\____/  |____/ |_|  \___/|____/___\___/

# /* ******************************************************************************************************** */
# /*                                                                                                          */
# /*   File: C:\renpy\games\UnluckyDungeonAdventureAcademy\game\academy.rpy                                   */
# /*                                                        /\_/\                                             */
# /*                                                       ( •.• )                                            */
# /*   By: unluckydungeonadventure.gmail.com                > ^ <                                             */
# /*                                                                                                          */
# /*   Created: 2026/11/27 01:19:24 by UDA                                                                    */
# /*   Updated: 2026/11/27 01:19:24 by UDA                                                                    */
# /*                                                                                                          */
# /* ******************************************************************************************************** */


# game/academy.rpy

label academy_courtyard:
    $ exit_scene_sprites()

    scene expression Image("images/locations/academy_courtyard.png")

    window hide
    call screen hud
    return


image nyra neutral = "images/characters/nyra/sprites/basic/nyra_neutral.png"
image nyra curious = "images/characters/nyra/sprites/basic/nyra_curious.png"
image nyra excited = "images/characters/nyra/sprites/positive/nyra_excited.png"
image nyra confident = "images/characters/nyra/sprites/positive/nyra_confident.png"
image nyra thinking = "images/characters/nyra/sprites/basic/nyra_thinking.png"
image nyra waiting = "images/characters/nyra/sprites/basic/nyra_waiting.png"
image nyra confused = "images/characters/nyra/sprites/basic/nyra_confused.png"

transform nyra_courtyard_position:
    xanchor 0.5
    yalign 1.0
    xpos 710

transform nyra_enter_courtyard:
    nyra_courtyard_position
    xpos -665
    easeout 1.25 xpos 710


label academy_intro:
    $ exit_scene_sprites()
    scene expression Image(location_database["academy_courtyard"]["background"])
    window hide

    with None
    show nyra neutral at nyra_enter_courtyard
    $ renpy.pause(1.25, hard=True)

    show nyra neutral at nyra_courtyard_position
    nyra "Ну вот... наконец-то добралась."

    show nyra curious
    nyra "Значит, это и есть знаменитая Академия приключений?"

    show nyra excited
    nyra "Ого... А она гораздо больше, чем я представляла!"

    show nyra confident
    nyra "Хм! Для профессиональной ассасинки найти нужное здание — пустяковое дело."

    show nyra thinking
    nyra "Так... учебный корпус должен быть где-то..."

    show nyra waiting
    nyra "..."
    nyra "Кажется, я заблудилась."

    show nyra confused
    nyra "И это спустя две минуты после прибытия?!"

    return


label academy_location:
    $ destination = location_database[world_state["current_location"]]
    $ location_background = destination.get("background")

    $ exit_scene_sprites()
    if world_state["current_location"] == "dormitory_5" and player.get("room_access"):
        if game_calendar["time_of_day"] == "night":
            scene day01_bg_nyra_room_night
        elif game_calendar["time_of_day"] == "evening":
            scene day01_bg_nyra_room_evening
        else:
            scene day01_bg_nyra_room_day
    elif location_background and renpy.loadable(location_background):
        scene expression Image(location_background)
    else:
        scene expression Solid("#21152B")
        $ location_title = renpy.translate_string(destination["name"])
        show expression Text(
            location_title + "\n\n" + _("Фон локации пока в разработке."),
            text_align=0.5, size=48, color="#FFF1C1"
        ) as location_placeholder at truecenter

    window hide
    call screen hud
    return
