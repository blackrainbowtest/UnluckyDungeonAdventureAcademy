#   ____  ____  _     ___ _____ ____  _   _    _    ____  ____    ____ _____ _   _ ____ ___ ___
#  / ___||  _ \| |   |_ _|_   _/ ___|| | | |  / \  |  _ \|  _ \  / ___|_   _| | | |  _ \_ _/ _ \
#  \___ \| |_) | |    | |  | | \___ \| |_| | / _ \ | |_) | | | | \___ \ | | | | | | | | | | | | |
#   ___) |  __/| |___ | |  | |  ___) |  _  |/ ___ \|  _ <| |_| |  ___) || | | |_| | |_| | | |_| |
#  |____/|_|   |_____|___| |_| |____/|_| |_/_/   \_\_| \_\____/  |____/ |_|  \___/|____/___\___/

# /* ******************************************************************************************************** */
# /*                                                                                                          */
# /*   File: C:\renpy\games\UnluckyDungeonAdventureAcademy\game\data\player.rpy                               */
# /*                                                        /\_/\                                             */
# /*                                                       ( •.• )                                            */
# /*   By: unluckydungeonadventure.gmail.com                > ^ <                                             */
# /*                                                                                                          */
# /*   Created: 2026/11/26 22:32:29 by UDA                                                                    */
# /*   Updated: 2026/11/26 22:32:29 by UDA                                                                    */
# /*                                                                                                          */
# /* ******************************************************************************************************** */


# game/data/player.rpy

# game/data/player.rpy

define player_start_max_hp = 100
define player_start_max_mp = 50
define player_first_level_xp = 60
define player_level_xp_step = 20
define player_level_stat_points = 2

default player = {
    "name": "",
    "age": 18,
    "avatar": "nyra_01",
    "level": 1,
    "exp": 0,
    "hp": player_start_max_hp,
    "max_hp": player_start_max_hp,
    "mp": player_start_max_mp,
    "max_mp": player_start_max_mp,
    "free_points": 6,

    "talents": {
        "stealth": "silent_step",
        "physical": "endurance",
        "passive": "critical_hit"
    },

    "role": "fighter",
    "stats": role_stats("fighter")
}

default monster_victory_counts = {}
default daily_food_bonuses = {}
default nyra_adventure_stats = {}
default nyra_met_characters = {}

define 25 nyra_discoverable_characters = tuple(character_profiles)

default player_points_tutorial = False
default player_points_tutorial_seen = False

