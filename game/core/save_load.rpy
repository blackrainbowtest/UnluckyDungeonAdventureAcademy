default generated_equipment_save = False

init 2 python:
    def require_current_game():
        if not generated_equipment_save:
            renpy.full_restart()

    def migrate_magic_control():
        if "luck" not in player["stats"]:
            return

        def transfer(values, old="luck", new="control"):
            if old in values:
                values.setdefault(new, values.pop(old))

        def migrate_item(data):
            if not data:
                return
            for field in ("stats","negative_stats"):
                transfer(data.get(field,{}),"luck_percent","control_percent")
            for effect in data.get("effects",()):
                if effect["effect_id"] == "luck_percent":
                    effect["effect_id"] = "control_percent"
                if effect.pop("luck_scaling", False):
                    effect["chance"] = .25

        transfer(player["stats"])
        transfer(daily_food_bonuses)
        for bonuses in companion_food_bonuses.values():
            transfer(bonuses)
        for record in companion_progress.values():
            transfer(record["assigned"])
        for item in gear_instances.values():
            migrate_item(item)
        for shop in market_stock.values():
            for row in shop.get("rows",{}).values():
                migrate_item(row.get("instance"))
        for items in cave_gear_queue.values():
            for item in items:
                migrate_item(item)
        if squad_battle is not None:
            for unit in squad_battle.units.values():
                if unit["side"] == "ally":
                    unit["stats"].pop("luck", None)
                    unit["stats"]["control"] = squad_allied_stats(unit["key"])["control"]

    config.after_load_callbacks.append(require_current_game)
    config.after_load_callbacks.append(migrate_magic_control)
    config.after_load_callbacks.append(player_sync_mana_capacity)
    config.after_load_callbacks.append(lockpicking_stop_audio)
    config.after_load_callbacks.append(quest_refresh_clock)
    config.after_load_callbacks.append(market_refresh_all)

label after_load:
    if squad_battle is not None:
        $ squad_battle.selection = None
    return
