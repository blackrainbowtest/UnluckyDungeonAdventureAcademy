transform day01_partner_position:
    xcenter 1840
    yalign 1.0

init 1 python hide:
    # Include loose files and archives so the same lookup works in Android builds.
    sprite_files = [
        filename for filename in renpy.list_files()
        if filename.startswith("images/characters/") and filename.endswith((".png", ".webp"))
    ]

    for character_id, name, emotions in (
        ("nyra", nyra_name, "annoyed awkward blushing confident confused curious deadpan embarrassed excited exhausted facepalm furious grateful happy laughing listening looking_left looking_right looking_up nervous neutral proud relieved serious shocked smile surprised teasing terrified thinking victory worried yawning"),
        ("director", director_name, "amused curious deadpan explaining giving_key neutral reading serious strict warm_smile"),
        ("momo", momo_name, "affectionate awkward celebrating confident curious excited explaining follow_me giggling happy holding_cookie holding_phone laughing neutral offering_cookie pointing presenting proud showing_compass showing_phone smile surprised teasing thinking very_happy waving worried"),
        ("unknown_student", unknown_student_name, "laughing neutral"),
        ("tv_presenter", tv_presenter_name, "neutral"),
    ):
        for emotion in emotions.split():
            renpy.image(
                ("day01_" + character_id + "_sprite", emotion),
                day01_sprite(character_id, emotion, name, sprite_files),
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
