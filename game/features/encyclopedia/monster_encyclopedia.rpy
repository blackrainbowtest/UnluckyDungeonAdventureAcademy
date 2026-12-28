define encyclopedia_art = "images/ui/encyclopedia/"
define encyclopedia_max_stars = 3

define encyclopedia_fact_rarities = {
    "common": _("Обычные сведения"),
    "uncommon": _("Необычные сведения"),
    "rare": _("Редкие сведения"),
}

define encyclopedia_monsters = {
    "sewer_weaver":{"rarity":_("Редкий"),"rank":"E","facts":{"basic":("common",_("Паутиной перекрывает стоки. Повреждение лапы срывает тяжёлый удар."))}},
    "vishap":{"rarity":_("Легендарный"),"rank":"A","facts":{"basic":("common",_("Свод шахты покоился на его спине четырнадцать лет. Удар по голове срывает выдох."))}},
    "shade_hound":{"rarity":_("Редкий"),"rank":"E","facts":{"basic":("common",_("Тень отделилась от гончей у колокола. Сама гончая охраняет детей."))}},
    "forest_queen":{"rarity":_("Редкий"),"rank":"E","facts":{"basic":("common",_("Опутывает цель. Когда здоровье падает до половины, атака возрастает на 4."))}},
    "silk_spider":{"rarity":_("Обычный"),"rank":"F","facts":{"basic":("common",_("Паутина снижает скорость на 3 и блокирует основное действие на два хода."))}},
    **deep_cave_encyclopedia,
    "slime": {
        "rarity": _("Обычный"),
        "rank": "E",
        "facts": {
            "basic": ("common", None),
            "ice": ("uncommon", _("Магия льда наносит слизню двойной урон (×2).")),
            "lightning": ("rare", _("Магия молнии наносит слизню тройной урон (×3).")),
            "trail": ("common", _("Ползущий слизень оставляет непрерывную блестящую полосу без отпечатков лап.")),
        },
    },
    "beetle": {
        "rarity": _("Необычный"),
        "rank": "D",
        "facts": {
            "basic": ("common", None),
        },
    },
    "cave_bat": {
        "rarity": _("Обычный"),
        "rank": "D",
        "facts": {"basic": ("common", None)},
    },
    "stone_guardian": {
        "rarity": _("Необычный"),
        "rank": "C",
        "facts": {"basic": ("common", None)},
    },
    "cave_mimic": {
        "rarity": _("Необычный"),
        "rank": "D",
        "facts": {"basic": ("common", _("При открытии ложного сундука щупальца лишают одного героя основного действия на первый ход."))},
    },
}

# A tuple preserves acquisition order and keeps each fact unique in saves.
default encyclopedia_knowledge = {}
default last_studied_stats = None

init python:
    def encyclopedia_learn(monster_id, fact_id):
        entry = encyclopedia_monsters.get(monster_id)
        if entry is None or fact_id not in entry["facts"]:
            return False

        learned = encyclopedia_knowledge.get(monster_id, ())
        if fact_id in learned:
            return False

        global last_studied_stats
        if entry["facts"][fact_id][1] is None:
            last_studied_stats = monster_id
        encyclopedia_knowledge[monster_id] = learned + (fact_id,)
        return True

    def encyclopedia_name(monster_id):
        return renpy.translate_string(dungeon_enemies[monster_id]["name"])

    def encyclopedia_matches(query):
        query = query.strip().casefold()
        return [monster_id for monster_id in encyclopedia_monsters
                if encyclopedia_knowledge.get(monster_id)
                and (not query or query in field_search_text(monster_id))]

    def encyclopedia_stars(monster_id):
        return min(len(encyclopedia_knowledge.get(monster_id, ())), encyclopedia_max_stars)

    def encyclopedia_fact_text(monster_id, fact_id):
        description = encyclopedia_monsters[monster_id]["facts"][fact_id][1]
        if description is not None:
            return renpy.translate_string(description)

        monster = dungeon_enemy_stats(monster_id)
        pattern = _("Уровень: {level} · Здоровье: {hp} · Атака: {attack} · Броня: {armor}")
        role = renpy.translate_string(enemy_growth[monster["role"]][0])
        return role+" · "+renpy.translate_string(pattern).format(**monster)
