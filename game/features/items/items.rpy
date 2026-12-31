#   ____  ____  _     ___ _____ ____  _   _    _    ____  ____    ____ _____ _   _ ____ ___ ___
#  / ___||  _ \| |   |_ _|_   _/ ___|| | | |  / \  |  _ \|  _ \  / ___|_   _| | | |  _ \_ _/ _ \
#  \___ \| |_) | |    | |  | | \___ \| |_| | / _ \ | |_) | | | | \___ \ | | | | | | | | | | | | |
#   ___) |  __/| |___ | |  | |  ___) |  _  |/ ___ \|  _ <| |_| |  ___) || | | |_| | |_| | | |_| |
#  |____/|_|   |_____|___| |_| |____/|_| |_/_/   \_\_| \_\____/  |____/ |_|  \___/|____/___\___/

# /* ******************************************************************************************************** */
# /*                                                                                                          */
# /*   File: C:\renpy\games\UnluckyDungeonAdventureAcademy\game\data\items.rpy                                */
# /*                                                        /\_/\                                             */
# /*                                                       ( •.• )                                            */
# /*   By: unluckydungeonadventure.gmail.com                > ^ <                                             */
# /*                                                                                                          */
# /*   Created: 2026/11/27 00:43:57 by UDA                                                                    */
# /*   Updated: 2026/11/27 00:43:57 by UDA                                                                    */
# /*                                                                                                          */
# /* ******************************************************************************************************** */


# game/data/items.rpy

# Общий каталог предметов.
define -1 combat_throws = {
    "venom_flask": (_("Ядовитый флакон"), _("6 урона и отравление одной цели."), 6, 18),
    "iron_bomb": (_("Железная бомба"), _("18 урона цели и 9 соседним врагам."), 18, 30),
    "throwing_dagger": (_("Метательный кинжал"), _("14 урона одному врагу."), 14, 12),
}

