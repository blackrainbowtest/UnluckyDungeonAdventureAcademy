# Pack keys are for the route owner. No substitution of enemies outside chapter I.
define bus_enemy_packs = {}
define bus_enemy_arenas = {}
define bus_enemy_ids = set()

init 5 python hide:
    def foe(key, name, role, size, level, hp, atk, armor, speed, material, fact, **skills):
        if key in dungeon_enemies:
            raise ValueError("Duplicate chapter enemy: " + key)
        bus_enemy_ids.add(key)
        dungeon_enemies[key] = dict(name=name, short_name=name, level=level, hp=hp,
            attack=atk, armor=armor, speed=speed, xp=0, gold=0, **skills)
        enemy_role_ids[key] = role
        enemy_footprints[key] = size
        dungeon_material_groups[key] = {material: dungeon_materials[material]["name"]}
        encyclopedia_monsters[key] = dict(
            rarity=_("Сюжетный"), rank="C" if skills.get("boss") else "D",
            facts={"basic": ("common", fact)})

    def encounter(key, arena, site, *members):
        bus_enemy_packs[key] = members
        bus_enemy_arenas[key] = arena
        bus_habitats[key] = site

    # Day 6
    foe("cultist_swordsman", _("Мечник культа"), "tank", (1,1), 3, 33, 13, 5, 6,
        "iron_ore", _("Держит переднюю линию. Перед сильным ударом отмечает цель."), heavy_percent=145)
    foe("cultist_mage", _("Маг культа"), "caster", (1,1), 3, 24, 10, 1, 6,
        "echo_stone", _("Поражает током из заднего ряда. Шок прерывает колдовство."),
        magic_attack=15, mp=6, spells=("shock",))
    foe("cultist_archer", _("Стрелок культа"), "swift", (1,1), 3, 25, 12, 2, 10,
        "spider_silk", _("Стреляет из второго ряда и замедляет цель."), effect="slow", depth_hint=1)
    encounter("cult_patrol", "bus_forest", _("Поляна обряда"),
              "cultist_swordsman", "cultist_mage", "cultist_archer")
