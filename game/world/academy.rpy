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
        extensions = (extension,)
        if extension in ("png", "webp"):
            extensions = (extension, "png" if extension == "webp" else "webp")
        suffixes = location_period_suffixes[period] + ("",)
        for suffix in dict.fromkeys(suffixes):
            for candidate_extension in extensions:
                candidate = "{}{}.{}".format(stem, suffix, candidate_extension)
                if renpy.loadable(candidate):
                    return candidate
        # Keep directional artwork and older saves usable when corridors share one view.
        if stem.startswith("images/locations/dungeons/"):
            theme, _, exits = stem.rsplit("/", 1)[1].partition("_")
            if theme in ("plain", "lava", "crystal", "acid") and exits in (
                    "left", "right", "left_right", "forward_left", "forward_right", "forward_left_right"):
                return location_background_file("images/locations/dungeons/{}_forward.webp".format(theme), period)
        return None

    def _location_backdrop_frame(st, at, path, title, period, fallback):
        if period is None:
            period = getattr(renpy.store, "game_calendar", {}).get("time_of_day", "morning")

        selected = location_background_file(path, period)
        return selected or missing_art, None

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


transform nyra_courtyard_position:
    xanchor 0.5
    yalign 1.0
    xpos 710

transform nyra_enter_courtyard:
    nyra_courtyard_position
    xpos -665
    easeout 1.25 xpos 710


default liriel_farewell_pending = False

label academy_location:
    if liriel_farewell_pending and world_state["current_location"] != "academy_guild":
        $ liriel_farewell_pending = False
        show liriel greeting at partner_position
        window auto
        liriel "Минуточку, Найра! Ты уже домой?"
        nyra "А что, я опять забыла где-то расписаться?"
        liriel "Нет, всё в порядке. Просто хотела сказать тебе спасибо. В отчёте для этого нет графы."
        if quest_completed(guild_herb_order) and not web_stage:
            jump web_invitation
        hide liriel
    if world_state["current_location"] == "academy_alchemy" and morvel_lab_closed():
        $ world_state["current_location"] = "academy_workshop_hall"
    $ location_id = world_state["current_location"]
    $ room_soundscape(location_id)
    $ workshop_room({"academy_forge": "forge", "academy_alchemy": "alchemy"}.get(location_id))
    $ poke_enter("academy",location_id)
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

    if location_id == "main_gate":
        show expression Transform("images/characters/academy_guards/sprites/guard_left.webp", xysize=(560, 690), fit="contain", xanchor=0.5, yanchor=1.0, xpos=0.31, ypos=0.81) as gate_guard_left
        show expression Transform("images/characters/academy_guards/sprites/guard_right.webp", xysize=(560, 690), fit="contain", xanchor=0.5, yanchor=1.0, xpos=0.69, ypos=0.81) as gate_guard_right
    if location_id == "director_office":
        show director neutral at partner_position
        if bus_ready() and bus_day==5:
            jump last_bus
        if bus_day == 5 and web_stage == "done" and calendar_elapsed_days() < bus_due:
            if not director_waiting(bus_id()):
                $ bus_flags["director_return"] = bus_due
                academy_director "Найра, загляни завтра с утра. Сегодня ты свободна." id director_wait_free
                nyra "Целый вечер мой? Надо успеть уйти, пока вы не передумали!" id director_wait_nyra
            else:
                academy_director "Завтра, Найра. А сейчас иди отдыхай." id director_wait_again
        else:
            academy_director "Найра, я сейчас занята. Пожалуйста, не мешай мне."
    elif location_id == "academy_alchemy":
        show morvel neutral at partner_position
        if practice_pending("health_potion"):
            call practice_workshop_intro("health_potion") from brew_welcome
        if morvel_spill_day is not None and calendar_elapsed_days() > morvel_spill_day and not morvel_apologized:
            call morvel_apology from morvel_apology_on_return
    elif location_id == "academy_forge":
        show ironclad neutral at partner_position
        if practice_pending("gear_iron_sword"):
            call practice_workshop_intro("gear_iron_sword") from blade_welcome

    if location_id == "dining_hall" and academy_aurelia_at_table():
        show expression Transform(game_art(character_sprite_path("aurelia", "cafeteria_seated")), xysize=(config.screen_width, config.screen_height)) as aurelia_seated

    if renpy.get_screen("academy_time_cover"):
        hide screen academy_time_cover
        $ renpy.transition(Dissolve(0.45))

    jump academy_location_story_events

label academy_location_hud:
    if world_state["current_location"] == "academy_hall" and not momo_morning_stage and squad_editable():
        if "monsters" in academy_completed_subjects and not quest_current("practice_blade"):
            call practice_blade_offer from hall_blade_loan
        elif "alchemy" in academy_completed_subjects and not quest_current("practice_brew"):
            call practice_brew_offer from hall_brew_loan
    if world_state["current_location"] == "academy_hall" and rescue_due:
        call rescue_reunion from academy_rescue_return
    $ companion_day_off()
    if campus_pending and world_state["current_location"] == "academy_hall" and calendar_elapsed_days() >= campus_pending[1] and not momo_morning_stage and squad_editable():
        $ companion_last_visit = calendar_elapsed_days()
        call campus_visit("payoff",campus_pending[0]) from campus_promised_visit
    $ trail_notice = trail_encounter(world_state["current_location"])
    if trail_notice:
        call shelter_trail_meeting from academy_shelter_meeting
    $ companion_notice = companion_encounter(world_state["current_location"])
    if companion_notice:
        call companion_visit(companion_notice) from academy_after_companion_visit
    $ poke_enter("academy",world_state["current_location"])
    python:
        for poke_tag in ("director","ironclad","morvel","aurelia_seated"):
            if renpy.showing(poke_tag) and not poke_visible("aurelia" if poke_tag=="aurelia_seated" else poke_tag):
                renpy.hide(poke_tag)
    window hide
    call screen hud(location_title=location_title)
    return

translate english director_wait_free:
    academy_director "Come by tomorrow morning, Nyra. You've got the rest of the day off."

translate english director_wait_nyra:
    nyra "A whole evening to myself? I'd better get out of here before you change your mind!"

translate english director_wait_again:
    academy_director "Tomorrow, Nyra. Go get some rest."

translate english strings:
    old "Свободное время до завтра. Утром зайди к директору."
    new "You're free until tomorrow. Visit the director in the morning."
    old "Хитин и кожа из сторожки, шёлк из ложбины. В кузне из них и перчаток с накладками можно сделать перчатки охотника."
    new "Chitin and leather from the watchpost, silk from the hollow. Use them at the forge to turn padded gloves into hunter's gloves."
