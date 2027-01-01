define combat_heal_cost = 10
define dungeon_dash_message = _("Быстрый рывок спасает Найру. Она уходит с добычей и 1 HP.")
define combat_physical_attacks = ("quick", "normal", "heavy")
define combat_talent_bonuses = {
    "damage": {"atk": 4, "vit": 3},
    "dodge": {"eva": 5, "spd": 3},
    "endurance": {"def": 4, "vit": 4},
}

default combat_dash_day = None

define dungeon_part_names = {"arm": _("Рука"), "claw": _("Клешня"), "leg": _("Нога")}
define dungeon_effect_specs = {
    "tentacles": (_("Щупальца мимика"), 1, 0),
    "daze": (_("Ошеломление"), 1, 0),
    "wet": (_("Промокание"),2,0),
    "bleed": (_("Кровотечение"),3,4),
    "freeze": (_("Заморозка"),1,0),
    "poison": (_("Отравление"), 3, 3),
    "burn": (_("Ожог · −10% атаки"), 2, 5),
    "slow": (_("Замедление"), 2, 0),
    "web": (_("Опутывание · −3 к скорости"), 2, 0),
    "shock": (_("Шок"), 2, 0),
    "armor_break": (_("Пробитая броня · −20% защиты"), 3, 0),
    "stun": (_("Оглушение"), 1, 0),
    "blind": (_("Ослепление"), 1, 0),
    "fear": (_("Страх · −25% урона"), 2, 0),
    "rally": (_("Боевой задор · +3 атаки"), 2, 0),
}
define dungeon_hard_spellbooks = {
    "mana_wisp": (20, ("heal", "shock")),
    "frost_crawler": (12, ("shock",)),
    "crystal_crab": (12, ("shock",)),
    "rootling": (16, ("heal",)),
    "sporecap": (16, ("heal",)),
    "cave_moth": (12, ("shock",)),
}
define dungeon_enemy_spell_cost = {"heal": 8, "shock": 6}

init python:
    def dungeon_enemy_sprite_tag(monster_id):
        return dungeon_enemy_sprite_tags.get(monster_id, "dungeon_enemy_" + monster_id)

    def dungeon_idle_facing(monster_id):
        # These two idle WebPs already face the party. Action frames face right.
        return 1.0 if monster_id in ("beetle", "stone_guardian") else -1.0

    def dungeon_enemy_image(monster_id):
        tag = dungeon_enemy_sprite_tag(monster_id)
        if monster_id == "cave_bat":
            return tag + " flying" if cave_bat_idle_available else tag
        if renpy.has_image((tag, "idle"), exact=True):
            return tag + " idle"
        # Resolve the same full-body artwork as the battle screen at display time.
        art = enemy_combat_art(monster_id)
        if art:
            return Transform(art, xzoom=dungeon_idle_facing(monster_id), xysize=(960, 1020), fit="contain")
        return tag if renpy.has_image(tag, exact=True) else dungeon_enemy_placeholder()

    def dungeon_enemy_placeholder():
        return Transform(missing_art, xysize=(500, 860), yalign=1.0)

    def dungeon_part_name(enemy):
        return dungeon_part_names[enemy.get("part", "arm")]

    def dungeon_turn_gap(speed):
        return max(40, 1000 // max(1, speed))

    def dungeon_attack_values(action, stat, armor, endurance, evasion, magic_defense, spell_bonus=0, accuracy=0):
        if action == "spell":
            return max(1, int(8 + 1.85 * stat("matk") + spell_bonus - 0.8 * magic_defense)), 0
        attack = stat("atk")
        if action == "quick":
            power = 0.9 * attack + 0.45 * (stat("spd") + stat("eva"))
        elif action == "heavy":
            power = 2.15 * attack + 0.85 * stat("vit")
        else:
            power = 2.0 * attack
        mitigation = 0.8 * armor + 0.3 * endurance
        miss = evasion + {"quick": -12, "normal": 0, "heavy": 25}[action] - accuracy
        return max(1, int(power - mitigation)), max(0, min(85, miss))

    def combat_attack_forecast(damage, miss, first_strike, actor_key):
        passive = combat_passive_selected(actor_key)
        critical = combat_passive_chance(actor_key, passive) if combat_passive_effect(actor_key, passive) == "critical" else 0
        return damage, 100 if first_strike else 100 - miss, 100 if first_strike else critical

    def dungeon_combat_note(pattern, **values):
        return renpy.translate_string(pattern).format(**values)

    def dungeon_try_emergency_dash():
        global combat_dash_day
        today = (game_calendar["month"], game_calendar["day"])
        if player_talent("stealth") != "quick_dash" or combat_dash_day == today:
            return False
        combat_dash_day = today
        change_player_hp(1 - player["hp"])
        return True

init 1 python hide:
    png_files = renpy.list_files()
    for monster_id, enemy in deep_cave_enemies.items():
        renpy.image(dungeon_enemy_sprite_tag(monster_id),
                    scene_sprite(monster_id, "neutral", enemy["name"], png_files,
                                 fallback_pose="combat"))

init python:
    def dungeon_enemy_stats(enemy_id, difficulty=1, route_risk=None, roster=None, hp_rate=None):
        enemy = dungeon_enemies[enemy_id].copy()
        base_level = chapter_enemy_level(enemy_id, enemy)
        level = player.get("level", 1)
        # One level per three gained by Nyra, with a hard ceiling per tier.
        bonus = min(2, max(0, level-base_level)//3)
        enemy["level"] = base_level + bonus + max(0,difficulty-1) + (route_risk or 0)
        if training_run is not None:
            enemy["level"] = base_level
        if difficulty == 3 and enemy_id in dungeon_hard_spellbooks:
            enemy["mp"], enemy["spells"] = dungeon_hard_spellbooks[enemy_id]
        enemy["xp"] = encounter_reward(enemy.get("xp", training_victory_xp), enemy["level"], base_level)
        enemy["gold"] = encounter_reward(enemy.get("gold", training_gold_range[0]), enemy["level"], base_level)
        for field,bonus in (("xp","experience_bonus"),("gold","gold_bonus")):
            enemy[field] = round(enemy[field]*(1+equipment_bonus(bonus)/100.))
        # Only part of the new level gap adds HP before tier multipliers.
        original_hp = enemy["hp"]
        enemy_apply_growth(enemy_id,enemy,dungeon_enemies[enemy_id]["level"],difficulty,route_risk or 0)
        if base_level > dungeon_enemies[enemy_id]["level"]:
            enemy["hp"] = original_hp + (enemy["hp"]-original_hp) // 3
        if roster is None:
            roster = squad_members
            if training_run is None and enemy_id != "vishap":
                hp_rate = encounter_hp_rate(roster,difficulty)
        return chapter_enemy_power(enemy_id, adapt_enemy(enemy, roster, hp_rate))

    def dungeon_enemy_damage(enemy, bypass=False, charged=False):
        if bypass:
            return max(1, enemy["attack"] // 2 - player_stat_value("eva"))
        attack = enemy["charged_attack"] if charged else enemy["attack"]
        return max(1, attack - player_stat_value("def"))

define dungeon_enemy_sprite_tags = {
    "slime": "training_slime_sprite",
    "beetle": "training_beetle_sprite",
    "cave_bat": "starter_cave_bat",
    "stone_guardian": "starter_cave_guardian",
    "cave_mimic": "starter_cave_mimic",
}
