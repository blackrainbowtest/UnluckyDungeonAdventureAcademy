define academy_daily_lesson_xp = 20

init python:
    def academy_register_student():
        player["academy_registered"] = True
        player["dormitory"] = 5
        if not inventory_has("academy_key"):
            inventory_add("academy_key")
        academy_unlock_location("dormitory_5")

    def academy_grant_room_access():
        player["room_access"] = True

    def training_open_practice():
        academy_unlock_location("training_grounds")
