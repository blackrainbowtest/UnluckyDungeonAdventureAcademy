#   ____  ____  _     ___ _____ ____  _   _    _    ____  ____    ____ _____ _   _ ____ ___ ___
#  / ___||  _ \| |   |_ _|_   _/ ___|| | | |  / \  |  _ \|  _ \  / ___|_   _| | | |  _ \_ _/ _ \
#  \___ \| |_) | |    | |  | | \___ \| |_| | / _ \ | |_) | | | | \___ \ | | | | | | | | | | | | |
#   ___) |  __/| |___ | |  | |  ___) |  _  |/ ___ \|  _ <| |_| |  ___) || | | |_| | |_| | | |_| |
#  |____/|_|   |_____|___| |_| |____/|_| |_/_/   \_\_| \_\____/  |____/ |_|  \___/|____/___\___/

# /* ******************************************************************************************************** */
# /*                                                                                                          */
# /*   File: C:\renpy\games\UnluckyDungeonAdventureAcademy\game\data\characters.rpy                           */
# /*                                                        /\_/\                                             */
# /*                                                       ( •.• )                                            */
# /*   By: unluckydungeonadventure.gmail.com                > ^ <                                             */
# /*                                                                                                          */
# /*   Created: 2026/11/26 23:16:53 by UDA                                                                    */
# /*   Updated: 2026/11/26 23:16:53 by UDA                                                                    */
# /*                                                                                                          */
# /* ******************************************************************************************************** */


# Доступные аватары Nyra.
define nyra_avatars = {
    "nyra_01": "images/characters/nyra/avatars/nyra_01.webp",
    "nyra_02": "images/characters/nyra/avatars/nyra_02.webp",
    "nyra_03": "images/characters/nyra/avatars/nyra_03.webp"
}

# Каталог персонажей.
define game_characters = {
    "nyra": {
        "name": _("Найра"),
        "avatars": [
            "nyra_01",
            "nyra_02",
            "nyra_03"
        ],
        "sprite_folder": "images/characters/nyra/sprites/"
    }
}


# Категории и доступные таланты.
define talent_categories = [
    {
        "key": "stealth",
        "name": _("Скрытность"),
        "options": [
            ("silent_step", _("Тихий шаг")),
            ("quick_dash", _("Быстрый рывок")),
            ("invisibility", _("Невидимость")),
            ("observation", _("Наблюдательность")),
        ]
    },
    {
        "key": "physical",
        "name": _("Физические навыки"),
        "options": [
            ("damage", _("Урон")),
            ("dodge", _("Уклонение")),
            ("endurance", _("Выносливость")),
            ("medicine", _("Медицина")),
        ]
    },
    {
        "key": "passive",
        "name": _("Пассивные способности"),
        "options": [(key, ability[0]) for key, ability in combat_passives["nyra"].items()],
    }
]

define talent_descriptions = {
    "silent_step": _("Найра ходит первой. Её первая атака гарантированно попадает и становится критической."),
    "quick_dash": _("Раз в игровой день Найра автоматически спасается при смертельном ударе и уходит с добычей и 1 HP."),
    "invisibility": _("За [training_invisibility_cost] MP позволяет пройти мимо врага и забрать находку без боя."),
    "observation": _("Замечает подготовленные ловушки в Начальной пещере до того, как Найра их заденет."),
    "medicine": _("Один раз за бой. Восстанавливает 12 HP Найре и снимает один эффект: отравление, ожог или паутину."),
    "damage": _("Один раз за бой. На следующие два хода +4 к атаке и +3 к выносливости."),
    "dodge": _("Один раз за бой. На следующие два хода +5 к уклонению и +3 к скорости."),
    "endurance": _("Один раз за бой. На следующие два хода +4 к защите и +4 к выносливости."),
    **{key: ability[1] for key, ability in combat_passives["nyra"].items()},
}


# Функция получения названия таланта
init python:

    def get_talent_name(category, talent_id):
        for option_id, name in category["options"]:
            if option_id == talent_id:
                return name

        return talent_id
