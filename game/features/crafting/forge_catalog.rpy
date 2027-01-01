define forge_art = "images/ui/forge/"

define forge_new_materials = {
    "brushwood": (_("Хворост"), "common", 5),
    "fire_slime": (_("Огненная слизь"), "epic", 390),
    "dragon_claw": (_("Коготь дракона"), "legendary", 2200),
    "copper_ingot": (_("Медный слиток"), "common", 20),
    "leather_strip": (_("Кожаная полоска"), "common", 8),
    "linen_cloth": (_("Льняная ткань"), "common", 9),
    "bronze_ingot": (_("Бронзовый слиток"), "uncommon", 54),
    "blue_steel_ingot": (_("Слиток синей стали"), "rare", 180),
    "gold_ingot": (_("Золотой слиток"), "epic", 550),
}

define forge_material_rank_groups = {
    "common": ("slime_gel", "clear_membrane", "soft_resin", "chitin", "beetle_wax", "bat_fur", "guano", "iron_ore", "stone", "granite", "wood", "worn_leather", "sulfur", "charcoal", "moss", "peat", "wet_clay", "limestone", "rat_hide", "rat_tail", "rough_twine", "discarded_nail", "ash_wood", "root_fiber", "tree_sap", "fungal_cap", "mycelium", "fungal_fiber"),
    "rare": ("guardian_core", "rune_shard", "fire_opal", "moonstone", "ironbark", "deep_seed", "cold_iron", "lapis_lazuli", "amethyst", "crystal_claw", "mana_dust", "ghost_glass", "silver_ore", "spark_fragment", "glow_lichen", "lodestone", "magma_pearl", "onyx", "shadow_hide", "acid_venom"),
    "epic": ("wisp_core", "mithril_ore", "mithril_ingot", "fire_ruby", "darksteel", "shadow_silk", "corrosive_crystal"),
}
define forge_material_rank = {item_id: rank for rank, items in forge_material_rank_groups.items() for item_id in items}
define forge_material_values = {"common": 9, "uncommon": 42, "rare": 165, "epic": 480, "legendary": 2000}
define forge_existing_materials = {
    "wood": ("common", 7), "charcoal": ("common", 12),
    "iron_ingot": ("uncommon", 38), "silver_ore": ("rare", 172),
    "mithril_ingot": ("epic", 620),
}
define forge_material_items = {
    **{item_id: dict(item, rarity=forge_existing_materials.get(item_id, (forge_material_rank.get(item_id, "uncommon"), 0))[0],
                     value=forge_existing_materials[item_id][1] if item_id in forge_existing_materials
                     else forge_material_values[forge_material_rank.get(item_id, "uncommon")], craft_material=True)
       for item_id, item in dungeon_materials.items()},
    **{item_id: dict(name=row[0], type="resource", max_stack=50, rarity=row[1], value=row[2], craft_material=True,
                     icons={"small": "images/items/small/" + item_id + ".webp"})
       for item_id, row in forge_new_materials.items()},
}

define forge_supply_ids = (
    "slime_gel", "mana_dust", "silver_ore", "blue_steel_ingot", "mithril_ingot",
    "brushwood", "wood", "charcoal", "fire_slime", "worn_leather", "leather_strip",
    "linen_cloth", "rough_twine", "root_fiber", "soft_resin", "fine_down", "stone",
    "copper_ore", "tin_ore", "iron_ore", "copper_ingot", "iron_ingot", "bronze_ingot", "quartz", "chitin",
)

define forge_tools = {
    "basic_hammer": (_("Простой молот"), 12),
    "basic_tongs": (_("Простые щипцы"), 8),
    "steel_hammer": (_("Стальной молот"), 30),
    "steel_tongs": (_("Стальные щипцы"), 24),
    "heat_anvil": (_("Жаростойкая наковальня"), 55),
}

# Fuel, minimum quantity, required tools, and points for a guaranteed result.
define forge_tiers = {
    "common": ("brushwood", 1, ("basic_hammer", "basic_tongs"), 40),
    "uncommon": ("wood", 1, ("basic_hammer", "basic_tongs"), 58),
    "rare": ("wood", 2, ("basic_hammer", "basic_tongs"), 80),
    "epic": ("charcoal", 2, ("steel_hammer", "steel_tongs"), 108),
    "mythical": ("fire_slime", 4, ("steel_hammer", "steel_tongs", "heat_anvil"), 155),
    "legendary": ("fire_slime", 3, ("steel_hammer", "steel_tongs", "heat_anvil"), 142),
}

