# Manual techniques share ranks with the corresponding automatic combat talents.
define innate_actions = {"nyra": ("heal", "talent"), "aurelia": ("heal",), "ironclad": ("forgebreaker",)}

init python:
    def active_keys(owner):
        return list(combat_passives.get(owner, {})) + list(innate_actions.get(owner, ()))

    def innate_key(owner, action):
        return "innate_{}_{}".format(owner, action)

    def active_rank(owner, action):
        if action in combat_passives.get(owner, {}):
            return combat_passive_rank(action)
        return 1 + character_skill_ranks.get(innate_key(owner,action),0)

    def active_caption(owner, action):
        if action == "talent":
            return get_talent_name(talent_categories[1],player_talent("physical")) or _("Талант")
        if action == "heal":
            return _("Свет и очищение") if owner == "aurelia" else _("Исцеление")
        if action == "forgebreaker":
            return _("Сокрушитель наковален")
        return combat_passives[owner][action][0]

    def active_art(owner, action):
        if action == "heal":
            return combat_symbol("effects","hp")
        if action == "talent":
            return combat_action_icons["magic"]
        if action == "forgebreaker":
            return "images/ui/combat/heavy.svg"
        effect = combat_passive_effect(owner,action)
        return combat_symbol("effects",effect) if effect in dungeon_effect_specs else squad_passive_art(effect)

    def technique_targets(battle,actor,key):
        effect = combat_passive_effect(actor["key"],key)
        allies = battle.living("ally")
        if effect == "heal_ally":
            return [u for u in allies if u["hp"] < u["max_hp"]]
        if effect == "ice_wall":
            return [u for u in allies if u.get("barrier",0) < technique_power(battle,actor,u,key)]
        if effect in ("rally","sister_cover"):
            return [u for u in allies if u is not actor and (effect=="rally" or u["key"]=="nyra")]
        return [u for u in battle.living("enemy") if effect not in u["data"].get("immunities",())
                and (effect!="pickpocket" or combat_can_pickpocket(u["key"]))]

    def technique_power(battle,actor,target,key):
        owner = actor["key"]
        effect = combat_passive_effect(owner,key)
        extra = active_rank(owner,key)-1
        if effect == "heal_ally":
            return 5 + battle.stat(actor,"matk") + 2*extra
        if effect == "ice_wall":
            return max(1,battle.stat(actor,"matk")//2 + 2*extra)
        if effect in ("rally","sister_cover"):
            return 2 + extra//5
        base = battle.ally_attack_values(actor,target,"normal")[0]
        base = max(1,base-actor.get("reaction_hit",0))
        percent = {"critical":150, "holy_damage":130, "sweep":100, "weakest_enemy":100}.get(effect,75)
        return max(1,base*(percent+5*extra)//100)

    def technique_neighbors(battle, target, effect):
        if effect == "sweep":
            return battle.adjacent_enemies(target)
        if effect == "weakest_enemy":
            others = [u for u in battle.living("enemy") if u is not target]
            return sorted(others,key=lambda u:u["hp"])[:1]
        return []

    def use_technique(battle,actor,target,key):
        owner = actor["key"]
        effect = combat_passive_effect(owner,key)
        power = technique_power(battle,actor,target,key)
        actor.setdefault("used_techniques",[]).append(key)
        battle.outcome = (key,target["key"],"critical" if effect=="critical" else None)
        battle.note(_("{actor} · {skill} → {target}"), actor=actor["name"],
                    skill=renpy.translate_string(active_caption(owner,key)), target=target["name"])
        if effect == "heal_ally":
            battle.change(target,"hp",power)
        elif effect == "ice_wall":
            target["barrier"] = power
            battle.lirissa_wall_triggered = True
        elif effect in ("rally","sister_cover"):
            target["effects"]["rally"] = max(power,target["effects"].get("rally",0))
        else:
            if target["entity"]=="vishap":
                dragon_damage(target,power,True)
            for other in technique_neighbors(battle,target,effect):
                battle.change(other,"hp",-max(1,power//2))
            battle.change(target,"hp",-power)
            if effect == "pickpocket":
                gold = combat_pickpocket(target["key"],target["level"],battle.difficulty)
                battle.note(_("Найра добывает {gold} золота ловким ударом."),gold=gold)
            elif effect in dungeon_effect_specs and target["hp"]:
                if effect not in contested_effects or gear_roll(technique_chance(battle,actor,target,key,effect)):
                    battle.add_effect(target,effect)
                if key=="riot_mark":
                    battle.riot_mark_triggered = True

            bonus = technique_control.get(key)
            if bonus and target["hp"] and gear_roll(technique_chance(battle,actor,target,key,bonus)):
                battle.add_effect(target,bonus)

    def active_healing(battle,actor):
        return 8 + 3*battle.stat(actor,"matk")//2 + (5 if actor["key"]=="aurelia" else 0) + 2*(active_rank(actor["key"],"heal")-1)

    def skill_hint(battle,actor,key,target):
        owner = actor["key"]
        if not battle.available(key):
            if key in combat_passives[owner] and key not in actor.get("used_techniques",()):
                return _("Нет подходящей цели")
            return squad_battle_action_note(battle,actor,key)
        if key == "heal":
            return "{} MP · +{} HP".format(aw_mana(actor,combat_heal_cost),active_healing(battle,actor)) + (" · "+_("Лечение и очищение отряда") if owner=="aurelia" else "")
        if key == "talent":
            talent = player_talent("physical")
            bonus = active_rank(owner,key)-1
            if talent == "medicine":
                return renpy.translate_string(_("+{} HP · снимает один отрицательный эффект")).format(12+2*bonus)
            return " · ".join("{} +{}".format(renpy.translate_string(dict(nyra_stat_labels).get(k,k)),v+bonus) for k,v in combat_talent_bonuses.get(talent,{}).items())
        if key == "forgebreaker":
            return _("Поражает цель и соседей по стороне клетки. Один раз за бой.")
        effect = combat_passive_effect(owner,key)
        power = technique_power(battle,actor,target,key)
        if effect == "heal_ally":
            return "+{} HP".format(power)
        if effect == "ice_wall":
            return renpy.translate_string(_("Барьер · {} HP")).format(power)
        if effect in ("rally","sister_cover"):
            return renpy.translate_string(_("+3 к атаке · ходов {}")).format(power)
        caption = renpy.translate_string(_("Урон {}")).format(power)
        if effect in dungeon_effect_specs:
            caption += " · "+renpy.translate_string(dungeon_effect_specs[effect][0])
        elif effect in ("weakest_enemy","sweep"):
            caption += " · "+renpy.translate_string(_("Дополнительных целей {}")).format(len(technique_neighbors(battle,target,effect)))
        elif effect == "pickpocket":
            caption += " · "+_("Кража золота")
        status = technique_control.get(key,effect)
        if status in contested_effects:
            if status != effect:
                caption += " · "+renpy.translate_string(dungeon_effect_specs[status][0])
            caption += " {}%".format(technique_chance(battle,actor,target,key,status))
        return caption

screen bonus_skill_wheel(battle,actor,target,close_panel):
    $ owner = actor["key"]
    $ keys = active_keys(owner)
    $ move = battle.target_mode
    $ legal = battle.targets(move) if move else []
    $ ready = move in keys and battle.available(move) and (move=="talent" or target in legal)
    button:
        xfill True
        yfill True
        background Solid("#100a221c")
        hover_background Solid("#100a221c")
        action close_panel
        alt _("Назад")
    $ side = legal[0]["side"] if legal and move!="talent" and not (len(legal)==1 and legal[0] is actor) else None
    fixed at wheel_slide(side):
        if move and legal and target in legal:
            use wheel_targets(battle,legal,target,legal if move=="heal" and owner=="aurelia" else squad_secondary_targets(battle,actor,target,move))
        fixed:
            pos (980,400)
            xysize (600,600)
            for i,entry in enumerate(keys):
                $ angle = i*2*math.pi/len(keys)
                $ cx,cy = 300+round(201*math.sin(angle)),300-round(201*math.cos(angle))
                $ enabled = battle.available(entry)
                $ level = active_rank(owner,entry)
                $ name = active_caption(owner,entry)
                $ slot = ("quick","heavy","part","normal")[i] if len(keys)==4 else "{}_{}".format(len(keys),i)
                $ tile = radial_dir+"wheel_"+slot+".svg"
                use wheel_sector(battle,entry,name,tile,move,enabled,True)
                vbox:
                    pos (cx,cy)
                    anchor (.5,.5)
                    spacing 2
                    add active_art(owner,entry) xysize (64,64) fit "contain" xalign .5 alpha (1. if enabled else .45)
                    $ short_name = renpy.translate_string(name)
                    text (short_name if len(short_name)<=13 else short_name[:11].rstrip()+"…") size 22 color (combat_gold if enabled else combat_muted) xalign .5
                    text ("Lv. "+str(level)) size 23 color combat_ink xalign .5
            use wheel_confirm(ready,Return((move,None if move=="talent" else target["key"],False)) if ready else None)
        frame:
            xcenter 1280
            ypos 1010
            xmaximum 1120
            background Solid("#160d29ed")
            padding (22,10)
            vbox:
                xalign .5
                if move:
                    text ("{} · Lv. {}".format(renpy.translate_string(active_caption(owner,move)),active_rank(owner,move))) size 32 color combat_gold xalign .5
                    text skill_hint(battle,actor,move,target) size 28 color combat_ink xalign .5 textalign .5
                else:
                    text _("Выбери навык · дополнительное действие") size 30 color combat_gold
                    text _("Каждый приём можно активировать один раз за бой. Лечение расходует ману.") size 25 color combat_ink textalign .5

translate english strings:
    old "{actor} · {skill} → {target}"
    new "{actor} · {skill} → {target}"
    old "+{} HP · снимает один отрицательный эффект"
    new "+{} HP · removes one negative effect"
    old "+3 к атаке · ходов {}"
    new "+3 attack · turns {}"
    old "Дополнительных целей {}"
    new "Additional targets {}"
    old "Кража золота"
    new "Steal gold"
    old "Выбери навык · дополнительное действие"
    new "Choose a skill · bonus action"
    old "Каждый приём можно активировать один раз за бой. Лечение расходует ману."
    new "Each technique can be activated once per battle. Healing costs mana."
    old "Приёмы можно применять вручную раз за бой. Выбранный талант также срабатывает автоматически."
    new "Use each technique manually once per battle. The equipped talent can also trigger automatically."
    old "Встроенные навыки"
    new "Innate skills"
    old "Урон {}"
    new "Damage {}"
    old "Метательные"
    new "Throwables"
    old "+2 HP за уровень"
    new "+2 HP per level"
    old "+5% базовой силы за уровень"
    new "+5% base power per level"
    old "+1 к бонусам за уровень"
    new "+1 to bonuses per level"

init python:
    def innate_upgrade(entry):
        if entry=="heal" or (entry=="talent" and player_talent("physical")=="medicine"):
            return _("+2 HP за уровень")
        if entry=="forgebreaker":
            return _("+5% базовой силы за уровень")
        return _("+1 к бонусам за уровень")
