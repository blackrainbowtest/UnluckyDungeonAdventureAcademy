default quest_publications = {}
define reward_columns = 5
define quest_level_step = 0.08

init python:
    qp_cost = dict(menu=15,species=10,favorite_gift=10,tidy=10,lesson=10,use=3,minigame=10,talk=5,visit=10,kill=10,strong=20,elite=40,mini=100,boss=250,room=15,dungeon=60,
        hidden=30,chest=30,cook=15,craft=15,escort=40,stealth=50)
    qp_ranks = ("F","E","D","C","B","A","S","SS")
    qp_limits = (0,1,1,2,3,4,4,5)
    qp_shares = dict(standard=.5,gather=.3,hunt=.6,dungeon=.3,craft=.4,story=.2)
    def quest_points(definition):
        def score(goals):
            totals = {}
            for kind,key,n in goals:
                if kind in ("obtain","possess","deliver","gather"):
                    kind = "gather"
                    cost = (3,6,15,35,35,35)[power_rank(key)]
                else:
                    cost = qp_cost.get(kind,0)
                    if kind in ("cook","craft"):
                        cost *= definition.get("craft_difficulty",1)
                totals[kind,key] = max(totals.get((kind,key),0),cost*n)
            return sum(totals.values())
        base = score(definition["objectives"])+min((score(path) for path in definition.get("alternatives",())),default=0)
        factor = definition.get("difficulty",1)*definition.get("level_coef",1)
        for key,m in (("time_limit_hours",1.2),("danger",1.3),("night",1.15),("no_retreat",1.5)):
            if definition.get(key):
                factor *= m
        return max(0,round(base*min(3,factor)))

    def quest_scale(d):
        level = max(1,int(d.get("reward_level",player["level"])))
        return level,1+quest_level_step*(level-1)

    def quest_fixed_reward(d):
        rewards = dict(d["rewards"])
        if d.get("test") or not (rewards.get("gold") or rewards.get("xp")):
            return rewards
        level,scale = quest_scale(d)
        points = quest_points(d)
        # Разовые задания уже имеют авторскую цену. Сохраняем её как нижнюю границу.
        factor = scale*(1+min(1,points/500.))
        for key in ("xp","gold"):
            if rewards.get(key):
                rewards[key] = max(1,round(rewards[key]*factor))
        rewards["reward_level"] = level
        rewards["qp"] = points
        rewards["rank"] = qp_ranks[quest_rank_index(points)]
        return rewards

    def quest_rank_index(points):
        return sum(points>=n for n in (30,80,160,320,640,1280,2560))

    def quest_publish(key):
        d = quest_definitions[key]
        if not d.get("repeat") or d.get("test") or d["source"]=="story" or d["category"]=="main":
            return
        period = quest_period(d,quest_now())
        if quest_publications.get(key,{}).get("period")==period or not quest_allowed(key):
            return
        points = quest_points(d)
        if not points:
            return
        rank = quest_rank_index(points)
        level,scale = quest_scale(d)
        ceiling = min(qp_limits[rank],sum(player["level"]>=n for n in (2,3,5,10,20)))
        kinds = {o[0] for o in d["objectives"]}
        kind = "dungeon" if "dungeon" in kinds else "hunt" if kinds & {"kill","boss"} else "gather" if kinds & {"gather","deliver"} else "craft" if kinds & {"cook","craft"} else "standard"
        budget = round(points*2*scale)
        gold = round(budget*qp_shares[d.get("reward_profile",kind)])
        remaining = budget-gold
        delivered = quest_delivery(d)
        reimbursement = sum(market_price(resource_vp(k))*n for k,n in delivered.items())
        items,instances = {},{}
        pool = [k for k in dict(academy_shop_buy_stock+expedition_shop_buy_stock) if k not in delivered
                and academy_shop_category(k) in ("resource","consumable","equipment") and power_rank(k)<=ceiling
                and power_available(k,"quest")]
        renpy.random.shuffle(pool)
        for k in pool:
            if not remaining or len(items)>=4:
                break
            if k in nyra_equipment_items:
                data = power_generate(k,"quest",min(50,level),budget=remaining)
                if not data:
                    continue
                instances[k] = data
                value = data["reference_vp"]
            else:
                value = resource_vp(k)
            if 0<value<=remaining:
                items[k] = 1
                remaining -= value
        rewards = dict(d["rewards"],gold=gold+remaining+reimbursement,xp=max(1,round(points*.25*scale)),items=items,reward_level=level,
            instances=instances,qp=points,rank=qp_ranks[rank],reimbursement=reimbursement)
        rewards["bonus"] = quest_bonus_offers(key,level)
        quest_publications[key] = dict(period=period,rewards=rewards)

    def quest_reward(key,run=None):
        original = quest_definitions[key]["rewards"]
        if run is not None:
            return run.get("rewards",original)
        if key in quest_publications:
            return quest_publications[key]["rewards"]
        rewards = quest_fixed_reward(quest_definitions[key])
        if key in quest_bonus_goals:
            rewards["bonus"] = quest_bonus_offers(key,rewards.get("reward_level",player["level"]))
        return rewards

    def reward_cells(rewards):
        cells = [(k,rewards[k]) for k in ("gold","xp") if rewards.get(k)]
        cells.extend(rewards.get("items",{}).items())
        return [cells[i:i+reward_columns] for i in range(0,len(cells),reward_columns)]

screen reward_grid(rewards):
    if rewards.get("reward_level"):
        $ offer_level = rewards["reward_level"]
        $ points = rewards["qp"]
        $ rank = rewards["rank"]
        text _("Ур. [offer_level] · [points] QP · [rank]") color "#FFD381" size 30
    for line in reward_cells(rewards):
        hbox:
            spacing 12
            for key, amount in line:
                $ currency = key in ("gold","xp")
                $ tint = "#FFD381" if currency else item_rarity(key)[1]
                $ path = "images/ui/dungeon_findings/coin_purse.webp" if key=="gold" else "images/ui/encyclopedia/star_filled.webp" if key=="xp" else equipment_icon(key)
                button:
                    xysize (158,182)
                    background Solid(tint)
                    padding (4,4)
                    tooltip (_("Золото") if key=="gold" else _("Опыт") if key=="xp" else forge_item_name(key))
                    action Show("reward_card",reward_id=key,instance=rewards.get("instances",{}).get(key))
                    frame:
                        background Solid("#281B34")
                        xfill True
                        yfill True
                        padding (4,4)
                        vbox:
                            xalign .5
                            if path:
                                add Transform(path,xysize=(116,116),fit="contain") xalign .5
                            else:
                                text "?" size 76 xalign .5
                            text (("XP ×" if key=="xp" else "×")+str(amount)) size 30 color tint xalign .5

    $ reward_hint = GetTooltip()
    if reward_hint:
        text reward_hint size 29 color "#FFF1C1" xmaximum 870

screen reward_card(reward_id,instance=None):
    modal True
    zorder 190
    key "game_menu" action Hide("reward_card")
    $ title = _("Золото") if reward_id=="gold" else _("Опыт") if reward_id=="xp" else forge_item_name(reward_id)
    use nyra_player_panel(title,_("Закрыть"),Hide("reward_card"),(1400,1060)):
        viewport:
            pos (90,175)
            xysize (1200,770)
            mousewheel True
            draggable True
            vbox:
                spacing 16
                if reward_id not in ("gold","xp"):
                    use inventory_item_details(reward_id,40,32)
                    if instance:
                        use gear_offer(instance)
                else:
                    text title size 40
