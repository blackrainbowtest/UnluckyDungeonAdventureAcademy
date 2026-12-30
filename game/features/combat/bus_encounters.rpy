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

    # Day 7
    foe("cursed_miner", _("Проклятый шахтёр"), "brute", (1,1), 3, 37, 14, 3, 6,
        "iron_ore", _("Удар кирки ослабляет броню. Защитите отмеченного бойца."),
        effect="armor_break", heavy_percent=150)
    foe("ore_elemental", _("Рудный элементаль"), "tank", (2,2), 4, 59, 16, 7, 6,
        "obsidian", _("Занимает четыре клетки. Отмечает цель перед сокрушительным ударом."),
        charged_attack=27)
    encounter("mine_supports", "bus_mine", _("Шахтный тоннель"), "cursed_miner")
    encounter("mine_blockage", "bus_mine", _("Шахтный тоннель"), "ore_elemental", "cursed_miner")

    # Day 8: only the reaching shoots and the decoy reflections are targets.
    foe("predatory_plant", _("Побег хищного растения"), "sustain", (2,1), 4, 38, 13, 3, 7,
        "soft_resin", _("Подрежьте побеги, чтобы переплести изгородь. Корни останутся целы."),
        regen=2, effect="slow")
    foe("glass_ray", _("Отражение стеклянного ската"), "swift", (2,1), 4, 30, 13, 2, 9,
        "echo_stone", _("Разбейте отражения. Живые скаты уйдут за светом зеркала."),
        evasion=9, effect="drain")
    encounter("garden_shoots", "bus_greenhouse", _("Оранжерея"), "predatory_plant", "predatory_plant")
    encounter("mirror_rays", "bus_observatory", _("Обсерватория"), "glass_ray", "glass_ray")

    # Day 9
    foe("blacktail_scout", _("Разведчик «Чёрного хвоста»"), "swift", (1,1), 4, 27, 13, 2, 11,
        "spider_silk", _("Заходит с тыла и замедляет бойца."), depth_hint=2, effect="slow")
    foe("blacktail_assassin", _("Ассасин «Чёрного хвоста»"), "swift", (1,1), 4, 37, 14, 3, 10,
        "black_flint", _("Оставляет кровоточащие раны. Быстрые удары надёжнее против уклонения."),
        effect="bleed", evasion=10)
    foe("blacktail_heavy", _("Тяжеловес «Чёрного хвоста»"), "tank", (2,1), 4, 64, 17, 6, 7,
        "iron_ore", _("Прикрывает стрелка. Перед тяжёлым ударом выбирает цель."), charged_attack=28)
    encounter("roof_rope", "bus_roof", _("Крыша автобуса"), "blacktail_assassin", "blacktail_scout")
    encounter("roof_beam", "bus_roof", _("Крыша автобуса"), "blacktail_heavy", "blacktail_assassin")

    # Day 11: no living dog in the formation.
    foe("shade_hound_alpha", _("Тень вожака гончих"), "brute", (3,1), 5, 48, 16, 4, 8,
        "echo_stone", _("Отделившаяся тень пугает бойцов. Удар по тени не ранит пса."),
        effect="fear", rage=3)
    encounter("shelter_shadows", "bus_shelter", _("Коридор приюта"),
              "shade_hound_alpha", "shade_hound", "shade_hound")

    # Day 12: alternate encounters, never two sequential bosses.
    foe("ghost_passenger", _("Призрачный пассажир"), "swift", (1,1), 5, 37, 14, 2, 9,
        "echo_stone", _("Вытягивает ману прикосновением."), depth_hint=1, effect="drain")
    foe("possessed_guard", _("Одержимый стражник"), "tank", (1,1), 5, 41, 15, 5, 6,
        "iron_ore", _("Встаёт впереди и разбивает защиту."), effect="armor_break")
    foe("cult_leader", _("Глава культа"), "caster", (1,1), 5, 54, 15, 4, 7,
        "silver_wire", _("Кастует разряд из тыла. Шок лишает его возможности колдовать."),
        magic_attack=18, spells=("shock",), mp=9, boss=True)
    foe("ghost_conductor", _("Призрачный кондуктор"), "guardian", (2,2), 5, 65, 17, 5, 8,
        "echo_stone", _("Перед тяжёлым ударом отмечает пассажира. Защитите цель."),
        charged_attack=29, boss=True)
    encounter("depot_cult", "bus_depot", _("Ремонтный цех депо"), "cult_leader", "possessed_guard")
    encounter("depot_loop", "bus_depot", _("Внутренний зал депо"), "ghost_conductor", "ghost_passenger")

# Dedicated plates take precedence over matching location art. No random variants.
define bus_arena_sources = {
    "bus_forest": "forest_ritual",
    "bus_mine": "guild_mine_tunnel",
    "bus_greenhouse": "greenhouse",
    "bus_observatory": "observatory",
    "bus_roof": "forest_bus_roof",
    "bus_shelter": "orphanage_corridor",
    "bus_depot": "old_depot_hall",
    "bus_vishap": "vishap_lair",
}

init python:
    def bus_battle_art(kind):
        plate = "images/locations/battle/{}.webp".format(kind)
        if renpy.loadable(plate):
            return plate
        source = "images/locations/" + bus_arena_sources[kind]
        if kind not in ("bus_mine", "bus_depot", "bus_vishap"):
            period = source + "_" + game_calendar["time_of_day"] + ".webp"
            if renpy.loadable(period):
                return period
        return source + ".webp"

# Keep the combatants distinguishable while the art team supplies individual frames.
define bus_role_symbols = {
    "brute": "atk", "tank": "def", "swift": "spd", "caster": "matk",
    "guardian": "mdef", "sustain": "vit",
}

init python:
    def bus_enemy_symbol(key):
        return "images/ui/combat/stats/" + bus_role_symbols[enemy_role_ids[key]] + ".webp"
