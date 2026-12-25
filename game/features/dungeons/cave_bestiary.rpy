# Material rolls select one eligible entry for this species.
define -1 dungeon_material_groups = {
    "silk_spider": dict(spider_silk=_("Паучий шёлк"),silk_cocoon=_("Шёлковый кокон"),cave_hair=_("Паучья щетина")),
    "forest_queen": dict(spider_eye=_("Паучий глаз"),venom_gland=_("Ядовитая железа"),spider_fang=_("Паучье жало")),
    "sewer_weaver": dict(spider_silk=_("Паучий шёлк"),silver_wire=_("Серебряная проволока")),
    "shade_hound": dict(echo_stone=_("Камень эха"),bat_fang=_("Клык мыши")),
    "vishap": dict(ember_scale=_("Огненная чешуя"),fire_opal=_("Огненный опал")),
    "slime": {
        "slime_gel": _("Слизистый гель"),
        "acid_salt": _("Кислотная соль"),
        "slime_core": _("Ядро слизи"),
        "clear_membrane": _("Прозрачная мембрана"),
        "soft_resin": _("Мягкая смола"),
        "living_drop": _("Живая капля"),
    },
    "beetle": {
        "chitin": _("Хитин"),
        "beetle_shell": _("Панцирь жука"),
        "beetle_horn": _("Рог жука"),
        "beetle_wax": _("Воск жука"),
        "obsidian": _("Обсидиан"),
        "black_flint": _("Чёрный кремень"),
    },
    "cave_bat": {
        "bat_membrane": _("Перепонка мыши"),
        "bat_fang": _("Клык мыши"),
        "bat_fur": _("Мех летучей мыши"),
        "echo_stone": _("Камень эха"),
        "phosphor_dust": _("Фосфорная пыль"),
        "guano": _("Гуано"),
    },
    "stone_guardian": {
        "iron_ore": _("Железная руда"),
        "stone": _("Камень"),
        "granite": _("Гранит"),
        "guardian_core": _("Ядро стража"),
        "rune_shard": _("Осколок руны"),
        "iron_ingot": _("Железный слиток"),
    },
    "cave_mimic": {
        "wood": _("Древесина"),
        "brass_hinge": _("Латунная петля"),
        "mimic_tooth": _("Зуб мимика"),
        "lock_spring": _("Пружина замка"),
        "worn_leather": _("Потёртая кожа"),
        "silver_wire": _("Серебряная проволока"),
    },
    "venom_spider": {
        "spider_silk": _("Паучий шёлк"),
        "venom_gland": _("Ядовитая железа"),
        "spider_eye": _("Паучий глаз"),
        "silk_cocoon": _("Шёлковый кокон"),
        "spider_fang": _("Паучье жало"),
        "cave_hair": _("Паучья щетина"),
    },
    "ember_lizard": {
        "ember_scale": _("Огненная чешуя"),
        "ember_gland": _("Огненная железа"),
        "cinder_bone": _("Угольная кость"),
        "sulfur": _("Сера"),
        "charcoal": _("Древесный уголь"),
        "fire_opal": _("Огненный опал"),
    },
    "cave_moth": {
        "moth_wing": _("Крыло мотылька"),
        "moth_powder": _("Пыльца мотылька"),
        "moonstone": _("Лунный камень"),
        "silver_thread": _("Серебряная нить"),
        "fine_down": _("Тонкий пух"),
        "moth_antenna": _("Усик мотылька"),
    },
    "moss_slug": {
        "moss": _("Пещерный мох"),
        "peat": _("Торф"),
        "slick_gel": _("Скользкий гель"),
        "wet_clay": _("Влажная глина"),
        "limestone": _("Известняк"),
        "algae_fiber": _("Волокно водорослей"),
    },
    "cave_rat": {
        "rat_hide": _("Крысиная шкура"),
        "rat_tail": _("Крысиный хвост"),
        "rat_whisker": _("Крысиный ус"),
        "bone_fragment": _("Костяной осколок"),
        "rough_twine": _("Грубая бечёвка"),
        "discarded_nail": _("Старый гвоздь"),
    },
    "rootling": {
        "ash_wood": _("Древесина ясеня"),
        "root_fiber": _("Корневое волокно"),
        "amber": _("Янтарь"),
        "tree_sap": _("Древесный сок"),
        "ironbark": _("Железная кора"),
        "deep_seed": _("Подземное семя"),
    },
    "frost_crawler": {
        "frost_scale": _("Морозная чешуя"),
        "ice_quartz": _("Ледяной кварц"),
        "blue_clay": _("Синяя глина"),
        "frost_gland": _("Морозная железа"),
        "snow_crystal": _("Снежный кристалл"),
        "cold_iron": _("Холодное железо"),
    },
    "crystal_crab": {
        "lapis_lazuli": _("Лазурит"),
        "quartz": _("Кварц"),
        "amethyst": _("Аметист"),
        "crystal_claw": _("Хрустальная клешня"),
        "calcite": _("Кальцит"),
        "salt_crystal": _("Кристалл соли"),
    },
    "mana_wisp": {
        "mana_dust": _("Пыль маны"),
        "wisp_core": _("Ядро светляка"),
        "ghost_glass": _("Призрачное стекло"),
        "silver_ore": _("Серебряная руда"),
        "mica": _("Слюда"),
        "spark_fragment": _("Осколок искры"),
    },
    "sporecap": {
        "fungal_spores": _("Грибные споры"),
        "fungal_cap": _("Грибная шляпка"),
        "mycelium": _("Грибница"),
        "toxic_pollen": _("Ядовитая пыльца"),
        "fungal_fiber": _("Грибное волокно"),
        "glow_lichen": _("Светящийся лишайник"),
    },
    "basalt_construct": {
        "basalt": _("Базальт"),
        "mithril_ore": _("Мифриловая руда"),
        "mithril_ingot": _("Мифриловый слиток"),
        "golem_rivet": _("Заклёпка голема"),
        "black_marble": _("Чёрный мрамор"),
        "lodestone": _("Магнитный камень"),
    },
    "ash_salamander": {
        "ash_scale": _("Пепельная чешуя"),
        "magma_pearl": _("Магмовая жемчужина"),
        "pumice": _("Пемза"),
        "fire_ruby": _("Огненный рубин"),
        "magma_ash": _("Вулканический пепел"),
        "molten_glass": _("Вулканическое стекло"),
    },
    "blade_stalker": {
        "stalker_claw": _("Коготь охотника"),
        "shadow_hide": _("Теневая шкура"),
        "onyx": _("Оникс"),
        "darksteel": _("Тёмная сталь"),
        "stalker_tendon": _("Сухожилие охотника"),
        "shadow_silk": _("Теневой шёлк"),
    },
    "acid_centipede": {
        "acid_chitin": _("Кислотный хитин"),
        "acid_venom": _("Кислотный яд"),
        "centipede_leg": _("Нога многоножки"),
        "malachite": _("Малахит"),
        "verdigris": _("Медная патина"),
        "corrosive_crystal": _("Едкий кристалл"),
    },
}

