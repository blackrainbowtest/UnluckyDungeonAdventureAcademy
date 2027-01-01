#   ____  ____  _     ___ _____ ____  _   _    _    ____  ____    ____ _____ _   _ ____ ___ ___  
#  / ___||  _ \| |   |_ _|_   _/ ___|| | | |  / \  |  _ \|  _ \  / ___|_   _| | | |  _ \_ _/ _ \ 
#  \___ \| |_) | |    | |  | | \___ \| |_| | / _ \ | |_) | | | | \___ \ | | | | | | | | | | | | |
#   ___) |  __/| |___ | |  | |  ___) |  _  |/ ___ \|  _ <| |_| |  ___) || | | |_| | |_| | | |_| |
#  |____/|_|   |_____|___| |_| |____/|_| |_/_/   \_\_| \_\____/  |____/ |_|  \___/|____/___\___/ 

# /* ******************************************************************************************************** */
# /*                                                                                                          */
# /*   File: C:\renpy\games\UnluckyDungeonAdventureAcademy\game\data\data\locations.rpy                       */
# /*                                                        /\_/\                                             */
# /*                                                       ( •.• )                                            */
# /*   By: unluckydungeonadventure.gmail.com                > ^ <                                             */
# /*                                                                                                          */
# /*   Created: 2026/11/29 14:11:20 by UDA                                                                    */
# /*   Updated: 2026/11/29 14:11:20 by UDA                                                                    */
# /*                                                                                                          */
# /* ******************************************************************************************************** */


default world_state = {
    "current_location": "academy_courtyard",
    "unlocked_locations": ["main_gate", "academy_courtyard", "academy_hall"],
}

define dormitory_5_shared_rooms = {
    "dormitory_5_lounge": {
        "name": _("Комната отдыха"),
        "background": "images/locations/dormitory_05_lounge.webp",
    },
    "dormitory_5_kitchen": {
        "name": _("Общая кухня"),
        "background": "images/locations/dormitory_05_kitchen.webp",
    },
    "dormitory_5_bathroom": {
        "name": _("Душевые и туалеты"),
        "background": "images/locations/dormitory_05_bathroom.webp",
    },
    "dormitory_5_laundry": {
        "name": _("Прачечная"),
        "background": "images/locations/dormitory_05_laundry.webp",
    },
}

define academy_building_links = {
    "academy_courtyard": ((_("В главный корпус"), "academy_hall"),),
    "academy_hall": (
        (_("Левый корпус"), "academy_left_wing"),
        (_("Правый корпус"), "academy_right_wing"),
        (_("Лазарет"), None, "academy_to_infirmary"),
        (_("Лестница на второй этаж (закрыто)"), None, "academy_to_second_floor"),
        (_("Спуститься в холл мастерских"), "academy_workshop_hall"),
        (_("Выйти на площадь академии"), "academy_courtyard"),
    ),
    "academy_left_wing": (
        (_("Класс"), "academy_classroom"),
        (_("Раздевалка"), "changing_room"),
        (_("Столовая"), "dining_hall"),
        (_("В главный коридор"), "academy_hall"),
    ),
    "academy_right_wing": (
        (_("Кабинет директора"), "director_office"),
        (_("Учительская"), "staff_room"),
        (_("Спортзал"), "gym"),
        (_("Душевая"), "school_shower"),
        (_("В главный коридор"), "academy_hall"),
    ),
    "director_office": ((_("В правый корпус"), "academy_right_wing"),),
    "gym": ((_("В правый корпус"), "academy_right_wing"),),
    "school_shower": ((_("В правый корпус"), "academy_right_wing"),),
    "academy_classroom": ((_("В левый корпус"), "academy_left_wing"),),
    "academy_guild": ((_("В главный коридор"), "academy_hall"),),
    "bus_stop": ((_("Вернуться к главным воротам"), "main_gate"),),
    "beginner_forest": ((_("Автобус обратно к академии"), "bus_stop"),),
    "quest_board": ((_("В главный коридор"), "academy_hall"),),
    "dining_hall": ((_("Выйти"), "academy_left_wing"),),
    "academy_workshop_hall": ((_("В кузню"), "academy_forge"), (_("В алхимическую комнату"), "academy_alchemy"),
                              (_("Подняться в главный корпус"), "academy_hall")),
    "academy_forge": ((_("В холл мастерских"), "academy_workshop_hall"),),
    "academy_alchemy": ((_("В холл мастерских"), "academy_workshop_hall"),),
}

define academy_courtyard_destinations = (
    "main_gate", "academy_garden",
    "dormitory_1", "dormitory_2", "dormitory_3", "dormitory_4", "dormitory_5",
    "library", "greenhouse", "training_grounds",
    "bathhouse_spa", "observatory", "harbor", "beach",
)

