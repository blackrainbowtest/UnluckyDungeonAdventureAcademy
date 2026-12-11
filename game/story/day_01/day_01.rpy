default player_contacts = {}
default day_01_completed = False

define day01_unknown_student = Character("Незнакомка", image="unknown_student")
define day01_director = Character("Директор", image="director")
define day01_momo = Character("Момо", image="momo")
define day01_tv_presenter = Character("Телеведущий", image="tv_presenter")
define day01_commercial = Character("Реклама")
define day01_momo_message = Character("Момо (сообщение)", kind=day01_momo)

init python:
    def day01_register_at_academy():
        player["academy_registered"] = True
        player["dormitory"] = 5
        if not inventory_has("academy_key"):
            inventory_add("academy_key")
        if "dormitory_5" not in world_state["unlocked_locations"]:
            world_state["unlocked_locations"].append("dormitory_5")

    def day01_add_momo_contact():
        player_contacts.setdefault("momo", {
            "name": "Момо",
            "residence": "Общежитие №5",
            "status": "подруга",
            "friendship": 40,
            "description": "Очень дружелюбная и общительная девушка. Первая подруга Найры в академии.",
        })

label day_01_start:
    show screen hud(story_mode=True)
    jump day_01_arrival

label day_01_end:
    $ exit_scene_sprites()
    window hide
    hide screen hud
    scene black
    with Fade(1.0, 0.25, 0.0)

    $ day_01_completed = True
    $ calendar_sleep_until(2, 1)
    jump day_02_morning

# Kept as a return point for saves already in the old free-roaming morning.
label day_01_morning:
    scene day01_bg_nyra_room_day
    with dissolve

    call screen hud(location_title=_("Комната Найры"))
    jump day_01_morning
