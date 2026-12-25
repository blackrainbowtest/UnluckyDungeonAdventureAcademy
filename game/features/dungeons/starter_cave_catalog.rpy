define 1 starter_cave_entry_cost = training_entry_cost
define starter_cave_difficulties = (1, 2, 3)
define starter_cave_two_boss_chance = 20
define starter_cave_boss_key_drop_chance = 50
define starter_cave_opposite = {"forward": "back", "back": "forward", "left": "right", "right": "left"}
define starter_cave_enemies = {
    "cave_bat": {
        "name": _("Пещерная летучая мышь"), "level": 2,
        "hp": 27, "attack": 13, "armor": 2, "endurance": 2, "evasion": 25, "speed": 8,
        "xp": 9, "gold": 10, "loot": {"health_potion": 1},
    },
    "stone_guardian": {
        "name": _("Каменный страж"), "level": 3,
        "hp": 60, "attack": 17, "armor": 6, "endurance": 6, "magic_defense": 4, "speed": 5,
        "charged_attack": 32, "arm_hp": 8,
        "xp": 16, "gold": 22, "loot": {"health_potion": 2},
    },
    "cave_mimic": {
        "name": _("Мимик"), "level": 3, "hp": 32, "attack": 18, "armor": 3,
        "endurance": 4, "magic_defense": 2, "speed": 6, "xp": 11, "gold": 16,
        "loot": {"mana_potion": 1},
    },
}
default starter_cave_medium_cleared = False

define 1 dungeon_enemies = {
    "shade_hound":dict(name=_("Тень гончей"),short_name=_("Тень"),level=4,hp=38,attack=14,armor=2,speed=10,evasion=6,xp=15,gold=8),
    "vishap":dict(name=_("Вишап"),short_name=_("Вишап"),level=6,hp=315,attack=21,armor=5,speed=10,evasion=3,xp=120,gold=90,boss=True),
    "forest_queen":dict(name=_("Королева пауков"),short_name=_("Королева"),level=3,hp=112,attack=16,
        armor=3,speed=8,evasion=7,xp=40,gold=26,boss=True,effect="web",rage=4),
    "silk_spider":dict(name=_("Паук-прядильщик"),short_name=_("Прядильщик"),level=2,hp=22,attack=10,
        armor=1,speed=7,evasion=6,xp=8,gold=5,effect="web"),
    **training_enemies, **starter_cave_enemies, **deep_cave_enemies, "sewer_weaver": sewer_weaver_enemy}

define dungeon_direction_names = {
    "forward": _("Вперёд"),
    "back": _("Назад"),
    "left": _("Налево"),
    "right": _("Направо"),
}

define starter_cave_rooms = {
    "entrance": {
        "name": _("Вход"),
        "background": "images/locations/starter_cave_entrance.webp",
        "color": "#18272D",
        "map_pos": (130, 540),
        "links": {"forward": "ore_corridor"},
    },
    "ore_corridor": {
        "name": _("Каменный коридор"),
        "background": "images/locations/dungeons/plain_forward.webp",
        "color": "#172E35",
        "map_pos": (130, 402),
        "links": {"forward": "inner_passage", "back": "entrance"},
        "enemy": "cave_bat",
        "blocks": ("forward",),
        "finding": "ore_vein",
    },
    "inner_passage": {
        "name": _("Внутренний проход"),
        "background": "images/locations/dungeons/plain_forward.webp",
        "color": "#263740",
        "map_pos": (130, 264),
        "links": {"forward": "guardian_hall", "back": "ore_corridor"},
    },
    "guardian_hall": {
        "name": _("Зал мини-босса"),
        "background": "images/locations/starter_cave_guardian_hall.webp",
        "color": "#252731",
        "map_pos": (130, 126),
        "links": {"back": "inner_passage"},
        "enemy": "stone_guardian",
        "boss": True,
        "finding": "guardian_chest",
    },
}

# Finding ID, base weight, and added weight per difficulty above the first.
define starter_cave_finding_weights = (
    ("ore_vein", 20, 0), ("tin_vein", 15, 0),
    ("coin_purse", 18, 0), ("travelers_skeleton", 5, 6),
    ("health_stash", 8, 1), ("mana_stash", 8, 1),
    ("trapped_bundle", 8, 2), ("common_chest", 8, 2),
)