# Each recipe names its predecessor, then (ingredient, quantity) pairs.
define forge_recipes = {
    "gear_leather_helm": (None, (("worn_leather", 2), ("leather_strip", 1), ("rough_twine", 1))),
    "gear_padded_shoulders": (None, (("linen_cloth", 2), ("leather_strip", 1), ("fine_down", 1))),
    "gear_grip_gloves": (None, (("worn_leather", 1), ("leather_strip", 2), ("root_fiber", 1))),
    "gear_training_vest": (None, (("linen_cloth", 2), ("worn_leather", 1), ("rough_twine", 1))),
    "gear_travel_trousers": (None, (("linen_cloth", 2), ("rough_twine", 2), ("root_fiber", 1))),
    "gear_soft_boots": (None, (("worn_leather", 2), ("rough_twine", 1), ("leather_strip", 1))),
    "gear_iron_sword": (None, (("iron_ingot", 2), ("wood", 1), ("leather_strip", 1))),
    "gear_light_rapier": (None, (("iron_ingot", 1), ("copper_ingot", 1), ("worn_leather", 1))),
    "gear_buckler": (None, (("wood", 2), ("copper_ingot", 1), ("leather_strip", 1))),
    "gear_quartz_amulet": (None, (("quartz", 1), ("copper_ingot", 1), ("rough_twine", 1))),
    "gear_copper_ring": (None, (("copper_ingot", 1), ("stone", 1), ("soft_resin", 1))),
    "gear_iron_ring": (None, (("iron_ingot", 1), ("stone", 1), ("charcoal", 1))),
    "gear_travel_cloak": (None, (("linen_cloth", 2), ("rough_twine", 1), ("fine_down", 1))),
    "gear_canvas_bag": (None, (("linen_cloth", 2), ("worn_leather", 1), ("rough_twine", 1))),
    "gear_bronze_helm": ("gear_leather_helm", (("bronze_ingot", 2), ("worn_leather", 1), ("iron_ore", 1))),
    "gear_ranger_boots": ("gear_soft_boots", (("worn_leather", 2), ("ironbark", 1), ("leather_strip", 1))),
    "gear_silver_buckler": ("gear_buckler", (("silver_ore", 1), ("bronze_ingot", 2), ("soft_resin", 1))),
    "gear_hunters_gloves": ("gear_grip_gloves", (("chitin", 2), ("worn_leather", 1), ("spider_silk", 1))),
    "gear_bronze_sword": ("gear_iron_sword", (("bronze_ingot", 2), ("iron_ore", 1), ("leather_strip", 1))),
    "gear_bronze_charm": ("gear_quartz_amulet", (("bronze_ingot", 1), ("amber", 1), ("rough_twine", 1))),
    "gear_bronze_ring": ("gear_copper_ring", (("bronze_ingot", 1), ("amber", 1), ("soft_resin", 1))),
    "gear_ranger_cloak": ("gear_travel_cloak", (("linen_cloth", 2), ("spider_silk", 1), ("fine_down", 1))),
    "gear_leather_pack": ("gear_canvas_bag", (("worn_leather", 3), ("bronze_ingot", 1), ("rough_twine", 1))),
    "gear_bronze_vest": ("gear_training_vest", (("bronze_ingot", 2), ("linen_cloth", 1), ("leather_strip", 1))),
    "gear_leather_legs": ("gear_travel_trousers", (("worn_leather", 2), ("bronze_ingot", 1), ("root_fiber", 1))),
    "gear_bronze_shoulders": ("gear_padded_shoulders", (("bronze_ingot", 2), ("leather_strip", 1), ("linen_cloth", 1))),
    "gear_azure_rapier": ("gear_bronze_sword", (("blue_steel_ingot", 2), ("lapis_lazuli", 1), ("silver_wire", 1))),
    "gear_sapphire_ring": ("gear_bronze_ring", (("blue_steel_ingot", 1), ("lapis_lazuli", 1), ("silver_wire", 1))),
    "gear_watch_cloak": ("gear_ranger_cloak", (("spider_silk", 2), ("silver_thread", 1), ("moonstone", 1))),
    "gear_prospectors_pack": ("gear_leather_pack", (("worn_leather", 3), ("blue_steel_ingot", 1), ("spider_silk", 1))),
    "gear_quartz_charm": ("gear_bronze_charm", (("ice_quartz", 1), ("blue_steel_ingot", 1), ("silver_wire", 1))),
    "gear_blue_vest": ("gear_bronze_vest", (("blue_steel_ingot", 2), ("chitin", 2), ("leather_strip", 1))),
    "gear_blue_legs": ("gear_leather_legs", (("blue_steel_ingot", 2), ("spider_silk", 1), ("linen_cloth", 1))),
    "gear_blue_shoulders": ("gear_bronze_shoulders", (("blue_steel_ingot", 2), ("crystal_claw", 1), ("leather_strip", 1))),
    "gear_basalt_vest": ("gear_blue_vest", (("basalt", 2), ("mithril_ingot", 1), ("guardian_core", 1))),
    "gear_ember_amulet": ("gear_quartz_charm", (("fire_ruby", 1), ("mithril_ingot", 1), ("ember_scale", 2))),
    "gear_moonweave_legs": ("gear_blue_legs", (("shadow_silk", 2), ("moonstone", 1), ("silver_thread", 1))),
    "gear_obsidian_shoulders": ("gear_blue_shoulders", (("obsidian", 2), ("darksteel", 1), ("mithril_ingot", 1))),
    "gear_darksteel_rapier": ("gear_azure_rapier", (("darksteel", 2), ("mithril_ingot", 1), ("guardian_core", 1))),
    "gear_moonweave_cloak": ("gear_watch_cloak", (("shadow_silk", 2), ("moonstone", 1), ("ghost_glass", 1))),
    "gear_ember_ring": ("gear_sapphire_ring", (("mithril_ingot", 1), ("fire_ruby", 1), ("fire_opal", 1))),
    "gear_dragonstar": ("gear_starblade", (("dragon_claw", 2), ("gold_ingot", 3))),
    "gear_starblade": ("gear_darksteel_rapier", (("gold_ingot", 2), ("dragon_claw", 1), ("wisp_core", 1))),
    "gear_suncrest_amulet": ("gear_ember_amulet", (("gold_ingot", 2), ("magma_pearl", 1), ("fire_ruby", 1))),
    "gear_nightmantle": ("gear_moonweave_cloak", (("shadow_silk", 3), ("gold_ingot", 1), ("dragon_claw", 1))),
    "gear_echo_ring": ("gear_ember_ring", (("gold_ingot", 1), ("wisp_core", 1), ("echo_stone", 2))),
}

