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
