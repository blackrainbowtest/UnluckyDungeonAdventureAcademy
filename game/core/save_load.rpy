default generated_equipment_save = False

init 2 python:
    def require_current_game():
        if not generated_equipment_save:
            renpy.full_restart()

    config.after_load_callbacks.append(require_current_game)
    config.after_load_callbacks.append(player_sync_mana_capacity)
    config.after_load_callbacks.append(lockpicking_stop_audio)
    config.after_load_callbacks.append(quest_refresh_clock)
    config.after_load_callbacks.append(market_refresh_all)

label after_load:
    if squad_battle is not None:
        $ squad_battle.selection = None
    return