define alchemy_recipes = {
    "health_potion": (("slime_gel", 1), ("peppermint", 1)),
    "mana_potion": (("mana_dust", 1), ("peppermint", 1)),
    "energy_drink": (("honey", 1), ("lemon", 1), ("root_fiber", 1)),
}

define forge_group_titles = {
    "common": _("Обычные"),
    "uncommon": _("Необычные"),
    "rare": _("Редкие"),
    "epic": _("Эпические"),
    "legendary": _("Легендарные"),
    "mythical": _("Мифические"),
}

# Номера точек по часовой стрелке, 0 вверху. Повторный путь по линии разрешён.
define alchemy_symbols = {
    "health_potion": (_("Треугольник"), (0, 4, 8, 0)),
    "mana_potion": (_("Стрелка"), (6, 0, 2, 0, 10)),
    "energy_drink": (_("Молния"), (1, 9, 3, 7)),
}

define alchemy_variants = {
    "rose": ("health_potion", _("Розовый настой")),
    "mist": ("mana_potion", _("Лунный настой")),
    "spark": ("energy_drink", _("Искра")),
}
init 1 python:
    alchemy_recipes.update({
        "rose": (("slime_gel",1),("peppermint",1),("honey",1)),
        "mist": (("mana_dust",1),("peppermint",1),("lemon",1)),
        "spark": (("honey",1),("lemon",1),("root_fiber",1),("peppermint",1)),
    })
    alchemy_symbols.update({
        "rose": (_("Ромб"),(0,3,6,9,0)),
        "mist": (_("Звезда"),(0,5,10,2,7,0)),
        "spark": (_("Зигзаг"),(0,9,3,8,5)),
    })

define master_glyphs = {
    "heart": (_("Сердце рябины"), (0,5,10,3,8,1,6,0), "hp"),
    "tide": (_("Прилив"), (0,4,9,1,7,11,5,0), "mp"),
    "clock": (_("Песочные часы"), (0,2,8,10,4,6,0), "time"),
    "thorn": (_("Терновый венец"), (0,5,2,7,4,9,6,11,8,0), "hp"),
    "sky": (_("Полярная ночь"), (0,7,2,9,4,11,6,1,8,3,0), "mp"),
    "coil": (_("Вечный узел"), (0,3,10,1,8,11,4,7,0), "time"),
}
init 2 python:
    for glyph_id, glyph_data in master_glyphs.items():
        alchemy_symbols[glyph_id] = glyph_data[:2]
