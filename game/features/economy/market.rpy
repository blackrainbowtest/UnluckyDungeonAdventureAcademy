default market_stock = {}
default goblin_deal_day = -1
default market_factor = 1.0

init python:
    market_profiles = {"morvel":(1,18,(.25,.36,.24,.12,.03,0)),"forge":(1,20,(.45,.35,.15,.045,.005,0)),"academy":(1,12,(.75,.20,.05,0,0,0)), "expedition":(4,14,(.25,.35,.25,.12,.025,.005)),
                       "elite":(10,10,(.15,.30,.35,.15,.048,.002))}
    market_amounts = ((10,30),(5,15),(2,5),(1,2),(1,1),(1,1))
    market_rates = dict(normal=1.25,expensive=1.50,sale=1.05,sell=.4,specialist=.55,reputation=.65)
    def market_price(value,ratio=1,rate="normal"):
        price = value*(.2+.8*ratio)*max(.8,min(1.5,market_factor))*market_rates[rate]
        if market_rates[rate]<1:
            return max(0,min(math.floor(price),math.floor(value*.8*1.05*(.2+.8*ratio))))
        return math.ceil(price)

    def market_terms(shop):
        day = quest_now() // 24
        offset = ("academy", "forge", "expedition", "morvel", "elite").index(shop)
        phase = (day + offset) % 7
        rate = "sale" if phase == 5 else "expensive" if phase == 6 else "normal"
        discount = 3 * guild_rank_steps.index(guild_rank()) if guild_rank() else 0
        return rate, discount

    def market_offer(value, shop):
        rate, discount = market_terms(shop)
        return market_price(value * (100 - discount) / 100, rate=rate)

    def market_notice(shop):
        rate, discount = market_terms(shop)
        title = {"normal": _("Обычные цены"), "sale": _("Распродажа · −16%"), "expensive": _("Наценка · +20%")}[rate]
        return renpy.translate_string(title) + renpy.translate_string(_("  ·  Скидка гильдии {}%")).format(discount)

    def market_unlocked(key,shop):
        rank = power_rank(key)
        if key in tonic_items and "alchemy" not in academy_completed_subjects:
            return False
        if shop=="expedition" and rank==5:
            return guild_rank() in ("D","C") and player["level"]>=15
        if shop=="expedition" and rank>=3:
            return guild_rank() in (("D","C") if rank>=4 else ("E","D","C")) and player["level"] >= (10 if rank>=4 else 5)
        if shop=="forge" and rank>=2:
            return max(craft_mastery_level(s) for s in ("alchemy","forge","sewing")) >= rank or player["level"]>=2*rank
        return True

    def resale_limit(key,stack):
        # Верхняя граница выкупа по стоимости расходников без топлива и основы.
        if key in nyra_equipment_items:
            data = gear_data(stack)
            if data["source_type"]!="craft":
                return None
            return data.get("resale_limit")
        if key in alchemy_recipes:
            recipes = [k for k in alchemy_recipes if k==key or (k in alchemy_variants and alchemy_variants[k][0]==key)]
            cost = min(sum(resource_vp(i)*n/item_database[i].get("uses",1) for i,n in alchemy_recipes[r]) for r in recipes)
            return max(1,math.floor(cost*.9))

    def market_refresh(shop):
        day = quest_now()//24
        level,count,weights = market_profiles[shop]
        if shop=="expedition":
            level = min(50,max(level,player["level"]-1))
        catalog = academy_shop_buy_stock if shop=="academy" else expedition_shop_buy_stock
        if shop=="morvel":
            catalog = [(k,resource_vp(k)) for k in dict.fromkeys(i for ingredients in alchemy_recipes.values() for i,n in ingredients)]
        if shop=="forge":
            catalog = [(k,resource_vp(k)) for k in forge_supply_ids]
        ctx = dict(shop=shop)
        state = market_stock.setdefault(shop,{})
        access = (market_factor, player["level"], guild_rank(), "alchemy" in academy_completed_subjects,
                  max(craft_mastery_level(s) for s in ("alchemy","forge","sewing")))
        if state.get("day",-1)>=day and state.get("access")==access:
            return
        rows = state.setdefault("rows",{})
        for key,entry in list(rows.items()):
            if day>=entry["until"] or key not in dict(catalog):
                del rows[key]
            else:
                value = entry["instance"]["reference_vp"] if entry["instance"] else resource_vp(key)
                entry["price"] = market_offer(value,shop)
        pool = [k for k in dict(catalog) if k not in rows and power_available(k,"shop",ctx)]
        staples = (list(pool) if shop=="morvel" else
                   [k for k in pool if academy_shop_category(k) not in ("equipment","resource")])
        pool = [k for k in pool if k not in staples]
        selected = list(staples)
        occupied = sum(k in tonic_items if shop=="morvel" else academy_shop_category(k) in ("equipment","resource") for k in rows)
        vacancies = max(0,count-occupied)
        for i in range(vacancies):
            ranks = sorted(set(power_rank(k) for k in pool if weights[power_rank(k)]))
            if not ranks:
                break
            rank = renpy.random.choices(ranks,weights=[weights[r] for r in ranks])[0]
            key = renpy.random.choice([k for k in pool if power_rank(k)==rank])
            selected.append(key)
            pool.remove(key)
        for key in selected:
            rank = power_rank(key)
            rules = item_database[key].get("availability",{})
            instance = None
            amount = renpy.random.randint(*market_amounts[rank])
            value = resource_vp(key)
            if key in nyra_equipment_items:
                instance = power_generate(key,"shop",level,context=ctx)
                if not instance:
                    continue
                value,amount = instance["reference_vp"],1
            weekly = rules.get("refresh_type","weekly" if rank else "daily")=="weekly"
            if key in tonic_items:
                amount = min(amount,3)
            rows[key] = dict(stock_id=(shop,day,key),left=min(amount,rules.get("stock_limit",amount)),instance=instance,
                             price=market_offer(value,shop),until=day+(7-(day-1)%7 if weekly else 1))
        state["day"] = day
        state["access"] = access

    def goblin_offer(shop, price):
        # One concession shared by both counters. Integer prices never drop below 80%.
        day = quest_now() // 24
        if shop not in ("academy", "expedition") or goblin_deal_day >= day or inventory["gold"] >= price:
            return None
        reduced = price - price // 5
        return (day, reduced) if reduced < price else None

    def market_buy(shop,key,quote,deal=None):
        global goblin_deal_day
        market_refresh(shop)
        entry = market_stock.get(shop,{}).get("rows",{}).get(key)
        if not entry or not entry["left"] or entry["price"]!=quote or entry["until"]<=quest_now()//24 or not power_available(key,"shop",dict(shop=shop)):
            return _("Товар недоступен.")
        if deal is not None:
            if deal != goblin_offer(shop, quote):
                return _("Товар недоступен.")
            quote = deal[1]
        if inventory["gold"]<quote:
            return _("Не хватает золота.")
        if not inventory_add(key,instance=entry["instance"]):
            return _("В сумке нет места для покупки.")
        inventory_spend_gold(quote)
        if deal is not None:
            goblin_deal_day = deal[0]
        entry["left"] -= 1
        quest_event("buy",key)
        return _("Покупка добавлена в сумку.")

    def market_refresh_all():
        for shop in ("academy","expedition","forge","morvel"):
            market_refresh(shop)

    def market_supply(key,shops):
        for shop in shops:
            entry = market_stock.get(shop,{}).get("rows",{}).get(key)
            if entry and entry["left"] and entry["until"]>quest_now()//24 and power_available(key,"shop",dict(shop=shop)):
                return entry

    def market_reserve_order(order,shops):
        entries = [(market_supply(k,shops),amount) for k,amount in order.items()]
        if any(not row or row["left"]<amount for row,amount in entries):
            return False
        for row,amount in entries:
            row["left"] -= amount
        return True

    def market_buy_resources(order, cost, shops):
        # Caller recalculates the recipe quote and checks it against the UI.
        if cost < 0 or inventory["gold"] < cost:
            renpy.notify(_("Не хватает золота."))
            return False
        draft = inventory_resource_draft(order)
        if draft is None:
            renpy.notify(_("В сумке нет места для всей покупки."))
            return False
        if not market_reserve_order(order, shops):
            return False
        inventory["slots"]["resources"][:] = draft
        inventory_spend_gold(cost)
        for key, count in order.items():
            quest_event("buy", key, count)
            quest_event("obtain", key, count)
        return True

    def market_alchemy_quote(recipe,only=None):
        order = []
        for key,need in alchemy_recipes[recipe]:
            if only and only!=key:
                continue
            missing = need-inventory_ingredient_portions(key)
            if missing<=0:
                continue
            entry = market_supply(key,("morvel","academy","forge","expedition"))
            stock = entry["left"] if entry else 0
            price = (entry["price"]*105+99)//100 if entry else 0
            count = min(stock,math.ceil(missing/item_database[key].get("uses",1)))
            order.append((key,stock,price,count))
        return tuple(order)

    def market_alchemy_buy(recipe,quote,only=None):
        if not alchemy_known(recipe) or quote!=market_alchemy_quote(recipe,only):
            renpy.notify(_("Покупка изменилась. Проверь количество и стоимость."))
            return
        order = {k:n for k,left,p,n in quote if n}
        cost = sum(p*n for k,left,p,n in quote)
        if not order:
            return
        if not market_buy_resources(order, cost, ("morvel","academy","forge","expedition")):
            return
        renpy.retain_after_load()
