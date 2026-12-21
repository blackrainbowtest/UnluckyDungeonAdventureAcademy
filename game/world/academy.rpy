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

define aurelia_cafeteria_seated_art = "images/characters/aurelia/sprites/aurelia_cafeteria_seated.png"

define location_period_suffixes = {
    "morning": ("_morning", "_day"),
    "day": ("_noon", "_day"),
    "evening": ("_evening",),
    "night": ("_night",),
}

init python:
    def location_background_file(path, period):
        stem, extension = path.rsplit(".", 1)
        extensions = (extension,)
        if extension in ("png", "webp"):
            extensions = (extension, "png" if extension == "webp" else "webp")
        suffixes = location_period_suffixes[period] + ("", "_day", "_noon", "_morning", "_evening", "_night")
        for suffix in dict.fromkeys(suffixes):
            for candidate_extension in extensions:
                candidate = "{}{}.{}".format(stem, suffix, candidate_extension)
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


image nyra neutral = "images/characters/nyra/sprites/Basic/nyra_neutral.webp"
image nyra curious = "images/characters/nyra/sprites/Basic/nyra_curious.webp"
image nyra excited = "images/characters/nyra/sprites/Positive/nyra_excited.webp"
image nyra confident = "images/characters/nyra/sprites/Positive/nyra_confident.webp"
image nyra thinking = "images/characters/nyra/sprites/Basic/nyra_thinking.webp"
image nyra waiting = "images/characters/nyra/sprites/Basic/nyra_waiting.webp"
image nyra confused = "images/characters/nyra/sprites/Basic/nyra_confused.webp"

transform nyra_courtyard_position:
    xanchor 0.5
    yalign 1.0
    xpos 710

transform nyra_enter_courtyard:
    nyra_courtyard_position
    xpos -665
    easeout 1.25 xpos 710


label academy_location:
    $ location_id = world_state["current_location"]
    if location_id == "main_gate":
        $ guild_gate_tutorial = False
    $ quest_visit(location_id)
    $ destination = location_database[location_id]
    $ location_background = destination.get("background", "images/locations/{}.webp".format(location_id))
    $ location_title = destination["name"]

    if location_id == "dormitory_5" and player.get("room_access"):
        $ location_background = "images/locations/nyra_room.webp"
        $ location_title = _("Комната Найры")

    $ exit_scene_sprites()
    scene expression location_backdrop(location_background, location_title, fallback=destination.get("fallback_background"))

    if location_id == "academy_guild":
        show expression guild_passer() as guild_hall_passer

    if location_id == "dining_hall" and academy_aurelia_at_table() and renpy.loadable(aurelia_cafeteria_seated_art):
        show expression Transform(aurelia_cafeteria_seated_art, xysize=(config.screen_width, config.screen_height)) as aurelia_seated

    if renpy.get_screen("academy_time_cover"):
        hide screen academy_time_cover
        $ renpy.transition(Dissolve(0.45))

    jump academy_location_story_events

label academy_location_hud:
    window hide
    call screen hud(location_title=location_title)
    return