define -1 dungeon_materials = {
    item_id: {
        "name": name,
        "description": _("Материал для ремесла, добытый в подземелье."),
        "type": "resource", "rarity": "rare", "max_stack": 50,
        "icons": {"small": "images/items/small/" + item_id + ".webp"},
    }
    for group in dungeon_material_groups.values() for item_id, name in group.items()
}

define deep_cave_enemies = {
    "venom_spider": {
        "name": _("Ядовитый паук"), "short_name": _("Паук"), "depth": 1, "level": 2,
        "hp": 26, "attack": 13, "armor": 1, "speed": 9, "evasion": 9,
        "xp": 10, "gold": 9, "effect": "poison", "aggressive": True,
    },
    "ember_lizard": {
        "name": _("Угольная ящерица"), "short_name": _("Ящерица"), "depth": 1, "level": 2,
        "hp": 30, "attack": 13, "armor": 2, "speed": 6, "evasion": 7,
        "xp": 10, "gold": 12, "effect": "burn",
    },
    "cave_moth": {
        "name": _("Сумеречный мотылёк"), "short_name": _("Мотылёк"), "depth": 1, "level": 2,
        "hp": 22, "attack": 12, "armor": 0, "speed": 10, "evasion": 32,
        "xp": 9, "gold": 9, "effect": "slow",
    },
    "moss_slug": {
        "name": _("Моховой слизень"), "short_name": _("Слизень"), "depth": 1, "level": 2,
        "hp": 34, "attack": 12, "armor": 2, "speed": 4, "evasion": 0,
        "xp": 9, "gold": 10, "regen": 3,
    },
    "cave_rat": {
        "name": _("Серый падальщик"), "short_name": _("Падальщик"), "depth": 1, "level": 2,
        "hp": 24, "attack": 13, "armor": 0, "speed": 8, "evasion": 14,
        "xp": 9, "gold": 8, "rage": 4,
    },
    "rootling": {
        "name": _("Корневик"), "short_name": _("Корневик"), "depth": 2, "level": 3,
        "hp": 36, "attack": 15, "armor": 3, "speed": 5, "evasion": 0,
        "xp": 12, "gold": 15, "regen": 4,
    },
    "frost_crawler": {
        "name": _("Морозный ползун"), "short_name": _("Ползун"), "depth": 2, "level": 3,
        "hp": 33, "attack": 14, "armor": 3, "speed": 6, "evasion": 8,
        "xp": 12, "gold": 15, "effect": "slow",
    },
    "crystal_crab": {
        "name": _("Хрустальный краб"), "short_name": _("Краб"), "depth": 2, "level": 3,
        "hp": 43, "attack": 16, "armor": 7, "speed": 5, "evasion": 0,
        "xp": 14, "gold": 16, "charged_attack": 28, "arm_hp": 10, "part": "claw",
    },
    "mana_wisp": {
        "name": _("Манный светляк"), "short_name": _("Светляк"), "depth": 2, "level": 3,
        "hp": 26, "attack": 13, "armor": 0, "speed": 8, "evasion": 18,
        "xp": 12, "gold": 15, "effect": "drain", "magic_defense": 6,
    },
    "sporecap": {
        "name": _("Споровик"), "short_name": _("Споровик"), "depth": 2, "level": 3,
        "hp": 34, "attack": 14, "armor": 2, "speed": 5, "evasion": 0,
        "xp": 11, "gold": 14, "effect": "poison", "regen": 2,
    },
    "basalt_construct": {
        "name": _("Базальтовый голем"), "short_name": _("Голем"), "depth": 3, "level": 4,
        "hp": 54, "attack": 17, "armor": 8, "speed": 4, "evasion": 0,
        "xp": 17, "gold": 20, "charged_attack": 35, "arm_hp": 12, "part": "leg",
    },
    "ash_salamander": {
        "name": _("Пепельная саламандра"), "short_name": _("Саламандра"), "depth": 3, "level": 4,
        "hp": 42, "attack": 16, "armor": 3, "speed": 7, "evasion": 10,
        "xp": 15, "gold": 18, "effect": "burn", "charged_attack": 27,
    },
    "blade_stalker": {
        "name": _("Теневой охотник"), "short_name": _("Охотник"), "depth": 3, "level": 4,
        "hp": 34, "attack": 15, "armor": 2, "speed": 9, "evasion": 28,
        "xp": 15, "gold": 18, "rage": 5, "aggressive": True,
    },
    "acid_centipede": {
        "name": _("Кислотная многоножка"), "short_name": _("Многоножка"), "depth": 3, "level": 4,
        "hp": 41, "attack": 15, "armor": 3, "speed": 8, "evasion": 12,
        "xp": 15, "gold": 18, "effect": "poison", "charged_attack": 28, "arm_hp": 10, "part": "leg", "aggressive": True,
    },
}

define deep_cave_encyclopedia = {
    enemy_id: {
        "rarity": (_("Обычный"), _("Необычный"), _("Редкий"))[enemy["depth"] - 1],
        "rank": ("D", "C", "B")[enemy["depth"] - 1],
        "facts": {"basic": ("common", None)},
    }
    for enemy_id, enemy in deep_cave_enemies.items()
}
