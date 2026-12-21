default achievement_levels = {}
default achievement_friends = {}
default achievement_locations = {}
default achievement_gold_peak = 0

define achievement_categories = {
    "combat": _("Бой"),
    "social": _("Отношения"),
    "exploration": _("Исследование"),
    "craft": _("Ремесло"),
    "trade": _("Торговля"),
    "academy": _("Академия"),
}

# Source events are mapped once at init. Each source can read existing save data.
define achievement_catalog = {
    "ACH-01": dict(title=_("Охотник на монстров"), description=_("Побеждайте противников."), category="combat", icon="items/small/gear_iron_sword.webp", event="kill", source=achievement_monsters, thresholds=(5, 10, 25, 50, 100)),
    "ACH-02": dict(title=_("Убийца боссов"), description=_("Побеждайте боссов подземелий."), category="combat", icon="ui/combat/guard.webp", event="kill", source=achievement_bosses, thresholds=(1, 5, 10, 25, 50)),
    "ACH-03": dict(title=_("Душа компании"), description=_("Достигайте статуса «Друзья» с разными персонажами."), category="social", icon="ui/relationships/heart.webp", event="friendship", source=lambda: len(achievement_friends), thresholds=(2, 5, 10, 20, 30)),
    "ACH-04": dict(title=_("Искатель сокровищ"), description=_("Открывайте сундуки с добычей."), category="exploration", icon="ui/starter_cave/chest.webp", event="chest", source=lambda: nyra_adventure_stats.get("chests_opened", 0), thresholds=(5, 10, 25, 50, 100)),
    "ACH-05": dict(title=_("Взломщик"), description=_("Успешно взламывайте замки отмычкой."), category="exploration", icon="ui/lockpicking/lock_core.webp", event="lockpick", source=lambda: nyra_adventure_stats.get("locks_picked", 0), thresholds=(5, 10, 25, 50, 100)),
    "ACH-06": dict(title=_("Шахтёр"), description=_("Добывайте единицы руды из жил."), category="exploration", icon="items/small/copper_ore.webp", event="ore_mined", source=lambda: nyra_adventure_stats.get("ore_mined", 0), thresholds=(10, 25, 50, 100, 250)),
    "ACH-07": dict(title=_("Мастер кухни"), description=_("Успешно готовьте блюда вручную или автоматически."), category="craft", icon="ui/kitchen/pot.webp", event="cook", source=lambda: max(craft_mastery.get("cooking", 0), sum(kitchen_recipe_successes.values())), thresholds=(5, 10, 25, 50, 100)),
    "ACH-08": dict(title=_("Шеф-повар"), description=_("Осваивайте разные рецепты до трёх звёзд."), category="craft", icon="ui/kitchen/recipes.webp", event="cook", source=achievement_mastered_recipes, thresholds=(1, 3, 5, 10, 20)),
    "ACH-09": dict(title=_("Торговец"), description=_("Продавайте предметы. Учитывается каждая единица."), category="trade", icon="ui/kitchen/buy.webp", event="sell", source=lambda: nyra_adventure_stats.get("items_sold", 0), thresholds=(10, 25, 50, 100, 250)),
    "ACH-10": dict(title=_("Богач"), description=_("Накопите указанное количество золота одновременно."), category="trade", icon="items/small/gold_ingot.webp", event="gold", source=lambda: achievement_gold_peak, thresholds=(100, 500, 1000, 5000, 10000)),
    "ACH-11": dict(title=_("Прилежный ученик"), description=_("Посещайте занятия в академии."), category="academy", icon="items/small/academy_key.webp", event="lesson", source=achievement_lessons, thresholds=(5, 10, 25, 50, 100)),
    "ACH-12": dict(title=_("Авантюрист"), description=_("Завершайте задания и сдавайте их заказчикам."), category="academy", icon="ui/starter_cave/bundle.webp", event="quest", source=achievement_quests, thresholds=(5, 10, 25, 50, 100)),
    "ACH-13": dict(title=_("Исследователь"), description=_("Посещайте разные локации мира."), category="exploration", icon="ui/hud/hud_icon_world_map.webp", event="visit", source=lambda: len(achievement_locations), thresholds=(5, 10, 15, 20, 30)),
    "ACH-14": dict(title=_("Кузнец"), description=_("Успешно выковывайте или улучшайте экипировку."), category="craft", icon="ui/forge/basic_hammer.webp", event="forge", source=achievement_forged, thresholds=(5, 10, 25, 50, 100)),
    "ACH-15": dict(title=_("Ветеран академии"), description=_("Проведите дни в академии по игровому календарю."), category="academy", icon="ui/hud/hud_icon_world_map.webp", event="calendar", source=achievement_days, thresholds=(7, 14, 30, 60, 100)),
    "ACH-16": dict(title=_("Путь к совершенству"), description=_("Повышайте уровень Найры."), category="academy", icon="ui/hud/hud_icon_skills.webp", event="level", source=lambda: player["level"], thresholds=(5, 10, 20, 30, 50)),
}

