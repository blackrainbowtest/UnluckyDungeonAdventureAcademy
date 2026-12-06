#   ____  ____  _     ___ _____ ____  _   _    _    ____  ____    ____ _____ _   _ ____ ___ ___
#  / ___||  _ \| |   |_ _|_   _/ ___|| | | |  / \  |  _ \|  _ \  / ___|_   _| | | |  _ \_ _/ _ \
#  \___ \| |_) | |    | |  | | \___ \| |_| | / _ \ | |_) | | | | \___ \ | | | | | | | | | | | | |
#   ___) |  __/| |___ | |  | |  ___) |  _  |/ ___ \|  _ <| |_| |  ___) || | | |_| | |_| | | |_| |
#  |____/|_|   |_____|___| |_| |____/|_| |_/_/   \_\_| \_\____/  |____/ |_|  \___/|____/___\___/

# /* ******************************************************************************************************** */
# /*                                                                                                          */
# /*   File: C:\renpy\games\UnluckyDungeonAdventureAcademy\game\data\player.rpy                               */
# /*                                                        /\_/\                                             */
# /*                                                       ( •.• )                                            */
# /*   By: unluckydungeonadventure.gmail.com                > ^ <                                             */
# /*                                                                                                          */
# /*   Created: 2026/11/26 22:32:29 by UDA                                                                    */
# /*   Updated: 2026/11/26 22:32:29 by UDA                                                                    */
# /*                                                                                                          */
# /* ******************************************************************************************************** */


# game/data/player.rpy

# game/data/player.rpy

define player_start_max_hp = 100
define player_start_max_mp = 50

default player = {
    "name": "",
    "age": 18,
    "avatar": "nyra_01",
    "level": 1,
    "exp": 0,
    "hp": player_start_max_hp,
    "max_hp": player_start_max_hp,
    "mp": player_start_max_mp,
    "max_mp": player_start_max_mp,
    "free_points": 6,

    "talents": {
        "stealth": "silent_step",
        "physical": "agility",
        "cat": "cat_vision"
    },

    "stats": {
        "atk": 5, # Атака
        "def": 5, # Защита
        "matk": 5, # Магическая атака
        "mdef": 5, # Магическая защита
        "eva": 5, # Уклонение
        "spd": 5, # Скорость
        "vit": 5, # Выносливость
        "mana": 5 # Магический запас
    }
}

init python:
    def change_player_hp(amount):
        maximum = player.get("max_hp", player_start_max_hp)
        player["hp"] = max(0, min(maximum, player.get("hp", maximum) + amount))

    def change_player_mp(amount):
        maximum = player.get("max_mp", player_start_max_mp)
        player["mp"] = max(0, min(maximum, player.get("mp", maximum) + amount))

    def health_potion_can_use():
        maximum = player.get("max_hp", player_start_max_hp)
        return player.get("hp", maximum) < maximum and inventory_has("health_potion")

    def health_potion_use():
        if not health_potion_can_use() or not inventory_remove("health_potion"):
            return False
        change_player_hp(health_potion_healing)
        return True
