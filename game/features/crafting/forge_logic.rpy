default forge_known = {}
default forge_completed = {}
default forge_owned_tools = {}
default forge_job = None
init python:
    from collections import Counter

    def forge_buy_tool(tool_id):
        if tool_id in forge_owned_tools:
            return
        price = shop_retail_price(forge_tools[tool_id][1])
        if inventory["gold"] < price:
            renpy.notify(_("Не хватает золота."))
            return
        inventory_spend_gold(price)
        forge_owned_tools[tool_id] = True
        renpy.retain_after_load()

    def forge_buy_material(item_id):
        renpy.notify(market_buy("forge",item_id,forge_material_buy_price(item_id)))
        renpy.retain_after_load()

    def forge_material_buy_price(item_id):
        entry = market_supply(item_id,("forge",))
        return entry["price"] if entry else shop_retail_price(resource_vp(item_id))

    def forge_material_requirements(ingredients, fuel, fuel_count):
        needed = Counter()
        for item_id, amount in ingredients:
            needed[item_id] += amount
        if fuel_count:
            needed[fuel] += fuel_count
        return needed

    def forge_purchase_stock():
        stock = dict(academy_shop_buy_stock + expedition_shop_buy_stock)
        stock.update((item_id, item_database[item_id]["value"]) for item_id in forge_supply_ids)
        return {k:market_supply(k,("forge","expedition","academy"))["price"] for k in stock if market_supply(k,("forge","expedition","academy"))}

    def forge_missing_purchase(item_id, repair, fuel_selected):
        _base, ingredients, fuel, minimum, _tools, _points = forge_required(item_id, repair)
        needed = forge_material_requirements(ingredients, fuel, max(minimum, fuel_selected))
        stock = forge_purchase_stock()
        available, unavailable = {}, {}
        cost = 0
        for material, amount in needed.items():
            missing = amount - inventory_count(material)
            if missing <= 0:
                continue
            if material in stock and market_supply(material,("forge","expedition","academy"))["left"]>=missing:
                available[material] = missing
                cost += missing * stock[material]
            else:
                unavailable[material] = missing
        return available, unavailable, cost

    def forge_purchase_missing(bench, quote=None):
        available, _unavailable, cost = forge_missing_purchase(bench["item"], bench["serial"] is not None, bench["fuel"])
        if not available:
            return
        if quote is not None and (available, cost) != quote:
            renpy.notify(_("Покупка изменилась. Проверь количество и стоимость."))
            return
        if inventory["gold"] < cost:
            renpy.notify(_("Не хватает золота."))
            return
        slots = inventory["slots"]["resources"]
        draft = slots[:]
        limit = inventory_resource_capacity()
        for material, amount in available.items():
            if not _inventory_place(draft, material, amount, item_database[material]["max_stack"], limit):
                renpy.notify(_("В сумке нет места для всей покупки."))
                return
        if not market_reserve_order(available,("forge","expedition","academy")):
            return
        slots[:] = draft
        inventory_spend_gold(cost)
        for item_id, amount in available.items():
            quest_event("buy", item_id, amount)
            quest_event("obtain", item_id, amount)
        forge_quick_fill(bench)
        renpy.retain_after_load()

    def forge_required(item_id, repair=False):
        rank = item_database[item_id].get("rarity", "common")
        base, ingredients = forge_recipes[item_id]
        fuel, minimum, tools, points = forge_tiers[rank]
        if repair:
            return None, ((ingredients[0][0], 1),), fuel, max(1, minimum - 1), tools, max(27, points // 2)
        plan = craft_plan(item_id,craft_level)
        sewing = item_id in sewing_recipes
        return base, plan["ingredients"], fuel, 0 if sewing else minimum, () if sewing else tools, points

    def forge_available_base(base):
        if base is None:
            return None
        candidates = [stack for stack in inventory["slots"]["equipment"]
                      if equipment_is_unit(stack) and stack[0] == base and not gear_data(stack).get("bound") and not gear_data(stack).get("quest_locked")]
        return min(candidates, key=lambda stack: (equipment_is_worn(stack), equipment_durability(stack)))[2] if candidates else None

    def forge_start_problem(item_id, repair_serial, materials, fuel_count):
        repair = repair_serial is not None
        if item_id not in forge_recipes or (not repair and item_id not in forge_known):
            return _("Сначала спроси Айронклад о рецепте.")
        base, ingredients, fuel, minimum, tools, _points = forge_required(item_id, repair)
        if not repair:
            if inventory["gold"]<item_database[item_id].get("forge_fee",0):
                return _("Не хватает золота на ковку.")
            lo,hi = craft_limits(item_id)
            if not lo<=craft_level<=hi or not power_available(item_id,"craft"):
                return _("Уровень или рецепт пока недоступен.")
            plan = craft_plan(item_id,craft_level)
            if not energy_can_spend(plan["energy"]):
                return _("Недостаточно энергии.")
            if game_calendar["hour"]+plan["hours"]>=24:
                return _("До полуночи недостаточно времени.")
        if not repair and base is None and inventory_occupied("equipment") >= inventory_capacity("equipment"):
            return _("В сумке нет места для готового предмета.")
        if not all(tool in forge_owned_tools for tool in tools):
            return _("Не хватает инструментов.")
        if Counter(dict(ingredients)) != Counter(dict((key, amount) for key, amount in materials if key)):
            return _("Заполни все слоты подходящими материалами и количеством.")
        if not minimum <= fuel_count <= (minimum + 3 if minimum else 0):
            return _("Добавь нужное количество топлива.")
        needed = forge_material_requirements(ingredients, fuel, fuel_count)
        if any(inventory_count(key) < amount for key, amount in needed.items()):
            return _("Не хватает материалов или топлива в сумке.")
        if base and forge_available_base(base) is not None:
            old = equipment_stack(forge_available_base(base))
            owner = equipment_wearer(old)
            if owner and (craft_level>gear_owner_limit(owner) or item_database[base]["slot"]=="bag"):
                return _("Сними основу перед улучшением.")
        if base and forge_available_base(base) is None:
            return renpy.translate_string(_("В сумке нет основы: {item}.")).format(item=forge_item_name(base))
        if repair:
            stack = equipment_stack(repair_serial)
            if not stack or stack[0] != item_id or equipment_durability(stack) >= equipment_max_durability(stack):
                return _("Эта вещь не нуждается в ремонте.")
        return None

    def forge_repair_max(current,maximum,chance):
        return maximum

    def repair_price(stack):
        if not stack or equipment_durability(stack)>=equipment_max_durability(stack):
            return 0
        vp = gear_data(stack)["reference_vp"]
        return max(1,math.ceil(vp*.35*(1-equipment_durability(stack)/float(equipment_max_durability(stack)))))

    def repair_commit(serial,quote):
        stack = equipment_stack(serial)
        if not quote or repair_price(stack)!=quote or inventory["gold"]<quote:
            return _("Ремонт недоступен.")
        inventory_spend_gold(quote)
        gear_instances[serial]["durability_current"] = equipment_max_durability(stack)
        player_sync_mana_capacity()
        forge_fx("snip" if stack[0] in sewing_recipes else "blow")
        return _("Прочность восстановлена.")

    def forge_begin(item_id, repair_serial, materials, fuel_count, automatic=False):
        global craft_transaction,craft_result
        if repair_serial is not None or (automatic and not craft_auto(item_id)):
            return None
        problem = forge_start_problem(item_id,None,materials,fuel_count)
        if problem:
            renpy.notify(problem)
            return None
        base, ingredients, fuel, minimum, tools, points = forge_required(item_id)
        plan = craft_plan(item_id,craft_level)
        job = ForgeSession(item_id,None,forge_available_base(base),points,fuel_count)
        craft_transaction += 1
        craft_result = None
        job.tx = craft_transaction
        job.target = min(job.rounds*12,round(points*min(1.35,plan["difficulty"])))
        job.plan = plan
        job.level = craft_level
        job.automatic = automatic
        job.reserved = dict(forge_material_requirements(ingredients,fuel,fuel_count))
        job.stages = []
        job.errors = 0
        return job

    def forge_quality(job):
        q = craft_quality(job.stages) if getattr(job,"stages",None) else job.chance()
        if q>30 and not job.automatic:
            q = min(100,q+equipment_bonus("crafting_bonus"))
        return q

    def forge_resolve(job):
        global craft_result
        if getattr(job,"settled",False) or getattr(job,"tx",craft_transaction)!=craft_transaction:
            return _("Работа уже завершена.")
        job.settled = True
        key = job.item_id
        q = forge_quality(job)
        plan = getattr(job,"plan",None)
        old = equipment_stack(job.base_serial)
        if job.base_serial is not None and (not old or (equipment_is_worn(old) and (getattr(job,"level",1)>gear_owner_limit(equipment_wearer(old)) or item_database[old[0]]["slot"]=="bag"))):
            return _("Сними основу перед улучшением.")
        if not old and inventory_occupied("equipment")>=inventory_capacity("equipment"):
            return _("В сумке нет места для готового предмета.")
        fee = item_database[key].get("forge_fee",0)
        if plan and (inventory["gold"]<fee or not energy_can_spend(plan["energy"]) or game_calendar["hour"]+plan["hours"]>=24 or
                     any(inventory_count(k)<n for k,n in job.reserved.items())):
            return _("Условия изменились. Расходы отменены.")
        data = job.preview if hasattr(job,"preview") else power_generate(key,"craft",getattr(job,"level",1),q) if q>30 else None
        essence = getattr(job,"essence",None)
        if data and data.get("aw_slots") and (len(data["effects"])!=data["aw_slots"] or (essence and essence not in aw_options(key))):
            return _("Пробуждение не завершено. Расходы отменены.")
        if q>30 and not data:
            return _("Недостаточно бюджета для предмета. Расходы отменены.")
        if data:
            if old:
                slots = inventory["slots"]["equipment"]
                slots[slots.index(old)] = (key,1,job.base_serial)
                gear_install(job.base_serial,data)
                action_cue("upgrade", "item_fx")
                player_sync_mana_capacity()
            elif not inventory_add(key,instance=data):
                return _("В сумке нет места для готового предмета.")
        if data and essence:
            inventory_remove("essence_"+essence)
        if plan:
            if fee:
                inventory_spend_gold(fee)
            for k,n in job.reserved.items():
                inventory_remove(k,n)
            energy_spend(plan["energy"])
            for hour in range(plan["hours"]):
                calendar_advance_hour()
        if not data:
            return _("Работа не удалась. Материалы израсходованы.")
        craft_result = data
        forge_fx("snip" if key in sewing_recipes else "quench")
        xp = craft_record(craft_skill(key),key,q,getattr(job,"automatic",False),plan["difficulty"] if plan else None)
        nyra_adventure_stats["equipment_forged"] = achievement_forged()+1
        forge_completed[key] = True
        achievement_event("forge")
        return "{} · {} · +{} XP".format(forge_item_name(key),renpy.translate_string(craft_grade(q)),xp)

    class ForgeSession(renpy.python.RevertableObject):
        beat_ticks = 28
        phases = ((6, "#100B16D0", -6), (10, "#CB4054D5", -3), (14, "#E3BD54DF", 5),
                  (20, "#54D887E8", 12), (24, "#E3BD54DF", 5), (28, "#CB4054D5", -3))

        def __init__(self, item_id, repair_serial, base_serial, target, fuel):
            self.item_id = item_id
            self.repair_serial = repair_serial
            self.base_serial = base_serial
            self.target = target
            self.rounds = 3 + 3 * fuel
            self.round = 0
            self.age = 0
            self.score = 0
            self.mark = None
            self.x, self.y = renpy.random.choice(forge_strike_positions(self.item_id))

        def chance(self):
            return min(100, 100 * self.score // self.target)

        def phase(self):
            return next((row for row in self.phases if self.age < row[0]), self.phases[-1])

        def next_beat(self):
            self.round += 1
            if self.chance() == 100 or self.round >= self.rounds:
                return True
            self.age = 0
            previous = (self.x, self.y)
            self.x, self.y = renpy.random.choice([pos for pos in forge_strike_positions(self.item_id) if pos != previous])

        def tick(self):
            self.age += 1
            if self.age >= self.beat_ticks:
                self.mark = None
                return self.next_beat()

        def hit(self):
            self.last_strike = (self.x, self.y)
            self.mark = self.phase()[2]
            self.errors = getattr(self,"errors",0)+int(self.mark<0)
            self.score = max(0, self.score + self.mark)
            return self.next_beat()

    def alchemy_properties(key,score,tails,hp=0,mp=0,detail=None):
        budget = min(45, sum(resource_vp(k)*n for k,n in alchemy_recipes[key])//2)
        if detail is not None:
            # Manual designs add strength without spending it on duration.
            base = min(100+budget,70+score//2+10*int(key in alchemy_variants))
            strength = base + min(36,4*detail)
            barrier = int(key in tonic_items and tails>=2)
            return strength,tails,barrier,hp,mp
        turns = min(tails,budget//5)
        bonus = int(turns>=2 and budget>=turns*5+8)
        potency = min(100+budget-5*turns-8*bonus, 70+score//2+10*int(key in alchemy_variants))
        return potency, turns, bonus

    def alchemy_auto_brew(recipe):
        alchemy_brew(recipe,automatic=True)

    def alchemy_brew(item_id,automatic=False,errors=0,shape=None):
        if not alchemy_known(item_id) or (not automatic and not shape):
            return False
        if alchemy_missing_tools(item_id):
            renpy.notify(_("Сначала купи инструменты у Морвель."))
            return False
        if automatic and not craft_auto(item_id):
            return
        ingredients = alchemy_recipes[item_id]
        slots = inventory["slots"]["resources"]
        if any(inventory_ingredient_portions(key) < amount for key, amount in ingredients):
            return
        before = slots[:]
        for key, amount in ingredients:
            for portion_index in range(amount):
                inventory_take_portion(key)
        output = alchemy_variants[item_id][0] if item_id in alchemy_variants else item_id
        design = (craft_predict(item_id),0) if automatic else shape
        score = design[0]
        traits = alchemy_properties(item_id,*design)
        if not inventory_add(output,potion=traits):
            slots[:] = before
            renpy.notify(_("В сумке нет места для результата."))
            return
        forge_fx("brew")
        stage = craft_stage(score,True,errors)
        xp = craft_record("alchemy",item_id,stage["score"],automatic,difficulty=1.25 if item_id in alchemy_variants else 1.)
        renpy.retain_after_load()
        renpy.notify("{} · {}% · +{} XP".format(alchemy_name(item_id),stage["score"],xp))
        return True

define forge_blank_center = (1125, 585)
define forge_blank_size = 630
define forge_blank_targets = {
    "sword": ((155, 330), (255, 280), (305, 230), (405, 130)),
    "bow": ((105, 330), (205, 280), (305, 230), (355, 230)),
    "dagger": ((155, 380), (255, 280), (305, 230), (405, 130)),
    "hammer": ((155, 330), (205, 230), (305, 280), (355, 180)),
    "helmet": ((155, 280), (205, 180), (305, 180), (355, 330)),
    "breastplate": ((155, 230), (255, 180), (305, 280), (355, 330)),
}

init python:
    def forge_blank_kind(item_id):
        for keywords, kind in ((("dagger",), "dagger"), (("bow",), "bow"), (("hammer",), "hammer"),
                               (("sword", "rapier", "blade"), "sword")):
            if any(word in item_id for word in keywords):
                return kind
        return {"head": "helmet", "body": "breastplate"}.get(item_database.get(item_id, {}).get("slot"))

    def forge_strike_positions(item_id):
        points = forge_blank_targets.get(forge_blank_kind(item_id), ((205, 230), (305, 230), (255, 280)))
        cx, cy = forge_blank_center
        return [(cx + round((x - 256) * forge_blank_size / 512),
                 cy + round((y - 256) * forge_blank_size / 512)) for x, y in points]

    def forge_select_work(bench, item_id, serial=None):
        global craft_level
        workshop_room("sewing" if item_id in sewing_recipes else "forge")
        craft_level = craft_limits(item_id)[0] if item_id else 1
        bench.update(item=item_id, serial=serial, picker=None, fuel=0, materials=[(None, 0)] * 3)


    def forge_quick_fill(bench):
        item_id, serial = bench["item"], bench["serial"]
        _base, ingredients, fuel, minimum, _tools, _points = forge_required(item_id, serial is not None)
        supplied = [(key, amount) if inventory_has(key, amount) else (None, 0) for key, amount in ingredients]
        bench["materials"] = supplied + [(None, 0)] * (3 - len(supplied))
        bench["fuel"] = 0 if not minimum else min(max(minimum, bench["fuel"]), forge_fuel_stock(fuel, supplied))
        bench["picker"] = None

    def forge_fuel_stock(fuel, materials):
        reserved = sum(amount for item_id, amount in materials if item_id == fuel)
        return max(0, inventory_count(fuel) - reserved)

    def forge_set_ingredient(bench, index, item_id, amount):
        bench["materials"][index] = (item_id, amount)
        fuel,minimum = forge_required(bench["item"], bench["serial"] is not None)[2:4]
        bench["fuel"] = 0 if not minimum else min(bench["fuel"], forge_fuel_stock(fuel, bench["materials"]))
        bench["picker"] = None

    def forge_work_list(repair):
        if not repair:
            return [(item_id, None) for item_id in forge_recipes if item_id in forge_known]
        return [(stack[0], stack[2]) for stack in inventory["slots"]["equipment"]
                if equipment_is_unit(stack) and stack[0] in nyra_equipment_items
                and equipment_durability(stack) < equipment_max_durability(stack)]
