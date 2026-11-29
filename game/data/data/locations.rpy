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


define location_database = {
    "academy_courtyard": {
        "name": _("Главный двор академии"),
        "background": "images/locations/academy_courtyard.png",

        "connections": [
            "academy_hall",
            "academy_garden"
        ],

        "fast_travel_allowed": True,
        "danger_level": 0,
        "encounter_chance": 0.0
    },

    "academy_garden": {
        "name": _("Сад академии"),
        "background": "images/locations/academy_garden.png",

        "connections": [
            "academy_courtyard"
        ],

        "fast_travel_allowed": True,
        "danger_level": 0,
        "encounter_chance": 0.0
    }
}