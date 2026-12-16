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

define location_period_suffixes = {
    "morning": ("_morning", "_day"),
    "day": ("_noon", "_day"),
    "evening": ("_evening",),
    "night": ("_night",),
}

init python:
    def location_background_file(path, period):
        stem, extension = path.rsplit(".", 1)
        suffixes = location_period_suffixes[period] + ("", "_day", "_noon", "_morning", "_evening", "_night")
        for suffix in dict.fromkeys(suffixes):
            candidate = "{}{}.{}".format(stem, suffix, extension)
            if renpy.loadable(candidate):
                return candidate
        return None

    def _location_backdrop_frame(st, at, path, title, period, fallback):
        if period is None:
            period = getattr(renpy.store, "game_calendar", {}).get("time_of_day", "morning")

        selected = location_background_file(path, period)
        if selected is None and fallback:
            selected = location_background_file(fallback, period)
        if selected:
            return selected, None

        status = renpy.translate_string(_("Фон локации пока в разработке."))
        return Fixed(
            Solid("#21152B"),
            Text(renpy.translate_string(title) + "\n\n" + status,
                 align=(0.5, 0.5), text_align=0.5, size=48, color="#FFF1C1"),
        ), None

    def location_backdrop(path, title, period=None, fallback=None):
        return Transform(
            DynamicDisplayable(_location_backdrop_frame, path, title, period, fallback),
            xysize=(config.screen_width, config.screen_height),
        )

label academy_courtyard:
    $ exit_scene_sprites()

    scene expression location_backdrop(location_database["academy_courtyard"]["background"], location_database["academy_courtyard"]["name"])

    window hide
    call screen hud(location_title=location_database["academy_courtyard"]["name"])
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
    scene expression location_backdrop(location_database["academy_courtyard"]["background"], location_database["academy_courtyard"]["name"])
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
    $ location_id = world_state["current_location"]
    $ quest_visit(location_id)
    $ destination = location_database[location_id]
    $ location_background = destination.get("background", "images/locations/{}.png".format(location_id))
    $ location_title = destination["name"]

    if location_id == "dormitory_5" and player.get("room_access"):
        $ location_background = "images/locations/nyra_room.png"
        $ location_title = _("Комната Найры")

    $ exit_scene_sprites()
    scene expression location_backdrop(location_background, location_title, fallback=destination.get("fallback_background"))

    if renpy.get_screen("academy_time_cover"):
        hide screen academy_time_cover
        $ renpy.transition(Dissolve(0.45))

    if momo_morning_stage:
        $ morning_arrival = momo_morning_arrival(location_id)
        if morning_arrival:
            jump expression morning_arrival
        window hide
        call screen hud(location_title=location_title)
        return

    if location_id == "academy_classroom" and day_02_short_break_pending():
        jump day_02_short_break
    if day_02_lunch_bell_pending():
        call day_02_lunch_bell from academy_after_day_02_lunch_bell

    $ alive_scene = alive_pick_event(location_id)
    if alive_scene:
        call expression alive_scene from academy_after_alive_event

    window hide
    call screen hud(location_title=location_title)
    return
