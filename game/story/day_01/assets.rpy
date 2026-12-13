transform day01_partner_position:
    xcenter 1840
    yalign 1.0

init python:
    def day01_play_sound(path):
        if renpy.loadable(path):
            renpy.sound.play(path)

    def day01_background(filename, title, fallback=None, period=None):
        path = "images/locations/{}.png".format(filename)
        fallback_path = "images/locations/{}.png".format(fallback) if fallback else None
        return location_backdrop(path, title, period=period, fallback=fallback_path)

    def day01_sprite(character_id, emotion, name, png_files, mirror=None, fallback=None):
        path = "images/characters/" + character_id + "/sprites/"
        if mirror is None:
            mirror = character_id != "nyra"

        def asset_for(attribute):
            filename = character_id + "_" + attribute + ".png"
            if path + filename in png_files:
                return path + filename
            return next(
                (candidate for candidate in png_files
                 if candidate.startswith(path) and candidate.endswith("/" + filename)),
                None,
            )

        asset = asset_for(emotion) or asset_for("neutral")
        if asset:
            return Transform(
                asset,
                xysize=(960, 1020),
                fit="contain",
                yalign=1.0,
                xzoom=-1.0 if mirror else 1.0,
            )

        if fallback is not None:
            return fallback
        return Fixed(
            Text(name, size=44, color="#E9B2FF", align=(0.5, 0.35),
                 outlines=[(2, "#160D22", 0, 0)]),
            xysize=(500, 1020),
        )

init 1 python hide:
    # Include loose files and archives so the same lookup works in Android builds.
    png_files = [
        filename for filename in renpy.list_files()
        if filename.startswith("images/characters/") and filename.endswith(".png")
    ]

    for character_id, name, emotions in (
        ("nyra", "Найра", "annoyed awkward blushing confident confused curious deadpan embarrassed excited exhausted facepalm furious grateful happy laughing listening looking_left looking_right looking_up nervous neutral proud relieved serious shocked smile surprised teasing terrified thinking victory worried yawning"),
        ("director", "Директор", "amused curious deadpan explaining giving_key neutral reading serious strict warm_smile"),
        ("momo", "Момо", "affectionate awkward celebrating confident curious excited explaining follow_me giggling happy holding_cookie holding_phone laughing neutral offering_cookie pointing presenting proud showing_phone smile surprised teasing thinking very_happy waving worried"),
        ("unknown_student", "Незнакомка", "laughing neutral"),
        ("tv_presenter", "Телеведущий", "neutral"),
    ):
        for emotion in emotions.split():
            renpy.image(
                ("day01_" + character_id + "_sprite", emotion),
                day01_sprite(character_id, emotion, name, png_files),
            )

image day01_bg_academy_main_square = day01_background("academy_main_square", "Главная площадь академии", "academy_courtyard")
image day01_bg_academy_main_hall = day01_background("academy_main_hall", "Главный холл академии")
image day01_bg_academy_corridor = day01_background("academy_corridor", "Коридор академии")
image day01_bg_director_office = day01_background("director_office", "Кабинет директора")
image day01_bg_dormitory_path = day01_background("dormitory_path", "Дорога к общежитиям")
image day01_bg_dormitory_05_exterior = day01_background("dormitory_05_exterior", "Общежитие №5")
image day01_bg_dormitory_05_lobby = day01_background("dormitory_05_lobby", "Холл общежития №5")
image day01_bg_dormitory_05_corridor = day01_background("dormitory_05_corridor", "Жилой коридор общежития №5")
image day01_bg_dormitory_05_lounge = day01_background("dormitory_05_lounge", "Зона отдыха")
image day01_bg_dormitory_05_kitchen = day01_background("dormitory_05_kitchen", "Кухня")
image day01_bg_dormitory_05_bathroom = day01_background("dormitory_05_bathroom", "Душевые и туалеты")
image day01_bg_dormitory_05_laundry = day01_background("dormitory_05_laundry", "Прачечная")
image day01_bg_nyra_room_day = day01_background("nyra_room", "Комната Найры")
image day01_bg_nyra_room_evening = day01_background("nyra_room", "Комната Найры", period="evening")
image day01_bg_nyra_room_night = day01_background("nyra_room", "Комната Найры", period="night")