init -1 python:
    def achievement_monsters():
        return total_monster_victories() + nyra_adventure_stats.get("enemies_in_unfinished_battles", 0)

    def achievement_bosses():
        return nyra_boss_victories() + nyra_adventure_stats.get("bosses_in_unfinished_battles", 0)

    def achievement_mastered_recipes():
        return sum(kitchen_mastery(dish) == len(kitchen_mastery_thresholds) for dish in kitchen_recipe_successes)

    def achievement_lessons():
        recorded = [subject for kind, subject, _ in quest_seen_events if kind == "lesson"]
        historical = set(academy_completed_subjects)
        if academy_orientation_completed:
            historical.add("orientation")
        return len(recorded) + len(historical.difference(recorded))

    def achievement_quests():
        claimed = sum(run["state"] == "claimed" for runs in quest_runs.values() for run in runs)
        return claimed + int(academy_slime_order_done and not quest_completed("academy_slime_order"))

    def achievement_forged():
        return nyra_adventure_stats.get("equipment_forged", sum(forge_completed.values()))

    def achievement_days():
        return max(calendar_elapsed_days(), quest_clock_high // 24)

init 1 python:
    achievement_events = {}
    for achievement_id, spec in achievement_catalog.items():
        achievement_events.setdefault(spec["event"], []).append(achievement_id)
    del achievement_id, spec

    def achievement_rank(achievement_id):
        return achievement_levels.get(achievement_id, 0)

    def achievement_visible(achievement_id):
        spec = achievement_catalog[achievement_id]
        return spec.get("available", True) and (not spec.get("hidden") or achievement_rank(achievement_id))

    def achievement_evaluate(achievement_id, notify=True):
        spec = achievement_catalog[achievement_id]
        if not spec.get("available", True):
            return
        progress = spec["source"]()
        rank = sum(progress >= threshold for threshold in spec["thresholds"])
        if rank > achievement_rank(achievement_id):
            achievement_levels[achievement_id] = rank
            if notify:
                _queue_notification((achievement_id, rank))

    def achievement_event(event, subject=None, amount=1):
        if amount <= 0:
            return
        if event == "friendship" and character_friendship(subject) >= character_friend_threshold:
            achievement_friends[subject] = True
        elif event == "visit":
            achievement_locations[subject] = True
        elif event in ("sell", "lockpick"):
            stat = {"sell": "items_sold", "lockpick": "locks_picked"}[event]
            nyra_record_stat(stat, amount)
        for achievement_id in achievement_events.get(event, ()):
            achievement_evaluate(achievement_id)

    def achievement_unfinished_battle(battle, outcome):
        # Full victories already feed monster_victory_counts through the reward handlers.
        if outcome == "victory":
            return
        defeated = [unit for unit in battle.units.values() if unit["side"] == "enemy" and unit["hp"] == 0]
        if defeated:
            nyra_record_stat("enemies_in_unfinished_battles", len(defeated))
            bosses = sum(unit["entity"] == "stone_guardian"
                         or (unit["key"] == "enemy_0" and getattr(battle, "background_kind", None) == "boss_room")
                         for unit in defeated)
            if bosses:
                nyra_record_stat("bosses_in_unfinished_battles", bosses)
            achievement_event("kill")

    def achievement_observe_gold(notify=True):
        global achievement_gold_peak
        achievement_gold_peak = max(achievement_gold_peak, inventory["gold"])
        achievement_evaluate("ACH-10", notify)

    def achievement_restore():
        achievement_observe_gold(notify=False)
        for npc_id in player_contacts:
            if character_friendship(npc_id) >= character_friend_threshold:
                achievement_friends[npc_id] = True
        if quest_last_location:
            achievement_locations[quest_last_location] = True
        for achievement_id in achievement_catalog:
            achievement_evaluate(achievement_id, notify=False)

init 20 python:
    # Restore after the inventory, quest and character migrations.
    config.after_load_callbacks.append(achievement_restore)
