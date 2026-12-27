# Основной и вторичный атрибуты растут на каждом уровне. Период считается от L1.
define growth_roles = {
    "fighter": (_("Физический боец"), "atk", "spd", "vit", 3),
    "mage": (_("Боевой маг"), "matk", "mana", "mdef", 3),
    "tank": (_("Танк"), "def", "vit", "mdef", 3),
    "duelist": (_("Дуэлянт"), "atk", "spd", "eva", 5),
}
define companion_roles = {"momo":"duelist", "aurelia":"mage", "ironclad":"tank"}
define growth_initial = (4, 2, 1)
define growth_skill_cap = 20
default companion_progress = {key:dict(level=1, exp=0, free_points=6, assigned={}) for key in companion_roles}
default character_skill_points = {"nyra":1, "momo":1, "aurelia":1, "ironclad":1}
default character_skill_ranks = {}

init python:
    def member_level(owner):
        return player["level"] if owner=="nyra" else companion_progress[owner]["level"]

    def member_role(owner):
        return player["role"] if owner=="nyra" else companion_roles[owner]

    def role_stats(role,level=1):
        title,primary,secondary,third,interval = growth_roles[role]
        stats = {key:5 for key,label in nyra_stat_labels}
        gains = level-1
        stats[primary] += growth_initial[0]+2*gains
        stats[secondary] += growth_initial[1]+gains
        stats[third] += growth_initial[2]+gains//interval
        return stats

    def role_summary(role):
        title,a,b,c,period = growth_roles[role]
        labels = dict(nyra_stat_labels)
        return renpy.translate_string(_("{a} +2 · {b} +1 · {c} +1 каждые {n} ур.")).format(
            a=renpy.translate_string(labels[a]), b=renpy.translate_string(labels[b]),
            c=renpy.translate_string(labels[c]), n=period)

    def creation_role(role):
        if role not in growth_roles or role=="duelist" or player["level"]!=1:
            return
        before = role_stats(player["role"])
        for key,value in role_stats(role).items():
            player["stats"][key] += value-before[key]
        player["role"] = role
        player_sync_mana_capacity()
        player["mp"] = player["max_mp"]
        renpy.retain_after_load()

    def advance_nyra(previous,level):
        before = role_stats(player["role"],previous)
        for key,value in role_stats(player["role"],level).items():
            player["stats"][key] += value-before[key]
        character_skill_points["nyra"] += level-previous
        hp = 5*(level-previous)
        player["max_hp"] += hp
        player["hp"] += hp
        old_mp = player["max_mp"]
        player_sync_mana_capacity()
        player["mp"] = min(player["max_mp"],player["mp"]+max(0,player["max_mp"]-old_mp))

    def companion_gain(owners,xp):
        if xp<=0:
            return
        for owner in dict.fromkeys(owners):
            if owner not in companion_progress:
                continue
            record = companion_progress[owner]
            record["exp"] += xp
            before = record["level"]
            while record["exp"] >= player_exp_for_level(record["level"]+1):
                record["level"] += 1
            gained = record["level"]-before
            record["free_points"] += gained*player_level_stat_points
            character_skill_points[owner] += gained

    def growth_pending(owner):
        record = player if owner=="nyra" else companion_progress.get(owner,{})
        return record.get("free_points",0) + character_skill_points.get(owner,0)

    def squad_growth_pending():
        return any(growth_pending(k) for k in squad_members if k)

    def companion_daily_training(days):
        for key,record in companion_progress.items():
            if key not in squad_members and not nyra_character_has_met(key):
                continue
            for day in range(days):
                gap = max(0,player.get("exp",0) - record["exp"])
                companion_gain((key,),max(5,min(gap,academy_daily_lesson_xp + gap//3)))

    def growth_can_edit(owner):
        return squad_editable() and (owner=="nyra" or owner in squad_members or owner in squad_recruits())

    def growth_adjust(owner,draft,key,step):
        if not growth_can_edit(owner) or step not in (-1,1):
            return
        record = player if owner=="nyra" else companion_progress[owner]
        if key in dict(nyra_stat_labels):
            available = record["free_points"]-sum(draft.get(k,0) for k,label in nyra_stat_labels)
        elif key in combat_passives[owner]:
            available = character_skill_points[owner]-sum(draft.get(k,0) for k in combat_passives[owner])
            if step>0 and character_skill_ranks.get(key,0)+draft.get(key,0)>=growth_skill_cap:
                return
        else:
            return
        if (step>0 and available>0) or (step<0 and draft.get(key,0)>0):
            draft[key] = draft.get(key,0)+step

    def growth_save(owner,draft):
        if not growth_can_edit(owner):
            return
        record = player if owner=="nyra" else companion_progress[owner]
        stats = {k:draft.get(k,0) for k,label in nyra_stat_labels}
        skills = {k:draft.get(k,0) for k in combat_passives[owner]}
        if any(type(v) is not int or v<0 for v in draft.values()):
            return
        if sum(stats.values())>record["free_points"] or sum(skills.values())>character_skill_points[owner]:
            return
        if any(character_skill_ranks.get(k,0)+n>growth_skill_cap for k,n in skills.items()):
            return
        if owner=="nyra":
            player_save_stat_allocation(stats)
        else:
            for key,n in stats.items():
                record["assigned"][key] = record["assigned"].get(key,0)+n
            record["free_points"] -= sum(stats.values())
        for key,n in skills.items():
            character_skill_ranks[key] = character_skill_ranks.get(key,0)+n
        character_skill_points[owner] -= sum(skills.values())
        draft.clear()
        renpy.retain_after_load()