define item_database = {
    **{k: dict(name=name, effect=effect, type="consumable", max_stack=10, value=price,
              rarity="common", icons={"small":"images/items/small/"+k+".webp"})
       for k,(name,effect,damage,price) in combat_throws.items()},
    **awakening_materials,
    "queen_pact": {"name":_("Печать перемирия"),"description":_("Нить королевы с оттиском гильдейской печати."),
        "type":"quest","max_stack":1,"sellable":False,"icons":{"small":"images/items/small/spider_silk.webp"}},
    "queen_eye": {"name":_("Глаз королевы пауков"),"description":_("Доказательство зачистки логова для Лириэль."),
        "type":"quest","max_stack":1,"sellable":False,"icons":{"small":"images/items/small/queen_eye.webp"}},
    **forge_material_items,
    **tonic_items,
    **nyra_equipment_items,
    **expanded_food_items,
    **kitchen_scroll_items,
    "bread": {
        "name": _("Хлеб"),
        "description": _("Ломтик хлеба для завтрака."),
        "type": "resource",
        "cooking_ingredient": True,
        "edible": True,
        "rarity": "common",
        "food_bonus": {"max_hp": 5},
        "effect": _("До конца дня: +5 к максимуму HP."),
        "max_stack": 20,
        "icons": {"small": "images/items/small/bread.webp"},
    },
    "jam": {
        "name": _("Банка клубничного варенья"),
        "description": _("Четыре порции клубничного варенья."),
        "type": "resource",
        "cooking_ingredient": True,
        "edible": True,
        "rarity": "common",
        "food_bonus": {"max_mp": 5},
        "effect": _("До конца дня: +5 к максимуму MP."),
        "max_stack": 1,
        "uses": 4,
        "icons": {"small": "images/items/small/strawberry_jam.webp"},
    },
    "bread_with_jam": {
        "name": _("Хлеб с вареньем"),
        "description": _("Ломтик хлеба с ягодным вареньем."),
        "type": "resource",
        "edible": True,
        "rarity": kitchen_dish_rarity["bread_with_jam"],
        "value": kitchen_dish_values["bread_with_jam"],
        "food_bonus": {"max_hp": 15, "max_mp": 15},
        "effect": _("До конца дня: +15 к максимуму HP и MP."),
        "max_stack": 20,
        "icons": {"small": "images/items/small/bread_with_jam.webp"},
    },
    "baked_apple": {
        "name": _("Печёное яблоко"),
        "description": _("Яблоко, запечённое до мягкости."),
        "type": "resource",
        "edible": True,
        "rarity": kitchen_dish_rarity["baked_apple"],
        "value": kitchen_dish_values["baked_apple"],
        "food_bonus": {"max_mp": 8},
        "effect": _("До конца дня: +8 к максимуму MP."),
        "max_stack": 20,
        "icons": {"small": "images/items/small/baked_apple.webp"},
    },
    "student_lunch": {
        "name": _("Стандартный обед студента"),
        "description": _("Горячий обед, который выдают студентам в большую перемену."),
        "type": "resource",
        "edible": True,
        "rarity": "common",
        "max_stack": 5,
        "icons": {"small": "images/items/small/vegetable_soup.webp"},
    },
    "vegetable_soup": {
        "name": _("Овощной суп"),
        "description": _("Порция густого овощного супа."),
        "type": "resource",
        "edible": True,
        "rarity": kitchen_dish_rarity["vegetable_soup"],
        "value": kitchen_dish_values["vegetable_soup"],
        "food_bonus": {"combat_hp_regen": 5},
        "effect": _("До конца дня: +5 HP за ход в бою."),
        "max_stack": 20,
        "icons": {"small": "images/items/small/vegetable_soup.webp"},
    },

    "health_potion": {
        "name": _("Зелье здоровья"),
        "rarity": "uncommon",
        "effect": _("Восстанавливает до [health_potion_healing] HP."),
        "type": "consumable",
        "max_stack": 20,

        "icons": {
            "small": "images/items/small/health_potion.webp",
            "medium": "images/items/medium/health_potion.webp",
            "large": "images/items/large/health_potion.webp"
        }
    },

    "slime": {
        "name": _("Слизь"),
        "description": _("Ресурс из учебного подземелья. Его принимают торговец и академия."),
        "type": "resource",
        "rarity": "common", "craft_material": True, "value": 8,
        "max_stack": 20,
        "icons": {"small": "images/items/small/slime.webp"},
    },

    "academy_key": {
        "name": _("Ключ академии"),
        "description": _("Ключ от одной из комнат академии."),
        "type": "key",
        "max_stack": 1,

        "icons": {
            "small": "images/items/small/academy_key.webp",
            "medium": "images/items/medium/academy_key.webp",
            "large": "images/items/large/academy_key.webp"
        }
    },

    "guild_exit_permit": {
        "icons": {"small": "images/items/small/guild_exit_permit.webp"},
        "name": _("Пропуск гильдии"),
        "description": _("Именной пропуск для выхода через главные ворота академии на гильдейские вылазки."),
        "type": "key",
        "max_stack": 1,
    },
    "momo_magic_compass": {
        "name": _("Магический компас Момо"),
        "description": _("Стрелка ищет то, о чём думает владелица. Момо уже проверила на печенье."),
        "type": "quest",
        "max_stack": 1,
        "icons": {"small": "images/items/small/momo_magic_compass.webp"},
    },
    "forest_pebble": {
        "icons": {"small": "images/items/small/forest_pebble.webp"},
        "name": _("Камешек"), "type": "resource", "rarity": "common", "max_stack": 5},
    "forest_twig": {
        "icons": {"small": "images/items/small/forest_twig.webp"},
        "name": _("Сухая ветка"), "type": "resource", "rarity": "common", "max_stack": 5},
    "forest_dry_leaf": {
        "icons": {"small": "images/items/small/forest_dry_leaf.webp"},
        "name": _("Сухой лист"), "type": "resource", "rarity": "common", "max_stack": 5},
    "forest_mushroom": {
        "icons": {"small": "images/items/small/forest_mushroom.webp"},
        "name": _("Сумеречный гриб"), "type": "resource", "rarity": "uncommon", "max_stack": 5},
    "forest_amber": {
        "icons": {"small": "images/items/small/forest_amber.webp"},
        "name": _("Лесной янтарь"), "type": "resource", "rarity": "rare", "max_stack": 5},
    "silverleaf": {
        "icons": {"small": "images/items/small/silverleaf.webp"},
        "name": _("Серебролист"),
        "description": _("Трава с парными листьями, серебристыми снизу. Заказ для перевязочной приюта."),
        "type": "quest",
        "max_stack": 20,
    },
    "pickaxe": {
        "name": _("Простая кирка"),
        "description": _("Рассчитана на 8 использований. Обычно добывает 1–2 руды, изредка 2–3."),
        "type": "tool",
        "max_stack": 1,
        "uses": 8,
        "icons": {"small": "images/items/small/pickaxe.webp"},
    },
    "lockpick": {
        "name": _("Отмычка"),
        "rarity": "common",
        "description": _("Инструмент для взлома замков. Ломается при неудачной попытке."),
        "type": "consumable",
        "max_stack": 20,
        "icons": {"small": "images/ui/lockpicking/lockpick.webp"},
    },
    "guardian_chest_key": {
        "name": _("Ключ от сундука Стража"),
        "description": _("Открывает сундук в зале Каменного стража."),
        "type": "key",
        "max_stack": 1,
        "icons": {"small": "images/items/small/academy_key.webp"},
    },
    "copper_ore": {
        "name": _("Медная руда"),
        "rarity": "common",
        "craft_material": True, "value": 12,
        "description": _("Кусок породы с прожилками меди из Начальной пещеры."),
        "type": "resource",
        "max_stack": 20,
        "icons": {"small": "images/items/small/copper_ore.webp"},
    },
    "tin_ore": {
        "name": _("Оловянная руда"),
        "description": _("Светлая руда из Начальной пещеры."),
        "rarity": "common",
        "craft_material": True, "value": 15,
        "type": "resource",
        "max_stack": 20,
        "icons": {"small": "images/items/small/tin_ore.webp"},
    },
    "energy_drink": {
        "name": _("Энергетик"),
        "rarity": "rare",
        "effect": _("Даёт бонусную энергию. При достижении дневного лимита энергия блокируется до завтра."),
        "type": "consumable",
        "max_stack": 20,
        "icons": {"small": "images/items/small/energy_drink.webp"},
    },

    "mana_potion": {
        "name": _("Зелье маны"),
        "rarity": "uncommon",
        "effect": _("Восстанавливает до [mana_potion_healing] MP."),
        "type": "consumable",
        "max_stack": 20,

        "icons": {
            "small": "images/items/small/mana_potion.webp",
            "medium": "images/items/medium/mana_potion.webp",
            "large": "images/items/large/mana_potion.webp"
        }
    }
}

define forge_chest_materials = {
    rarity: tuple(item_id for item_id, item in item_database.items()
                  if item.get("craft_material") and item.get("rarity") == rarity)
    for rarity in forge_material_values
}
