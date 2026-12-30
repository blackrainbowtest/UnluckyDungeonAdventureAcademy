# Цель, субъект, количество, подпись, предмет из независимого бюджета.
define quest_bonus_goals = {
    "academy_slime_order": (
        ("kill","slime",2,_("Победи двух слизней"),"tonic_spd"),
        ("kill","beetle",1,_("Победи пещерного жука"),"health_potion")),
    "guild_forest_patrol": (
        ("gather","forest_mushroom",2,_("Собери сумеречные грибы"),"tonic_poison_resistance"),
        ("kill","beetle",1,_("Победи жука в учебном подземелье"),"mana_potion")),
    "guild_amber_supply": (
        ("gather","forest_amber",2,_("Собери два янтаря после принятия"),"tonic_stun_resistance"),),
    "guild_cave_patrol": (
        ("chest",None,1,_("Открой сундук"),"tonic_fire_resistance"),
        ("room",None,4,_("Посети четыре новые комнаты"),"tonic_damage_reduction"),
        ("gather","copper_ore",2,_("Добудь медную руду"),"tonic_block_chance")),
}
default quest_pending_bonus = {}

init python:
    def quest_bonus_offers(key,level):
        offers = []
        for kind,subject,required,title,item in quest_bonus_goals.get(key,()):
            qp = quest_points(dict(objectives=((kind,subject,required),)))
            scale = 1 + quest_level_step*(level-1)
            budget = round(2*qp*scale)
            price = resource_vp(item)
            items = {}
            if price<=budget and level>=item_database[item].get("availability",{}).get("min_player_level",1):
                items[item] = 1
                budget -= price
            offers.append(dict(kind=kind,subject=subject,required=required,title=title,qp=qp,
                               reward=dict(items=items,gold=budget,xp=round(.25*qp*scale))))
        return offers

    def quest_bonus_event(run,kind,subject,amount):
        for i,offer in enumerate(run.get("rewards",{}).get("bonus",())):
            if kind==offer["kind"] and offer["subject"] in (None,subject):
                counts = run.setdefault("bonus_counts",{})
                counts[i] = min(offer["required"],counts.get(i,0)+amount)

    def quest_collect_bonus():
        for key,count in list(quest_pending_bonus.items()):
            while count and inventory_add(key):
                count -= 1
                if count:
                    quest_pending_bonus[key] = count
                else:
                    del quest_pending_bonus[key]
        if quest_pending_bonus:
            renpy.notify(_("Освободи место и забери оставшиеся бонусы в журнале."))
        renpy.retain_after_load()

    def quest_pay_bonus(run):
        if run["state"]!="claimed" or run.get("bonus_paid"):
            return
        run["bonus_paid"] = True
        total_xp = 0
        earned = False
        for i,offer in enumerate(run.get("rewards",{}).get("bonus",())):
            if run.get("bonus_counts",{}).get(i,0)<offer["required"]:
                continue
            earned = True
            reward = offer["reward"]
            inventory_gain_gold(reward["gold"])
            xp,points = gain_player_exp(reward["xp"])
            total_xp += xp
            notify_player_level(points)
            for key,count in reward["items"].items():
                quest_pending_bonus[key] = quest_pending_bonus.get(key,0)+count
        if earned:
            quest_collect_bonus()
        return total_xp