init python:
    def monster_victories(monster_id):
        return monster_victory_counts.get(monster_id, 0)

    def total_monster_victories():
        return sum(monster_victory_counts.values())

    def record_monster_victory(monster_id):
        monster_victory_counts[monster_id] = monster_victories(monster_id) + 1
        quest_event("kill", monster_id)

    def nyra_record_stat(stat, amount=1):
        nyra_adventure_stats[stat] = nyra_adventure_stats.get(stat, 0) + amount
        if stat == "ore_mined":
            achievement_event(stat)

    def nyra_boss_victories():
        return monster_victories("stone_guardian") + nyra_adventure_stats.get("other_bosses", 0)

    def nyra_meet_character(npc_id):
        nyra_met_characters[npc_id] = True

    def nyra_character_has_met(npc_id):
        if npc_id in ("riot","sylviel") and bus_day > 5:
            return True
        if npc_id == "lirissa" and "magic" in academy_completed_subjects:
            return True
        if npc_id in nyra_met_characters:
            return True
        if npc_id == "unknown_student" or npc_id == "director":
            return player.get("academy_registered", False) or day_01_completed
        if npc_id == "liriel":
            return guild_registered
        if npc_id == "merchant":
            return academy_trader_intro_seen
        if npc_id == "instructor":
            return academy_orientation_completed or bool(academy_completed_subjects)
        if npc_id == "aurelia":
            return day_02_aurelia_met
        return npc_id in player_contacts

    def player_exp_for_level(level):
        steps = level - 1
        return steps * player_first_level_xp + player_level_xp_step * steps * (steps - 1) // 2

    def player_level_progress():
        level = player.get("level", 1)
        level_start = player_exp_for_level(level)
        progress = player.get("exp", 0) - level_start
        return progress, player_exp_for_level(level + 1) - level_start

    def player_base_stat(stat):
        return player["stats"].get(stat, 5)

    def player_stat_value(stat, pending_points=0, gear=None, fed=True):
        def equipped(key):
            return equipment_bonus(key) if gear is None else gear.get(key,0)
        bonus = momo_bond_attack if stat == "atk" and momo_bond_earned else 0
        value = player_base_stat(stat) + pending_points + bonus + equipped(stat) + (daily_food_bonuses.get(stat, 0) + satiety_bonus("nyra", stat) if fed else 0)
        if stat == "luck":
            value = value * (100 + equipped("luck_percent")) // 100
        return max(0, value)

    def player_save_stat_allocation(draft):
        changes = [(stat, draft.get(stat, 0)) for stat, _ in nyra_stat_labels]
        total = sum(count for _, count in changes)
        if not 0 < total <= player["free_points"] or any(count < 0 for _, count in changes):
            return
        for stat, count in changes:
            for _ in range(count):
                change_nyra_stat(stat, 1)
        draft.clear()
        renpy.retain_after_load()

    def player_loot_luck():
        # Count the strongest food bonus once, even with a temporary guest.
        roster = squad_battle.roster if squad_battle is not None else squad_members
        food = daily_food_bonuses.get("luck", 0)
        points = max(0, player_stat_value("luck") - food - 5)
        for owner in roster:
            if owner:
                bonus = meal_effects(owner).get("luck", 0)
                points += max(0, squad_allied_stats(owner)["luck"] - bonus - 5)
                food = max(food, bonus)
        return points + food

    def loot_multiplier(pending=0):
        return 1.0 + (player_loot_luck() + pending) / 32.0

    def loot_percent(base):
        return min(100, max(0, round(base * loot_multiplier(), 2)))

    def loot_roll(base):
        return renpy.random.random() * 100 < loot_percent(base)

    def player_talent(category):
        return player["talents"].get(category)

    def player_sync_mana_capacity():
        hp_bonus = equipment_bonus("max_hp")
        player["max_hp"] += hp_bonus-player.get("gear_hp",0)
        player["gear_hp"] = hp_bonus
        player["hp"] = min(player["hp"],player["max_hp"])
        player["max_mp"] = (player_start_max_mp + 4 * (player_stat_value("mana") - 5)
                            + daily_food_bonuses.get("max_mp", 0))
        player["mp"] = min(player["mp"], player["max_mp"])


    def player_apply_food(bonuses):
        for stat, value in bonuses.items():
            if stat == "energy":
                energy_add_bonus(value)
                continue
            increase = value - daily_food_bonuses.get(stat, 0)
            if increase <= 0:
                continue
            daily_food_bonuses[stat] = value
            if stat == "max_hp":
                player["max_hp"] = player.get("max_hp", player_start_max_hp) + increase
                change_player_hp(increase)
            elif stat == "max_mp":
                player_sync_mana_capacity()
                change_player_mp(increase)

    def player_reset_food():
        companion_food_bonuses.clear()
        if not daily_food_bonuses:
            return
        player["max_hp"] = player.get("max_hp", player_start_max_hp) - daily_food_bonuses.get("max_hp", 0)
        daily_food_bonuses.clear()
        change_player_hp(0)
        player_sync_mana_capacity()

    def _apply_player_levels():
        previous_level = player.get("level", 1)
        level = previous_level
        total_exp = player.get("exp", 0)
        while total_exp >= player_exp_for_level(level + 1):
            level += 1

        points = (level - previous_level) * player_level_stat_points
        if points:
            player["level"] = level
            advance_nyra(previous_level,level)
            player["free_points"] = player.get("free_points", 0) + points
        return points

    def notify_player_level(points):
        global player_points_tutorial, player_points_tutorial_seen
        if points and not player_points_tutorial_seen:
            player_points_tutorial = True
            player_points_tutorial_seen = True
        if points:
            message = renpy.translate_string(_("Уровень {level} · характеристики +{points} · навыки +{skills}"))
            renpy.notify(message.format(level=player["level"], points=points, skills=points//player_level_stat_points))

    def gain_player_exp(amount):
        if type(amount) is not int or amount <= 0:
            return 0, 0

        player["exp"] = player.get("exp", 0) + amount
        points = _apply_player_levels()
        action_cue("level" if points else "xp", volume=.65 if points else .35)
        if points:
            achievement_event("level")
        return amount, points

    def change_player_hp(amount):
        maximum = player.get("max_hp", player_start_max_hp)
        player["hp"] = max(0, min(maximum, player.get("hp", maximum) + amount))

    def change_player_mp(amount):
        maximum = player.get("max_mp", player_start_max_mp)
        player["mp"] = max(0, min(maximum, player.get("mp", maximum) + amount))

    def health_potion_can_use():
        maximum = player.get("max_hp", player_start_max_hp)
        return player.get("hp", maximum) < maximum and inventory_has("health_potion")

    def health_potion_use(index=None):
        if not health_potion_can_use():
            return False
        traits = inventory_take_potion("health_potion",index)
        if not traits:
            return False
        strength, turns, extra = traits[:3]
        change_player_hp(health_potion_healing * strength // 100 + 2*turns)
        if extra:
            change_player_mp(3)
        alchemy_restore(traits)
        return True

    def mana_potion_can_use():
        maximum = player.get("max_mp", player_start_max_mp)
        return player.get("mp", maximum) < maximum and inventory_has("mana_potion")

    def mana_potion_use(index=None):
        if not mana_potion_can_use():
            return False
        traits = inventory_take_potion("mana_potion",index)
        if not traits:
            return False
        strength, turns, extra = traits[:3]
        change_player_mp(mana_potion_healing * strength // 100 + 2*turns)
        if extra:
            change_player_hp(3)
        alchemy_restore(traits)
        return True

default nyra_starting_strength = None

define room_rest_energy = 2
define health_potion_healing = 50
define mana_potion_healing = 30

default room_last_rest_date = None

init python:
    def room_rest():
        global room_last_rest_date
        date = (game_calendar["day"], game_calendar["month"])
        if game_calendar["time_of_day"] != "day":
            return _("Отдохнуть можно днём.")
        if room_last_rest_date == date:
            return _("Найра уже отдыхала сегодня.")
        if nyra_energy["locked"]:
            return _("Энергия заблокирована до следующего дня.")
        restored = energy_restore(room_rest_energy)
        if not restored:
            return _("Все капсулы энергии уже заполнены.")
        room_last_rest_date = date
        calendar_set_period("evening")
        message = renpy.translate_string(_("Восстановлено энергии: {amount}."))
        return message.format(amount=restored)
