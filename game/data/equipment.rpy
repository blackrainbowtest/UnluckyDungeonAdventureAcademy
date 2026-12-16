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
    "gear_azure_rapier": (_("Лазурная рапира"), _("Лёгкий клинок с синей эмалью на гарде."), "main_hand", "rare", 36, 38, {"atk": 6, "spd": 2}),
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
                     icons={"small": "images/items/small/" + item_id + ".png"},
                     **({"bag_level": dungeon_bag_levels[item_id]} if item_id in dungeon_bag_levels else {}))
       for item_id, row in dungeon_equipment_catalog.items()},
    "gear_leather_helm": {
        "name": _("Кожаный шлем"),
        "description": _("Мягкая подкладка защищает голову, но глушит магический отклик."),
        "type": "equipment", "max_stack": 1, "slot": "head", "durability": 22,
        "stats": {"def": 2, "matk": -1, "spd": -1}, "icons": {"small": "images/items/small/gear_leather_helm.png"},
    },
    "gear_padded_shoulders": {
        "name": _("Стёганые наплечники"),
        "description": _("Стёганые вставки гасят удар по плечу и сковывают быстрые движения."),
        "type": "equipment", "max_stack": 1, "slot": "shoulders", "durability": 24,
        "stats": {"def": 2, "eva": -1, "spd": -1}, "icons": {"small": "images/items/small/gear_padded_shoulders.png"},
    },
    "gear_grip_gloves": {
        "name": _("Перчатки с накладками"),
        "description": _("Накладки помогают держать рукоять, но мешают точным магическим жестам."),
        "type": "equipment", "max_stack": 1, "slot": "hands", "durability": 20,
        "stats": {"atk": 2, "matk": -1, "spd": 1}, "icons": {"small": "images/items/small/gear_grip_gloves.png"},
    },
    "gear_training_vest": {
        "name": _("Учебный жилет"),
        "description": _("Укреплённый жилет принимает удар на себя и замедляет движения."),
        "type": "equipment", "max_stack": 1, "slot": "body", "durability": 30,
        "stats": {"def": 3, "spd": -1}, "icons": {"small": "images/items/small/gear_training_vest.png"},
    },
    "gear_travel_trousers": {
        "name": _("Дорожные штаны"),
        "description": _("Свободный крой облегчает шаг, а тонкая ткань слабо держит удар."),
        "type": "equipment", "max_stack": 1, "slot": "legs", "durability": 24,
        "stats": {"spd": 2, "def": -1}, "icons": {"small": "images/items/small/gear_travel_trousers.png"},
    },
    "gear_soft_boots": {
        "name": _("Мягкие сапоги"),
        "description": _("Гибкая подошва помогает уклоняться, но хуже держит ногу под нагрузкой."),
        "type": "equipment", "max_stack": 1, "slot": "feet", "durability": 22,
        "stats": {"eva": 2, "vit": -1, "spd": 2}, "icons": {"small": "images/items/small/gear_soft_boots.png"},
    },
    "gear_iron_sword": {
        "name": _("Железный меч"),
        "description": _("Тяжёлый тренировочный клинок с крепкой гардой."),
        "type": "equipment", "max_stack": 1, "slot": "main_hand", "durability": 30,
        "stats": {"atk": 4, "spd": -1}, "icons": {"small": "images/items/small/gear_iron_sword.png"},
    },
    "gear_light_rapier": {
        "name": _("Лёгкая рапира"),
        "description": _("Тонкий клинок для быстрых выпадов. Слабее прикрывает руку при ответном ударе."),
        "type": "equipment", "max_stack": 1, "slot": "main_hand", "durability": 24,
        "stats": {"atk": 2, "spd": 2, "def": -1}, "icons": {"small": "images/items/small/gear_light_rapier.png"},
    },
    "gear_buckler": {
        "name": _("Малый щит"),
        "description": _("Лёгкий щит закрывает руку, но мешает широкому замаху."),
        "type": "equipment", "max_stack": 1, "slot": "off_hand", "durability": 28,
        "stats": {"def": 3, "atk": -1, "spd": -1}, "icons": {"small": "images/items/small/gear_buckler.png"},
    },
    "gear_quartz_amulet": {
        "name": _("Кварцевый амулет"),
        "description": _("Кварц ослабляет вражескую магию и немного утяжеляет снаряжение."),
        "type": "equipment", "max_stack": 1, "slot": "amulet", "durability": 25,
        "stats": {"mdef": 3, "spd": -1}, "icons": {"small": "images/items/small/gear_quartz_amulet.png"},
    },
    "gear_copper_ring": {
        "name": _("Медное кольцо"),
        "description": _("Кольцо накапливает ману, но отвлекает при уклонении."),
        "type": "equipment", "max_stack": 1, "slot": "ring", "durability": 21,
        "stats": {"mana": 2, "eva": -1}, "icons": {"small": "images/items/small/gear_copper_ring.png"},
    },
    "gear_iron_ring": {
        "name": _("Железное кольцо"),
        "description": _("Тяжелит кисть и помогает держать крепкий хват."),
        "type": "equipment", "max_stack": 1, "slot": "ring", "durability": 25,
        "stats": {"vit": 2, "spd": -1}, "icons": {"small": "images/items/small/gear_iron_ring.png"},
    },
    "gear_travel_cloak": {
        "name": _("Дорожный плащ"),
        "description": _("Плотная ткань сбивает прицел, но мешает быстрым поворотам."),
        "type": "equipment", "max_stack": 1, "slot": "cloak", "durability": 25,
        "stats": {"eva": 2, "spd": -1}, "icons": {"small": "images/items/small/gear_travel_cloak.png"},
    },
    "gear_canvas_bag": {
        "name": _("Холщовая сумка"),
        "description": _("Даёт шесть дополнительных мест для предметов и немного замедляет шаг."),
        "type": "equipment", "max_stack": 1, "slot": "bag", "durability": 28,
        "bag_level": 1, "stats": {"slots": 6, "spd": -1}, "icons": {"small": "images/items/small/gear_canvas_bag.png"},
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

default equipment_serial = 0
default equipment_condition = {}
default equipment_max_condition = {}
default equipment_craft_qualities = {}
default nyra_equipped = {}

init python:
    def dungeon_roll_equipment(difficulty, level, boss=False, reserved=None, rng=None):
        rng = renpy.random if rng is None else rng
        chance_scale = 1.0 if boss else 0.55
        luck = daily_food_bonuses.get("luck", 0)
        reserved = reserved or {}
        roll = rng.random() * 100
        cumulative = 0
        # Roll rank first to keep the rarest ranks rare regardless of collection size.
        for rarity, minimum, min_level, chance in (
                ("legendary", 3, 10, 1), ("epic", 3, 5, 4), ("rare", 2, 3, 9), ("uncommon", 1, 1, 16)):
            if difficulty < minimum or level < min_level:
                continue
            cumulative += chance * (chance_scale + 0.12 * (difficulty - 1) + luck / 32.0)
            if roll >= cumulative:
                continue
            candidates = [item_id for item_id, row in dungeon_equipment_catalog.items() if row[3] == rarity]
            weights = [(4 if not inventory_has(item_id) and not reserved.get(item_id) else 1)
                       / item_database[item_id]["value"] for item_id in candidates]
            return {rng.choices(candidates, weights=weights)[0]: 1}
        return {}

    def equipment_new_stack(item_id):
        global equipment_serial
        equipment_serial += 1
        equipment_condition[equipment_serial] = item_database[item_id]["durability"]
        return item_id, 1, equipment_serial

    def equipment_slot_type(slot):
        return "ring" if slot in ("ring_left", "ring_right") else slot

    def equipment_is_unit(stack):
        return bool(stack and len(stack) == 3 and stack[0] in nyra_equipment_items)

    def equipment_stack(serial):
        if serial is not None:
            slots = inventory.get("slots", {})
            return next((stack for stack in slots.get("equipment", slots.get("resources", ()))
                         if equipment_is_unit(stack) and stack[2] == serial), None)

    def equipment_loadout(owner="nyra"):
        return nyra_equipped if owner == "nyra" else squad_equipped.get(owner, {})

    def equipment_wearer(stack):
        if not equipment_is_unit(stack):
            return None
        serial = stack[2]
        if serial in nyra_equipped.values():
            return "nyra"
        return next((owner for owner, loadout in squad_equipped.items() if serial in loadout.values()), None)

    def equipment_is_worn(stack):
        return equipment_wearer(stack) is not None

    def equipment_durability(stack):
        return equipment_condition.get(stack[2], 0) if stack else 0

    def equipment_max_durability(stack):
        return equipment_max_condition.get(stack[2], item_database[stack[0]]["durability"])

    def equipment_craft_quality(stack):
        return equipment_craft_qualities.get(stack[2])

    def equipment_item_stats(stack):
        item = item_database[stack[0]]
        base = item["stats"]
        if item["slot"] == "bag":
            base = dict(base, slots=inventory_capacity_with_bag(stack) - inventory_resource_slots)
        fixed_stats = ("slots", "main_actions", "bonus_actions")
        quality = equipment_craft_quality(stack)
        if quality is None or 75 <= quality < 80:
            return base
        if quality < 75:
            return {key: value * quality // 100 if value > 0 and key not in fixed_stats else value
                    for key, value in base.items()}
        boost = quality - 75
        return {key: value + max(1, value * boost // 100) if value > 0 and key not in fixed_stats else value
                for key, value in base.items()}

    def equipment_modifiers(stack):
        if equipment_durability(stack) > 0:
            return equipment_item_stats(stack)
        if stack and item_database[stack[0]]["slot"] == "bag":
            return {"slots": inventory_capacity_with_bag(stack) - inventory_resource_slots}
        return {}

    def equipment_bonus(stat, owner="nyra"):
        return sum(equipment_modifiers(equipment_stack(serial)).get(stat, 0)
                   for serial in equipment_loadout(owner).values())

    def equipment_choices(slot):
        return [stack for stack in inventory["slots"]["equipment"]
                if equipment_is_unit(stack) and item_database[stack[0]]["slot"] == equipment_slot_type(slot)]

    def equipment_set(slot, serial, owner="nyra"):
        if slot not in dict(nyra_equipment_slots) or (owner != "nyra" and (owner not in squad_roles or not squad_editable())):
            return
        loadout = nyra_equipped if owner == "nyra" else squad_equipped.setdefault(owner, {})
        if slot == "bag" and owner == "nyra":
            if inventory_occupied("resources") > inventory_capacity_with_bag(equipment_stack(serial)):
                renpy.notify(_("Недостаточно места для смены сумки."))
                return
        if serial is None:
            loadout.pop(slot, None)
        else:
            stack = equipment_stack(serial)
            if not equipment_durability(stack) or item_database[stack[0]]["slot"] != equipment_slot_type(slot):
                return
            wearer = equipment_wearer(stack)
            if wearer is not None and wearer != owner:
                return
            for other_slot, equipped_serial in tuple(loadout.items()):
                if equipped_serial == serial:
                    del loadout[other_slot]
            loadout[slot] = serial
        player_sync_mana_capacity()
        renpy.retain_after_load()

    def equipment_wear(amount, allies=()):
        broken = []
        worn = tuple(nyra_equipped.values()) + tuple(serial for owner in allies for serial in equipment_loadout(owner).values())
        for serial in worn:
            condition = equipment_condition.get(serial, 0)
            if not condition:
                continue
            equipment_condition[serial] = max(0, condition - amount)
            if equipment_condition[serial] == 0:
                stack = equipment_stack(serial)
                if stack:
                    broken.append(renpy.translate_string(item_database[stack[0]]["name"]))
        if broken:
            player_sync_mana_capacity()
            notice = renpy.translate_string(_("Экипировка сломалась · {items}"))
            renpy.notify(notice.format(items=", ".join(broken)))