define academy_lesson_unlocks = {
    "dining_hall": "orientation",
    "quest_board": "monsters",
}

init python:
    def academy_unlock_location(location_id):
        unlocked = world_state["unlocked_locations"]
        if location_id not in unlocked:
            unlocked.append(location_id)

    def academy_location_available(location_id):
        if location_id in ("greenhouse", "observatory") and "garden" in bus_flags:
            return location_id != bus_damaged_room() or quest_completed("bus_repair")
        if location_id == "bus_stop":
            return guild_gate_open() and inventory_has("guild_exit_permit") and not forest_map_blocked()
        if location_id == "library" and quest_status("academy_library_dust") in ("accepted", "progress", "ready"):
            return True
        if location_id in world_state["unlocked_locations"]:
            return True
        return academy_lesson_unlocks.get(location_id) in academy_completed_subjects

    def academy_travel_options(location):
        options = []

        def add(button_id, title, destination, enabled=True, direction="enter"):
            options.append((button_id, title, destination, enabled, direction))

        if location == "dormitory_5":
            add("room_door", _("Выйти в коридор"), "dormitory_5_corridor", direction="exit")
            if player.get("room_access") and game_calendar["time_of_day"] == "morning" and "training_grounds" not in world_state["unlocked_locations"]:
                add("room_to_class", _("В главный корпус"), "academy_hall")
        elif location == "dormitory_5_corridor":
            add("corridor_nyra_room", _("Комната Найры"), "dormitory_5", bool(player.get("room_access")))
            for room_id, room in dormitory_5_shared_rooms.items():
                add("corridor_" + room_id, room["name"], room_id)
            add("corridor_courtyard", _("Выйти на площадь академии"), "academy_courtyard", direction="exit")
        elif location in dormitory_5_shared_rooms:
            add("shared_room_to_corridor", _("Выйти в коридор"), "dormitory_5_corridor", direction="exit")

        if location == "academy_hall":
            add("academy_to_academy_guild", _("В гильдию экспедиций"), "academy_guild", enabled=guild_registered)

        for link in academy_building_links.get(location, ()):
            title, destination = link[:2]
            enabled = destination is not None and (destination not in academy_lesson_unlocks or academy_location_available(destination))
            if destination == "academy_alchemy" and morvel_lab_closed():
                enabled = False
                title = _("Алхимия · до завтра закрыто")
            if location == "beginner_forest" and destination == "bus_stop":
                enabled = beginner_forest_can_return()
            direction = "exit" if destination == "academy_courtyard" or (destination == "academy_hall" and location != "academy_courtyard") else "enter"
            if location == "academy_hall" and destination == "academy_left_wing":
                direction = "left"
            button_id = link[2] if len(link) > 2 else ("academy_to_" + destination if destination else None)
            add(button_id, title, destination, enabled, direction)

        if location=="academy_courtyard" and not momo_morning_stage:
            for route in academy_courtyard_destinations:
                if academy_location_available(route):
                    row = location_database[route]
                    add("academy_route_"+route,row["name"],row.get("map_destination",route))

        if academy_courtyard_return_available(location):
            add("academy_route_return", _("Выйти на площадь академии"), "academy_courtyard", direction="exit")
        if (guild_registered and not momo_morning_stage and not guild_gate_tutorial
                and not academy_first_school_day() and squad_battle is None
                and training_run is None and starter_cave_run is None
                and location in ("academy_left_wing", "academy_right_wing", "academy_workshop_hall",
                                 "academy_classroom", "dining_hall", "changing_room", "staff_room",
                                 "dormitory_5", "director_office", "academy_alchemy")
                and not any(route[2] == "academy_courtyard" for route in options)):
            add("teleport_courtyard", _("Телепорт на площадь"), "academy_courtyard", direction="forward")
        return options

    def academy_courtyard_return_available(location_id):
        return (
            location_id != "dining_hall" and location_id in academy_courtyard_destinations
            and location_database[location_id].get("map_destination", location_id) == location_id
        )

