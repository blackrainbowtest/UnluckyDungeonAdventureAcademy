define combat_passives = {
    "riot": {
        "riot_mark": (_("Метка стрелка"), _("Выстрел из карабина снижает защиту цели на 20% на три хода."), 25, "armor_break"),
        "riot_cover": (_("Прикрою, сестра!"), _("Даёт Найре +3 к атаке на два хода."), 22, "sister_cover"),
        "riot_crit": (_("В яблочко"), _("Попадание становится критическим."), 16, "critical"),
    },
    "lirissa": {
        "lirissa_freeze": (_("Вечная мерзлота"), _("Замораживает цель на один ход."), 15, "freeze"),
        "lirissa_slow": (_("Иней"), _("Снижает скорость цели на 2 на два хода."), 26, "slow"),
        "lirissa_wall": (_("Ледяной заслон"), _("Даёт самому раненому союзнику барьер на половину магической атаки."), 20, "ice_wall"),
    },
    "embertail": {
        "ember_burn": (_("Раскалённая кромка"), _("Поджигает цель на два хода."), 18, "burn"),
        "ember_crit": (_("Вспышка ярости"), _("Удачная атака становится критической."), 16, "critical"),
        "ember_arc": (_("Широкий замах"), _("Наносит половину урона врагам в соседних по стороне клетках."), 18, "sweep"),
    },
    "nyra": {
        "critical_hit": (_("Точный удар"), _("Удачная атака становится критической."), 16, "critical"),
        "finisher": (_("Второй клинок"), _("Наносит половину урона другому врагу с наименьшим текущим HP."), 18, "weakest_enemy"),
        "pickpocket": (_("Ловкие руки"), _("Крадёт золото один раз у каждого врага. Сумма зависит от его уровня и сложности боя."), 14, "pickpocket"),
    },
    "momo": {
        "momo_stun": (_("Сбить с ног"), _("Оглушает цель на один ход."), 15, "stun"),
        "momo_sweep": (_("Круговой удар"), _("Наносит половину урона врагам в соседних по стороне клетках."), 18, "sweep"),
        "momo_rally": (_("Боевой задор"), _("Даёт другому союзнику с наибольшей атакой +3 к атаке на два его хода."), 18, "rally"),
    },
    "aurelia": {
        "aurelia_holy": (_("Священный отклик"), _("Наносит цели дополнительный святой урон в размере 30% от основного."), 18, "holy_damage"),
        "aurelia_mend": (_("Милость Света"), _("Лечит самого раненого живого союзника на 25% от нанесённого урона."), 18, "heal_ally"),
        "aurelia_blind": (_("Ослепление"), _("Противник промахивается при следующей атаке до окончания своего хода."), 15, "blind"),
    },
    "ironclad": {
        "ironclad_stun": (_("Ошеломляющий удар"), _("Оглушает цель на один ход."), 15, "stun"),
        "ironclad_sweep": (_("Ударная волна"), _("Наносит половину урона врагам в соседних по стороне клетках."), 18, "sweep"),
        "ironclad_fear": (_("Устрашение"), _("Снижает урон цели на 25% на два её хода."), 16, "fear"),
    },
}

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
        return 1 + character_skill_ranks.get(passive,0) + sum(hits >= threshold for threshold in combat_passive_rank_hits)

    def combat_passive_chance(npc_id, passive):
        return combat_passives[npc_id][passive][2] + 2 * (combat_passive_rank(passive) - 1)

    def combat_passive_effect(npc_id, passive):
        if passive is not None:
            return combat_passives[npc_id][passive][3]

    def combat_passive_roll(npc_id, passive, battle=None, actor=None, target=None):
        chance = combat_passive_chance(npc_id, passive)
        if battle is not None:
            chance = control_chance(battle,actor,target,combat_passive_effect(npc_id,passive),chance)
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
            inventory_gain_gold(gold)
        else:
            run["pickpocketed"] = run.get("pickpocketed", ()) + (key,)
            run["gold"] += gold
        return gold
