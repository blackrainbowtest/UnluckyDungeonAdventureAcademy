define nyra_equipment_slots = (
    ("head", _("Голова")), ("shoulders", _("Плечи")), ("amulet", _("Амулет")),
    ("off_hand", _("Доп. оружие")), ("ring_right", _("Кольцо 2")), ("cloak", _("Плащ")),
    ("bag", _("Сумка")), ("feet", _("Ступни")), ("legs", _("Ноги")),
    ("body", _("Тело")), ("ring_left", _("Кольцо 1")), ("hands", _("Руки")),
    ("main_hand", _("Основное оружие")),
)

define dungeon_equipment_catalog = {
    "gear_bronze_sword": (_("Бронзовый меч"), _("Усиленный клинок с бронзовой гардой."), "main_hand", "uncommon", 30, 21, {"atk": 5, "spd": -1}),
    "gear_bronze_charm": (_("Бронзовый оберег"), _("Янтарь в бронзовой оправе."), "amulet", "uncommon", 29, 20, {"mdef": 4, "mana": 1}),
    "gear_bronze_ring": (_("Бронзовое кольцо"), _("Широкий обод с янтарной вставкой."), "ring", "uncommon", 27, 18, {"mana": 3, "eva": 1}),
    "gear_ranger_cloak": (_("Плащ следопыта"), _("Тихая ткань с прочной подкладкой."), "cloak", "uncommon", 29, 22, {"eva": 3, "spd": 1}),
    "gear_leather_pack": (_("Кожаный рюкзак"), _("Шесть дополнительных мест."), "bag", "uncommon", 32, 24, {"slots": 6, "spd": -1}),
    "gear_bronze_vest": (_("Бронзовый жилет"), _("Бронзовые пластины поверх льняной основы."), "body", "uncommon", 32, 24, {"def": 4, "spd": -1}),
    "gear_leather_legs": (_("Кожаные поножи"), _("Усиленные колени и гнущиеся ремни."), "legs", "uncommon", 30, 21, {"spd": 2, "def": 2}),
    "gear_bronze_shoulders": (_("Бронзовые наплечники"), _("Широкие пластины на кожаных ремнях."), "shoulders", "uncommon", 31, 21, {"def": 4, "eva": -1, "spd": -1}),
    "gear_quartz_charm": (_("Оберег ледяного кварца"), _("Холодный кристалл усиливает магическую защиту."), "amulet", "rare", 35, 37, {"mdef": 5, "matk": 2}),
    "gear_blue_vest": (_("Жилет из синей стали"), _("Тонкие стальные пластины на кожаной основе."), "body", "rare", 38, 37, {"def": 6, "spd": -1}),
    "gear_blue_legs": (_("Поножи из синей стали"), _("Стальные вставки на гибкой ткани."), "legs", "rare", 38, 35, {"def": 3, "spd": 3}),
    "gear_blue_shoulders": (_("Наплечники из синей стали"), _("Синеватые пластины с кристаллическими накладками."), "shoulders", "rare", 38, 36, {"def": 5, "mdef": 2, "spd": -1}),
    "gear_darksteel_rapier": (_("Рапира из тёмной стали"), _("Закалённый клинок с мифриловым обухом."), "main_hand", "epic", 46, 68, {"atk": 8, "spd": 2}),
    "gear_moonweave_cloak": (_("Плащ из лунной ткани"), _("Тонкий плащ с переливающейся серебряной тесьмой."), "cloak", "epic", 44, 64, {"eva": 5, "spd": 3}),
    "gear_ember_ring": (_("Кольцо тлеющей искры"), _("Огненный рубин в тёмном мифриловом ободе."), "ring", "epic", 44, 62, {"mana": 4, "matk": 3}),
    "gear_bronze_helm": (_("Бронзовый шлем"), _("Гасит удар по голове, слегка ограничивая обзор."), "head", "uncommon", 28, 22, {"def": 4, "eva": -1, "spd": -1}),
    "gear_ranger_boots": (_("Сапоги следопыта"), _("Цепкая подошва помогает держаться на скользком камне."), "feet", "uncommon", 30, 24, {"spd": 3, "eva": 2}),
    "gear_silver_buckler": (_("Серебряный баклер"), _("Тонкий щит с серебряной накладкой отражает магические удары."), "off_hand", "uncommon", 30, 25, {"def": 3, "mdef": 3, "spd": -1}),
    "gear_hunters_gloves": (_("Перчатки охотника"), _("Мягкая кожа помогает удержать рукоять в быстром выпаде."), "hands", "uncommon", 28, 21, {"atk": 3, "eva": 1, "spd": 1}),
    "gear_azure_rapier": (_("Лазурная рапира"), _("Лёгкий клинок с синей эмалью на гарде."), "main_hand", "rare", 36, 38, {"atk": 6, "spd": 2, "accuracy": 8}),
    "gear_sapphire_ring": (_("Сапфировое кольцо"), _("Небольшой сапфир усиливает поток маны."), "ring", "rare", 32, 34, {"mana": 4, "mdef": 2}),
    "gear_watch_cloak": (_("Плащ дозорного"), _("Двойная подкладка приглушает движение ткани."), "cloak", "rare", 38, 36, {"eva": 4, "mdef": 2, "spd": 2}),
    "gear_prospectors_pack": (_("Рюкзак старателя"), _("Восемь дополнительных мест и мягкие ремни."), "bag", "rare", 38, 42, {"slots": 8, "spd": -1}),
    "gear_basalt_vest": (_("Базальтовый панцирь"), _("Тонкие базальтовые пластины укрепляют жилет."), "body", "epic", 48, 68, {"def": 7, "mdef": 3, "spd": -1}),
    "gear_ember_amulet": (_("Амулет тлеющего угля"), _("Тёплый камень питает атакующую магию."), "amulet", "epic", 46, 64, {"matk": 6, "mana": 3}),
    "gear_moonweave_legs": (_("Поножи из лунной ткани"), _("Гибкие вставки почти не мешают шагу."), "legs", "epic", 44, 60, {"spd": 4, "eva": 4}),
    "gear_obsidian_shoulders": (_("Обсидиановые наплечники"), _("Чёрные пластины отводят тяжёлые удары."), "shoulders", "epic", 46, 66, {"def": 6, "vit": 2, "eva": -1, "spd": -2}),
    "gear_starblade": (_("Клинок Полярной звезды"), _("Тонкая серебряная линия на клинке светится в темноте."), "main_hand", "legendary", 58, 105, {"atk": 9, "matk": 3, "spd": 2}),
    "gear_suncrest_amulet": (_("Амулет солнечного венца"), _("Тёплый золотой обод защищает от магии."), "amulet", "legendary", 56, 100, {"mdef": 8, "mana": 5}),
    "gear_nightmantle": (_("Мантия ночной дымки"), _("Полупрозрачная ткань скрывает движение владельца."), "cloak", "legendary", 54, 98, {"eva": 7, "spd": 4}),
    "gear_echo_ring": (_("Кольцо подземного эха"), _("Внутри обода мерцает тонкая полоса зелёного света."), "ring", "legendary", 52, 92, {"vit": 4, "mdef": 5, "mana": 3}),
}

