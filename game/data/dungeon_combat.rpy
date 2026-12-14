define combat_heal_cost = 10
define dungeon_dash_message = _("Быстрый рывок спасает Найру. Она уходит с добычей и 1 HP.")
define combat_physical_attacks = ("quick", "normal", "heavy")
define combat_enemy_short_names = {
    "slime": _("Слизень"),
    "beetle": _("Жук"),
    "cave_bat": _("Мышь"),
    "stone_guardian": _("Страж"),
    "cave_mimic": _("Мимик"),
}

define combat_talent_bonuses = {
    "damage": {"atk": 4, "vit": 3},
    "dodge": {"eva": 5, "spd": 3},
    "endurance": {"def": 4, "vit": 4},
}

default combat_timeline = None
default combat_enemy_turns = 0
default combat_first_strike = False
default combat_staggered = False
default combat_stance = None
default combat_buff = None
default combat_buff_turns = 0
default combat_used_ability = False
default combat_dash_day = None
default combat_player_effects = {}

define dungeon_part_names = {"arm": _("Рука"), "claw": _("Клешня"), "leg": _("Нога")}
define dungeon_effect_specs = {
    "poison": (_("Отравление"), 3, 3),
    "burn": (_("Ожог"), 2, 5),
    "slow": (_("Замедление"), 2, 0),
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

    def dungeon_enemy_image(monster_id):
        tag = dungeon_enemy_sprite_tag(monster_id)
        if monster_id == "cave_bat":
            return tag + " flying"
        if renpy.has_image((tag, "idle"), exact=True):
            return tag + " idle"
        return tag

    def dungeon_enemy_placeholder():
        return Fixed(
            Transform(Solid("#AF7CC7"), align=(0.5, 0.72), xysize=(284, 284)),
            Transform(Solid("#23172F"), align=(0.5, 0.72), xysize=(268, 268)),
            Text("?", size=180, bold=True, color="#E9B2FF", align=(0.5, 0.68)),
            xysize=(960, 1020),
        )

    def dungeon_show_enemy(monster_id, placement, guardian_attack=False):
        tag = dungeon_enemy_sprite_tag(monster_id)
        pose = "idle"
        if guardian_attack:
            pose = "heavy_attack"
        elif combat_enemy and combat_enemy.get("arm_hp") and not combat_arm_hp:
            pose = "arm_broken" if monster_id == "stone_guardian" else "part_broken"
        elif monster_id == "stone_guardian":
            pose = "neutral"
        image = tag + " " + pose if renpy.has_image((tag, pose), exact=True) else dungeon_enemy_image(monster_id)
        renpy.show(image, at_list=[placement])

    def dungeon_part_name(enemy):
        return dungeon_part_names[enemy.get("part", "arm")]

    def dungeon_combat_stat(stat):
        return player_stat_value(stat) + combat_talent_bonuses.get(combat_buff, {}).get(stat, 0)

    def dungeon_turn_gap(speed):
        return max(40, 1000 // max(1, speed))

    def dungeon_combat_start_timeline():
        global combat_timeline, combat_enemy_turns, combat_first_strike
        global combat_staggered, combat_stance, combat_buff, combat_buff_turns, combat_used_ability
        global combat_player_effects
        combat_enemy_turns = 0
        combat_first_strike = player_talent("stealth") == "silent_step"
        nyra_time = dungeon_turn_gap(player_stat_value("spd"))
        enemy_time = dungeon_turn_gap(combat_enemy.get("speed", 5))
        combat_timeline = {
            "nyra": min(nyra_time, enemy_time - 1) if combat_first_strike else nyra_time,
            "enemy": enemy_time,
        }
        combat_staggered = False
        combat_stance = None
        combat_buff = None
        combat_buff_turns = 0
        combat_used_ability = False
        combat_player_effects = {}

    def dungeon_next_actor(timeline):
        return "nyra" if timeline["nyra"] <= timeline["enemy"] else "enemy"

    def dungeon_advance_timeline(timeline, actor, action=None, brace=False):
        if actor == "nyra":
            speed_penalty = 3 if "shock" in combat_player_effects else (2 if "slow" in combat_player_effects else 0)
            speed = dungeon_combat_stat("spd") - speed_penalty
            gap = dungeon_turn_gap(speed)
            gap = gap * {"quick": 80, "heavy": 125}.get(action, 100) // 100
        else:
            gap = dungeon_turn_gap(combat_enemy.get("speed", 5))
        timeline[actor] += gap
        if brace:
            # A telegraphed blow always gives Nyra a chance to respond.
            timeline["enemy"] = max(timeline["enemy"], timeline["nyra"])

    def dungeon_turn_preview(count=5):
        timeline = combat_timeline.copy()
        order = []
        for index in range(count):
            actor = dungeon_next_actor(timeline)
            order.append(actor)
            dungeon_advance_timeline(timeline, actor)
        return order

    def dungeon_player_damage(action):
        global combat_first_strike
        critical = combat_first_strike
        combat_first_strike = False
        enemy = combat_enemy
        if action == "spell":
            change_player_mp(-training_spell_cost)
            power = 8 + 1.6 * dungeon_combat_stat("matk")
            mitigation = 0.8 * enemy.get("magic_defense", 0)
        else:
            attack = dungeon_combat_stat("atk")
            if action == "quick":
                power = 0.9 * attack + 0.45 * (dungeon_combat_stat("spd") + dungeon_combat_stat("eva"))
            elif action == "heavy":
                power = 2.15 * attack + 0.85 * dungeon_combat_stat("vit")
            else:
                power = 2.2 * attack
            mitigation = 0.8 * enemy["armor"] + 0.3 * enemy.get("endurance", 0)
            miss = enemy.get("evasion", 0) + {"quick": -12, "normal": 0, "heavy": 25}[action]
            if not critical and renpy.random.randrange(100) < max(0, min(85, miss)):
                return 0, False
        damage = max(1, int(power - mitigation))
        if combat_passive_selected("nyra") == "critical_hit":
            critical = combat_passive_roll("nyra", "critical_hit") or critical
        return (damage * 3 // 2 + 1 if critical else damage), critical

    def dungeon_player_heal():
        change_player_mp(-combat_heal_cost)
        before = player["hp"]
        change_player_hp(8 + 3 * dungeon_combat_stat("matk") // 2)
        return player["hp"] - before

    def dungeon_enemy_strike(charged):
        attack = combat_enemy["charged_attack"] if charged else combat_enemy["attack"]
        if combat_hp * 2 <= combat_enemy["hp"]:
            attack += combat_enemy.get("rage", 0)
        defense = dungeon_combat_stat("def")
        endurance = dungeon_combat_stat("vit")
        evasion = 5 + 3 * dungeon_combat_stat("eva") - combat_enemy.get("speed", 5)
        if combat_stance == "dodge":
            evasion += 28
        if renpy.random.randrange(100) < max(0, min(85, evasion)):
            return 0
        mitigation = 0.75 * defense + 0.35 * endurance
        if combat_stance == "guard":
            mitigation += 0.9 * defense + 0.65 * endurance
        return max(1, int(attack - mitigation))

    def dungeon_enemy_regenerate(monster_id):
        global combat_hp, combat_feedback
        restored = min(combat_enemy.get("regen", 0), combat_enemy["hp"] - combat_hp)
        if restored:
            combat_hp += restored
            dungeon_show_combat_number(restored, monster_id)
            combat_feedback += (dungeon_combat_note(_("Противник восстанавливает {hp} HP."), hp=restored),)

    def dungeon_enemy_choose_spell():
        spells = combat_enemy.get("spells", ())
        if "heal" in spells and combat_mp >= dungeon_enemy_spell_cost["heal"] and combat_hp * 2 <= combat_enemy["hp"]:
            return "heal"
        if "shock" in spells and combat_mp >= dungeon_enemy_spell_cost["shock"] and "shock" not in combat_player_effects:
            return "shock"
        return None

    def dungeon_enemy_cast(spell, monster_id):
        global combat_mp, combat_hp, combat_stance, combat_feedback
        combat_mp -= dungeon_enemy_spell_cost[spell]
        if spell == "heal":
            restored = min(combat_enemy["hp"] - combat_hp, 7 + combat_enemy["level"] * 2)
            combat_hp += restored
            dungeon_show_combat_number(restored, monster_id)
            combat_feedback += (dungeon_combat_note(_("Противник исцеляет себя на {hp} HP."), hp=restored),)
            return

        mitigation = dungeon_combat_stat("mdef") * (1.4 if combat_stance == "guard" else 0.9)
        damage = max(1, int(12 + combat_enemy["level"] * 1.5 - mitigation))
        combat_stance = None
        change_player_hp(-damage)
        combat_player_effects["shock"] = dungeon_effect_specs["shock"][1]
        dungeon_show_combat_number(-damage)
        combat_feedback += (dungeon_combat_note(_("Электрический удар наносит {damage} урона. Скорость Найры снижена на 3 на два хода."), damage=damage),)

    def dungeon_apply_enemy_effect():
        global combat_feedback
        effect = combat_enemy.get("effect")
        if effect == "drain":
            drained = min(4, player["mp"])
            if drained:
                change_player_mp(-drained)
                combat_feedback += (dungeon_combat_note(_("Противник поглощает {mp} MP."), mp=drained),)
        elif effect in dungeon_effect_specs:
            combat_player_effects[effect] = dungeon_effect_specs[effect][1]

    def dungeon_tick_player_effects():
        global combat_feedback
        for effect, turns in tuple(combat_player_effects.items()):
            name, _duration, damage = dungeon_effect_specs[effect]
            if damage:
                applied = min(player["hp"], damage)
                change_player_hp(-applied)
                dungeon_show_combat_number(-applied)
                combat_feedback += (dungeon_combat_note(_("{effect} наносит {damage} урона."),
                                    effect=renpy.translate_string(name), damage=applied),)
            if turns == 1:
                del combat_player_effects[effect]
            else:
                combat_player_effects[effect] = turns - 1

    def dungeon_combat_regenerate():
        before = player["hp"]
        change_player_hp(dungeon_combat_stat("vit") // 4 + daily_food_bonuses.get("combat_hp_regen", 0))
        change_player_mp(player_stat_value("mana") // 3)
        return player["hp"] - before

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
                    day01_sprite(monster_id, "neutral", enemy["name"], png_files,
                                 fallback=dungeon_enemy_placeholder()))
