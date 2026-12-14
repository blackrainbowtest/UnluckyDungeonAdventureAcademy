default combat_passive_choices = {}
default combat_passive_practice = {}
default combat_pickpockets = ()

define combat_passive_rank_hits = (12, 30)

init python:
    def combat_passive_selected(npc_id):
        if npc_id == "nyra":
            return player_talent("passive")
        abilities = combat_passives.get(npc_id, {})
        chosen = combat_passive_choices.get(npc_id)
        return chosen if chosen in abilities else next(iter(abilities), None)

    def combat_passive_select(npc_id, passive):
        if not squad_editable() or passive not in combat_passives.get(npc_id, {}):
            return
        if npc_id == "nyra":
            player["talents"]["passive"] = passive
        else:
            combat_passive_choices[npc_id] = passive
        renpy.retain_after_load()

    def combat_passive_rank(passive):
        hits = combat_passive_practice.get(passive, 0)
        return 1 + sum(hits >= threshold for threshold in combat_passive_rank_hits)

    def combat_passive_chance(npc_id, passive):
        return combat_passives[npc_id][passive][2] + 2 * (combat_passive_rank(passive) - 1)

    def combat_passive_effect(npc_id, passive):
        if passive is not None:
            return combat_passives[npc_id][passive][3]

    def combat_passive_roll(npc_id, passive):
        chance = combat_passive_chance(npc_id, passive)
        hits = combat_passive_practice.get(passive, 0)
        if hits < combat_passive_rank_hits[-1]:
            combat_passive_practice[passive] = hits + 1
        return renpy.random.randrange(100) < chance

    def combat_pickpocket_key(target_key):
        if starter_cave_run is not None:
            return starter_cave_run, (starter_cave_state["room"], target_key)
        if training_run is not None:
            return training_run, (training_run["room"], target_key)
        return None, target_key

    def combat_can_pickpocket(target_key):
        run, key = combat_pickpocket_key(target_key)
        claimed = combat_pickpockets if run is None else run.get("pickpocketed", ())
        return key not in claimed

    def combat_pickpocket(target_key, level, difficulty):
        global combat_pickpockets
        if not combat_can_pickpocket(target_key):
            return 0
        run, key = combat_pickpocket_key(target_key)
        gold = max(1, level) * difficulty
        if run is None:
            combat_pickpockets += (key,)
            inventory["gold"] += gold
        else:
            run["pickpocketed"] = run.get("pickpocketed", ()) + (key,)
            run["gold"] += gold
        return gold

    def combat_migrate_passives():
        talents = player.setdefault("talents", {})
        if "cat" in talents or talents.get("passive") not in combat_passives["nyra"]:
            talents.pop("cat", None)
            talents["passive"] = player_talent("passive")
            renpy.block_rollback()

    config.after_load_callbacks.append(combat_migrate_passives)
