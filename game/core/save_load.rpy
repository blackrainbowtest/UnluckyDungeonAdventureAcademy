init 2 python:
    # Keep the order from the original initialization paths after owners have loaded.
    config.after_load_callbacks.append(_calendar_migrate_save)
    config.after_load_callbacks.append(combat_migrate_passives)
    config.after_load_callbacks.append(_energy_migrate_save)
    config.after_load_callbacks.append(_inventory_migrate_save)
    config.after_load_callbacks.append(inventory_migrate_jam)
    config.after_load_callbacks.append(_encyclopedia_restore_lesson_facts)
    config.after_load_callbacks.append(_restore_monster_victory_counts)
    config.after_load_callbacks.append(player_sync_mana_capacity)
    config.after_load_callbacks.append(_restore_player_levels)
    config.after_load_callbacks.append(starter_cave_migrate_locks)
    config.after_load_callbacks.append(starter_cave_restore_profile_counts)
    config.after_load_callbacks.append(lockpicking_stop_audio)
    config.after_load_callbacks.append(quest_restore)

label after_load:
    if squad_battle is not None:
        $ squad_battle.selection = None
    if combat_timeline is not None and squad_battle is None:
        $ dungeon_migrating_command = dungeon_legacy_command(_return)
        $ renpy.pop_call()
        $ dungeon_resume_legacy_state(monster_id, difficulty, route_risk)
        $ squad_battle.pending_command = dungeon_migrating_command
        $ dungeon_migrating_command = None
        jump dungeon_squad_resume
    return