define starter_cave_findings = {
    "ore_vein": {
        "notice": _("Обнаружена рудная жила"),
        "description": _("В стене блестят металлические прожилки."),
        "depleted_text": _("Жила исчерпана."),
        "action": _("Добыть руду"),
        "tool": "pickaxe",
        "tool_required": _("Нужна кирка"),
        "item": "copper_ore",
        "amount": 2,
        "energy": 1,
        "map_icon": "ore_vein.webp",
        "danger": "trap", "chance": 15,
    },
    "tin_vein": {
        "notice": _("Обнаружена оловянная жила"),
        "description": _("В стене видны светлые прожилки олова."),
        "depleted_text": _("Жила исчерпана."),
        "action": _("Добыть руду"),
        "tool": "pickaxe",
        "tool_required": _("Нужна кирка"),
        "item": "tin_ore", "amount": 2, "energy": 1,
        "map_icon": "ore_vein.webp",
        "danger": "trap", "chance": 10,
    },
    "coin_purse": {
        "notice": _("Найден кошелёк"),
        "description": _("На земле лежит потёртый кошелёк."),
        "depleted_text": _("Кошелёк пуст."),
        "action": _("Подобрать кошелёк"),
        "gold": 1, "energy": 0, "map_icon": "purse.webp",
    },
    "travelers_skeleton": {
        "notice": _("Найден скелет путешественника"),
        "description": _("У стены лежат кости. Рядом виднеется дорожная сумка."),
        "depleted_text": _("Сумка осмотрена."),
        "action": _("Обыскать сумку"),
        "item": "health_potion", "amount": 1, "gold": 2, "energy": 0,
        "map_icon": "skeleton.webp", "danger": "trap", "chance": 20,
    },
    "health_stash": {
        "notice": _("Найдено зелье здоровья"),
        "description": _("В нише стоит флакон с зельем здоровья."),
        "depleted_text": _("Ниша пуста."),
        "action": _("Взять зелье"),
        "item": "health_potion", "amount": 1, "energy": 0, "map_icon": "potion.webp",
        "danger": "trap", "chance": 15, "trap_kind": "potion",
    },
    "mana_stash": {
        "notice": _("Найдено зелье маны"),
        "description": _("В нише стоит флакон с зельем маны."),
        "depleted_text": _("Ниша пуста."),
        "action": _("Взять зелье"),
        "item": "mana_potion", "amount": 1, "energy": 0, "map_icon": "potion.webp",
    },
    "trapped_bundle": {
        "notice": _("Найден свёрток"),
        "description": _("В углу кто-то оставил свёрток."),
        "depleted_text": _("Ловушка обезврежена."),
        "action": _("Развернуть свёрток"),
        "energy": 0, "map_icon": "bundle.webp", "danger": "trap", "chance": 100, "trap_kind": "rope",
    },
    "common_chest": {
        "name": _("Обычный сундук"),
        "notice": _("Найден сундук"),
        "description": _("На полу стоит небольшой деревянный сундук."),
        "depleted_text": _("Сундук осмотрен."),
        "action": _("Открыть сундук"),
        "loot_profile": "common_cave_chest", "energy": 0, "map_icon": "chest.webp",
        "danger": "mimic", "chance": 12, "lock": {"rarity": "common"},
    },
    "guardian_chest": {
        "name": _("Сундук Стража"),
        "notice": _("Найден сундук"),
        "description": _("У стены стоит старый сундук."),
        "depleted_text": _("Сундук осмотрен."),
        "action": _("Открыть сундук"),
        "loot_profile": "guardian_chest", "energy": 0,
        "map_icon": "chest.webp",
        "danger": "mimic", "chance": 20,
        "lock": {"rarity": "uncommon", "key": "guardian_chest_key"},
    },
    "basalt_chest": {
        "name": _("Сундук голема"),
        "notice": _("Найден сундук"),
        "description": _("У дальней стены стоит сундук базальтового голема."),
        "depleted_text": _("Сундук осмотрен."),
        "action": _("Открыть сундук"),
        "loot_profile": "guardian_chest", "energy": 0, "map_icon": "chest.webp",
        "art_name": "guardian_chest",
        "danger": "mimic", "chance": 20,
        "lock": {"rarity": "uncommon", "key": "guardian_chest_key"},
    },
}
