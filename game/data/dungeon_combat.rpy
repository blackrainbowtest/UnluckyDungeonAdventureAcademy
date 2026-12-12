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

init python:
    def dungeon_show_enemy(monster_id, placement):
        tag = dungeon_enemy_sprite_tags[monster_id]
        renpy.show((tag,) + (renpy.get_attributes(tag) or ()), at_list=[placement])

    def dungeon_combat_stat(stat):
        return player_stat_value(stat) + combat_talent_bonuses.get(combat_buff, {}).get(stat, 0)

    def dungeon_turn_gap(speed):
        return max(40, 1000 // max(1, speed))

    def dungeon_combat_start_timeline():
        global combat_timeline, combat_enemy_turns, combat_first_strike
        global combat_staggered, combat_stance, combat_buff, combat_buff_turns, combat_used_ability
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

    def dungeon_next_actor(timeline):
        return "nyra" if timeline["nyra"] <= timeline["enemy"] else "enemy"

    def dungeon_advance_timeline(timeline, actor, action=None, brace=False):
        if actor == "nyra":
            gap = dungeon_turn_gap(dungeon_combat_stat("spd"))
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
        return (damage * 3 // 2 + 1 if critical else damage), critical

    def dungeon_player_heal():
        change_player_mp(-combat_heal_cost)
        before = player["hp"]
        change_player_hp(8 + 3 * dungeon_combat_stat("matk") // 2)
        return player["hp"] - before

    def dungeon_enemy_strike(charged):
        attack = combat_enemy["charged_attack"] if charged else combat_enemy["attack"]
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