define equipment_rarity_labels = {
    "common": (_("Обычная"), "#F5EFE4"),
    "uncommon": (_("Необычная"), "#99EBA8"),
    "rare": (_("Редкая"), "#94C8FF"),
    "epic": (_("Эпическая"), "#D2A1FF"),
    "legendary": (_("Легендарная"), "#FFD381"),
    "unique": (_("Уникальная"), "#FF7F86"),
}

define equipment_value_scale = {"uncommon": 650, "rare": 1000, "epic": 2000, "legendary": 4200}
define dungeon_bag_levels = {"gear_leather_pack": 1, "gear_prospectors_pack": 2}

define nyra_equipment_items = {
    **{item_id: dict(name=row[0], description=row[1], type="equipment", max_stack=1, slot=row[2],
                     rarity=row[3], durability=row[4], value=row[5] * equipment_value_scale[row[3]] // 100, stats=row[6],
                     icons={"small": "images/items/small/" + item_id + ".webp"},
                     **({"bag_level": dungeon_bag_levels[item_id]} if item_id in dungeon_bag_levels else {}))
       for item_id, row in dungeon_equipment_catalog.items()},
    "gear_quiet_prayer": {
        "name": _("Венец тихой молитвы"),
        "description": _("Один раз за бой снимает первое опутывание."),
        "type": "equipment", "slot": "head", "max_stack": 1, "durability": 60, "rarity": "unique",
        "stats": {"combat_hp_regen": 3, "luck_percent": 25, "web_ward": 1},
        "icons": {"small": "images/items/small/gear_quiet_prayer.png"},
    },
    "gear_leather_helm": {
        "name": _("Кожаный шлем"),
        "description": _("Мягкая подкладка защищает голову, но глушит магический отклик."),
        "type": "equipment", "max_stack": 1, "slot": "head", "durability": 22,
        "stats": {"def": 2, "matk": -1, "spd": -1}, "icons": {"small": "images/items/small/gear_leather_helm.webp"},
    },
    "gear_padded_shoulders": {
        "name": _("Стёганые наплечники"),
        "description": _("Стёганые вставки гасят удар по плечу и сковывают быстрые движения."),
        "type": "equipment", "max_stack": 1, "slot": "shoulders", "durability": 24,
        "stats": {"def": 2, "eva": -1, "spd": -1}, "icons": {"small": "images/items/small/gear_padded_shoulders.webp"},
    },
    "gear_grip_gloves": {
        "name": _("Перчатки с накладками"),
        "description": _("Накладки помогают держать рукоять, но мешают точным магическим жестам."),
        "type": "equipment", "max_stack": 1, "slot": "hands", "durability": 20,
        "stats": {"atk": 2, "matk": -1, "spd": 1}, "icons": {"small": "images/items/small/gear_grip_gloves.webp"},
    },
    "gear_training_vest": {
        "name": _("Учебный жилет"),
        "description": _("Укреплённый жилет принимает удар на себя и замедляет движения."),
        "type": "equipment", "max_stack": 1, "slot": "body", "durability": 30,
        "stats": {"def": 3, "spd": -1}, "icons": {"small": "images/items/small/gear_training_vest.webp"},
    },
    "gear_travel_trousers": {
        "name": _("Дорожные штаны"),
        "description": _("Свободный крой облегчает шаг, а тонкая ткань слабо держит удар."),
        "type": "equipment", "max_stack": 1, "slot": "legs", "durability": 24,
        "stats": {"spd": 2, "def": -1}, "icons": {"small": "images/items/small/gear_travel_trousers.webp"},
    },
    "gear_soft_boots": {
        "name": _("Мягкие сапоги"),
        "description": _("Гибкая подошва помогает уклоняться, но хуже держит ногу под нагрузкой."),
        "type": "equipment", "max_stack": 1, "slot": "feet", "durability": 22,
        "stats": {"eva": 2, "vit": -1, "spd": 2}, "icons": {"small": "images/items/small/gear_soft_boots.webp"},
    },
    "gear_iron_sword": {
        "name": _("Железный меч"),
        "description": _("Тяжёлый тренировочный клинок с крепкой гардой."),
        "type": "equipment", "max_stack": 1, "slot": "main_hand", "durability": 30,
        "stats": {"atk": 4, "spd": -1}, "icons": {"small": "images/items/small/gear_iron_sword.webp"},
    },
    "gear_light_rapier": {
        "name": _("Лёгкая рапира"),
        "description": _("Тонкий клинок для быстрых выпадов. Слабее прикрывает руку при ответном ударе."),
        "type": "equipment", "max_stack": 1, "slot": "main_hand", "durability": 24,
        "stats": {"atk": 2, "spd": 2, "def": -1}, "icons": {"small": "images/items/small/gear_light_rapier.webp"},
    },
    "gear_buckler": {
        "name": _("Малый щит"),
        "description": _("Лёгкий щит закрывает руку, но мешает широкому замаху."),
        "type": "equipment", "max_stack": 1, "slot": "off_hand", "durability": 28,
        "stats": {"def": 3, "atk": -1, "spd": -1}, "icons": {"small": "images/items/small/gear_buckler.webp"},
    },
    "gear_quartz_amulet": {
        "name": _("Кварцевый амулет"),
        "description": _("Кварц ослабляет вражескую магию и немного утяжеляет снаряжение."),
        "type": "equipment", "max_stack": 1, "slot": "amulet", "durability": 25,
        "stats": {"mdef": 3, "spd": -1}, "icons": {"small": "images/items/small/gear_quartz_amulet.webp"},
    },
    "gear_copper_ring": {
        "name": _("Медное кольцо"),
        "description": _("Кольцо накапливает ману, но отвлекает при уклонении."),
        "type": "equipment", "max_stack": 1, "slot": "ring", "durability": 21,
        "stats": {"mana": 2, "eva": -1}, "icons": {"small": "images/items/small/gear_copper_ring.webp"},
    },
    "gear_iron_ring": {
        "name": _("Железное кольцо"),
        "description": _("Тяжелит кисть и помогает держать крепкий хват."),
        "type": "equipment", "max_stack": 1, "slot": "ring", "durability": 25,
        "stats": {"vit": 2, "spd": -1}, "icons": {"small": "images/items/small/gear_iron_ring.webp"},
    },
    "gear_travel_cloak": {
        "name": _("Дорожный плащ"),
        "description": _("Плотная ткань сбивает прицел, но мешает быстрым поворотам."),
        "type": "equipment", "max_stack": 1, "slot": "cloak", "durability": 25,
        "stats": {"eva": 2, "spd": -1}, "icons": {"small": "images/items/small/gear_travel_cloak.webp"},
    },
    "gear_canvas_bag": {
        "name": _("Холщовая сумка"),
        "description": _("Даёт шесть дополнительных мест для предметов и немного замедляет шаг."),
        "type": "equipment", "max_stack": 1, "slot": "bag", "durability": 28,
        "bag_level": 1, "stats": {"slots": 6, "spd": -1}, "icons": {"small": "images/items/small/gear_canvas_bag.webp"},
    },
}

define nyra_equipment_prices = {
    "gear_leather_helm": 48,
    "gear_padded_shoulders": 55,
    "gear_grip_gloves": 46,
    "gear_training_vest": 52,
    "gear_travel_trousers": 57,
    "gear_soft_boots": 48,
    "gear_iron_sword": 112,
    "gear_light_rapier": 88,
    "gear_buckler": 58,
    "gear_quartz_amulet": 86,
    "gear_copper_ring": 53,
    "gear_iron_ring": 70,
    "gear_travel_cloak": 55,
    "gear_canvas_bag": 54,
}
