define catchup_step = 20
define catchup_cap = 100
# Основной и вторичный атрибуты растут на каждом уровне. Период считается от L1.
define growth_roles = {
    "fighter": (_("Физический боец"), "atk", "spd", "vit", 3),
    "mage": (_("Боевой маг"), "matk", "mana", "mdef", 3),
    "paladin": (_("Паладин"), "matk", "def", "mdef", 3),
    "tank": (_("Танк"), "def", "vit", "mdef", 3),
    "duelist": (_("Дуэлянт"), "atk", "spd", "eva", 5),
}
define companion_roles = {"riot":"duelist", "lirissa":"mage", "momo":"duelist", "aurelia":"paladin", "ironclad":"tank", "embertail":"fighter"}
define growth_initial = (4, 2, 1)
define growth_skill_cap = 20
default companion_progress = {key:dict(level=1, exp=0, free_points=6, assigned={}) for key in companion_roles}
default character_skill_points = {key:1 for key in ("nyra",)+tuple(companion_roles)}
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
        if role=="paladin":
            # Same total growth per level as the other roles, split across both defences.
            stats["matk"] += 2+gains
            stats["def"] += 2+gains
            stats["mdef"] += 1+gains
            stats["mana"] += 2+gains//interval
            return stats
        stats[primary] += growth_initial[0]+2*gains
        stats[secondary] += growth_initial[1]+gains
        stats[third] += growth_initial[2]+gains//interval
        return stats

    def role_summary(role):
        title,a,b,c,period = growth_roles[role]
        if role=="paladin":
            return renpy.translate_string(_("Маг. атака и обе защиты +1 за ур. · запас магии +1 каждые 3 ур."))
        labels = dict(nyra_stat_labels)
        return renpy.translate_string(_("{a} +2 · {b} +1 · {c} +1 каждые {n} ур.")).format(
            a=renpy.translate_string(labels[a]), b=renpy.translate_string(labels[b]),
            c=renpy.translate_string(labels[c]), n=period)

    def creation_role(role):
        if role not in ("fighter","mage","tank") or player["level"]!=1:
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
        squad_unspent_levels["nyra"] = squad_unspent_levels.get("nyra", 0) + level - previous
        hp = 5*(level-previous)
        player["max_hp"] += hp
        player["hp"] += hp
        old_mp = player["max_mp"]
        player_sync_mana_capacity()
        player["mp"] = min(player["max_mp"],player["mp"]+max(0,player["max_mp"]-old_mp))

    def catchup_rate(level, reference):
        return min(catchup_cap, max(0, reference-level)*catchup_step)

    def companion_gain(owners, xp, reference=None):
        # Only earned rewards pass a snapshot of Nyra's level.
        bonuses = []
        if xp <= 0:
            return bonuses
        for owner in dict.fromkeys(owners):
            if owner not in companion_progress:
                continue
            record = companion_progress[owner]
            before = record["level"]
            remaining = xp
            carry = record.get("catchup_carry", 0)
            extra = 0
            while remaining > 0:
                level = record["level"]
                rate = catchup_rate(level, reference) if reference is not None else 0
                if not rate:
                    record["exp"] += remaining
                    break
                # Consume only the base XP necessary for this level, then reprice.
                gap = player_exp_for_level(level+1)-record["exp"]
                step = min(remaining, max(0, (gap*100-carry+99+rate)//(100+rate)))
                bonus, carry = divmod(step*rate+carry, 100)
                remaining -= step
                record["exp"] += step+bonus
                extra += bonus
                if record["exp"] >= player_exp_for_level(level+1):
                    record["level"] += 1
            record["catchup_carry"] = carry
            while record["exp"] >= player_exp_for_level(record["level"]+1):
                record["level"] += 1
            gained = record["level"]-before
            record["free_points"] += gained*player_level_stat_points
            character_skill_points[owner] += gained
            squad_unspent_levels[owner] = squad_unspent_levels.get(owner, 0) + gained
            if reference is not None:
                record["last_catchup"] = (xp, extra, max(0, reference-before))
                if extra:
                    bonuses.append((owner, extra))
        return bonuses

    def notify_catchup(bonuses):
        if bonuses:
            names = ", ".join("{} +{}".format(character_name(k), v) for k,v in bonuses)
            renpy.notify(renpy.translate_string(_("Опыт за разницу уровней · {}")).format(names))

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
        elif key in growth_skills(owner):
            available = character_skill_points[owner]-sum(draft.get(k,0) for k in growth_skills(owner))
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
        skills = {k:draft.get(k,0) for k in growth_skills(owner)}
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
        if any(skills.values()):
            action_cue("unlock" if any(n and not character_skill_ranks.get(k) for k,n in skills.items()) else "skill")
        elif any(stats.values()):
            action_cue("points")
        for key,n in skills.items():
            character_skill_ranks[key] = character_skill_ranks.get(key,0)+n
        character_skill_points[owner] -= sum(skills.values())
        if any(stats.values()) or any(skills.values()):
            squad_unspent_levels[owner] = 0
        draft.clear()
        renpy.retain_after_load()

init python:
    def growth_projection(owner, stats, draft, key, enemy=None, projected=None):
        projected = projected or squad_allied_stats(owner,pending=draft)
        # Preview one point before allocation, then compare the draft with that row reverted.
        count = draft.get(key,0)
        before = dict(projected)
        before[key] = stats[key]
        after = dict(projected)
        if not count:
            after[key] = squad_allied_stats(owner,pending={key:1})[key] if key == "control" else stats[key]+1
        def result(title, metric):
            return "{} {} {} → {}".format("+"+str(count or 1),renpy.translate_string(title),metric(before),metric(after))
        if enemy and key=="atk":
            armor = max(0,enemy["armor"]-equipment_bonus("armor_penetration",owner))
            return result(_("Обычный удар"),lambda s:dungeon_attack_values("normal",s.__getitem__,armor,enemy.get("endurance",0),0,0)[0])
        if enemy and key in ("def","vit"):
            element = enemy_hit_element(dict(entity=last_studied_stats))
            reduction = min(75,equipment_bonus("damage_reduction",owner)+equipment_bonus(element+"_resistance",owner))
            return result(_("Входящий удар"),lambda s:max(1,int(physical_hit_power(enemy["attack"],s["def"],s["vit"]))*(100-reduction)//100))
        if key in ("atk","matk"):
            action = "normal" if key=="atk" else "spell"
            return result(_("База удара") if key=="atk" else _("База магии"),
                          lambda s: dungeon_attack_values(action,s.__getitem__,0,0,0,0)[0])
        if key=="spd":
            return result(_("Интервал хода"),lambda s:dungeon_turn_gap(s["spd"]))
        if key=="eva":
            return result(_("Уклонение до SPD врага"),lambda s:str(5+3*s["eva"])+"%")
        if key=="mdef":
            return result(_("Снижение маг. урона"),lambda s:round(.9*s["mdef"],1))
        if key in ("def","vit"):
            return result(_("Снижение физ. урона"),lambda s:round(.75*s["def"]+.35*s["vit"],2))
        if key=="mana":
            return result(_("Макс. MP"),lambda s:squad_mana_limit(owner,before)+(s[key]-before[key])*(4 if owner=="nyra" else 5))
        return result(_("Предел MP"),lambda s:safe_spell_mp(s["control"],s["matk"],s["mana"],1,True,owner))


translate english strings:
    old "Маг. атака и обе защиты +1 за ур. · запас магии +1 каждые 3 ур."
    new "Magic attack and both defenses +1 per level · mana +1 every 3 levels"