define location_database = {
    "main_gate": {
        "name": _("Главные ворота"),
    },
    "academy_courtyard": {
        "name": _("Площадь академии"),
        "background": "images/locations/academy_courtyard.webp",
        "connections": ["academy_hall", *academy_courtyard_destinations],
        "fast_travel_allowed": True,
        "danger_level": 0,
        "encounter_chance": 0.0,
    },
    "academy_hall": {
        "name": _("Главный корпус академии"),
        "background": "images/locations/academy_main_hall.webp",
    },
    "academy_guild": {
        "name": _("Гильдия экспедиций"),
        "background": "images/locations/academy_guild.webp",
        "fallback_background": "images/locations/academy_main_hall.webp",
    },
    "beginner_forest": {
        "name": _("Лес новичков"),
        "background": "images/locations/beginner_forest.webp",
        "fallback_background": "images/locations/academy_garden.webp",
    },
    "academy_left_wing": {
        "name": _("Левый корпус"),
        "background": "images/locations/academy_left_wing.webp",
    },
    "academy_workshop_hall": {
        "name": _("Холл мастерских"), "background": "images/locations/academy_workshop_hall.webp",
        "fallback_background": "images/locations/academy_main_hall.webp",
    },
    "academy_forge": {
        "name": _("Кузня академии"), "background": "images/locations/academy_forge.webp",
        "fallback_background": "images/locations/academy_main_hall.webp",
    },
    "academy_alchemy": {
        "name": _("Алхимическая комната"), "background": "images/locations/academy_alchemy.webp",
        "fallback_background": "images/locations/academy_main_hall.webp",
    },
    "academy_right_wing": {
        "name": _("Правый корпус"),
        "background": "images/locations/academy_right_wing.webp",
    },
    "director_office": {"name": _("Кабинет директора"), "background": "images/locations/director_office.webp"},
    "gym": {"name": _("Спортзал"), "background": "images/locations/gym.webp"},
    "school_shower": {"name": _("Душевая"), "background": "images/locations/school_shower.webp"},
    "academy_classroom": {
        "name": _("Класс"),
        "background": "images/locations/academy_classroom.webp",
        "fallback_background": "images/locations/academy_main_hall.webp",
    },
    "academy_garden": {
        "name": _("Сад академии"),
        "background": "images/locations/academy_garden.webp",
        "connections": ["academy_courtyard"],
        "fast_travel_allowed": True,
        "danger_level": 0,
        "encounter_chance": 0.0,
    },
    "dormitory_1": {
        "name": _("Общежитие 1"),
    },
    "dormitory_2": {
        "name": _("Общежитие 2"),
    },
    "dormitory_3": {
        "name": _("Общежитие 3"),
    },
    "dormitory_4": {
        "name": _("Общежитие 4"),
    },
    "dormitory_5": {
        "name": _("Общежитие № 5"),
        "map_destination": "dormitory_5_corridor",
        "background": "images/locations/dormitory_05_exterior.webp",
    },
    "dormitory_5_corridor": {
        "name": _("Коридор общежития № 5"),
        "background": "images/locations/dormitory_05_corridor.webp",
    },
    **dormitory_5_shared_rooms,
    "library": {
        "name": _("Библиотека"),
    },
    "greenhouse": {
        "background": "images/locations/greenhouse.webp",
        "name": _("Оранжерея"),
    },
    "training_grounds": {
        "name": _("Тренировочная площадка"),
        "background": "images/locations/training_grounds.webp",
    },
    "dining_hall": {
        "name": _("Столовая"),
        "background": "images/locations/dining_hall.webp",
        "fallback_background": "images/locations/dormitory_05_kitchen.webp",
    },
    "quest_board": {
        "name": _("Доска заданий"),
        "fallback_background": "images/locations/academy_main_hall.webp",
    },
    "bathhouse_spa": {
        "name": _("Баня и спа"),
    },
    "observatory": {
        "background": "images/locations/observatory.webp",
        "name": _("Обсерватория"),
    },
    "harbor": {
        "name": _("Гавань"),
    },
    "beach": {
        "name": _("Пляж"),
    },
    "bus_stop": {
        "name": _("Автобусная остановка"),
        "background": "images/locations/bus_stop.webp",
    },
}

init python:
    def academy_refusal(target):
        if bus_day>5 and target in ("gym","school_shower"):
            return None
        if not momo_morning_stage and game_calendar["hour"] >= academy_lesson_hours[-1][1]:
            if target == "academy_classroom" and quest_status("academy_library_dust") != "ready":
                return _("Уроки закончились. Я сегодня не дежурная, что мне там делать?")
            if target == "dining_hall" and not academy_can_take_free_lunch():
                return _("После уроков в столовой уже убирают. Неприлично сейчас туда заходить.")
        return {
            "staff_room": _("В учительскую? Пока совсем не хочется."),
            "gym": _("Сегодня обойдусь без тренировки."),
            "school_shower": _("Не хочу сейчас в душевую. Лучше приму душ в общежитии."),
            "changing_room": _("Мне ещё рано переодеваться."),
        }.get(target)

label academy_stay:
    nyra "[academy_stay_reason!t]"
    jump academy_location_hud
