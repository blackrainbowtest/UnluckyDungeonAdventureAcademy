init 2 python:
    config.after_load_callbacks.append(player_sync_mana_capacity)
    config.after_load_callbacks.append(lockpicking_stop_audio)
    config.after_load_callbacks.append(quest_refresh_clock)

label after_load:
    if squad_battle is not None:
        $ squad_battle.selection = None
    return
