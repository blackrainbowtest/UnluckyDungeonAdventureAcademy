default forge_known = {}
default forge_completed = {}
default forge_owned_tools = {}
default forge_job = None
default craft_mastery = {}
default nyra_starting_strength = None

define craft_mastery_labels = (
    ("forge", _("Кузнечное дело")), ("alchemy", _("Алхимия")), ("cooking", _("Кулинария")),
)

init python:
    from collections import Counter

    def craft_gain(skill, points=1):
        craft_mastery[skill] = craft_mastery.get(skill, 0) + points

    def craft_mastery_level(skill):
        return 1 + craft_mastery.get(skill, 0) // 5

    def forge_initial_friendship():
        strength = nyra_starting_strength
        if strength is None:
            strength = player["stats"]["atk"] + player["stats"]["vit"]
        return min(25, 5 + 4 * max(0, strength - 10))

    def forge_item_name(item_id):
        return renpy.translate_string(item_database[item_id]["name"])

    def forge_ingredient_text(ingredients):
        return ", ".join("{} ×{}".format(forge_item_name(item_id), amount) for item_id, amount in ingredients)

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
        renpy.notify(academy_buy_item(item_id, forge_material_buy_price(item_id)))
        renpy.retain_after_load()

    def forge_material_buy_price(item_id):
        return shop_retail_price(item_database[item_id]["value"])

    def forge_material_requirements(ingredients, fuel, fuel_count):
        needed = Counter()
        for item_id, amount in ingredients:
            needed[item_id] += amount
        needed[fuel] += fuel_count
        return needed

    def forge_missing_purchase(item_id, repair, fuel_selected):
        _base, ingredients, fuel, minimum, _tools, _points = forge_required(item_id, repair)
        needed = forge_material_requirements(ingredients, fuel, max(minimum, fuel_selected))
        stock = dict(academy_shop_buy_stock + expedition_shop_buy_stock)
        stock.update((item_id, item_database[item_id]["value"]) for item_id in forge_supply_ids)
        available, unavailable = {}, {}
        cost = 0
        for material, amount in needed.items():
            missing = amount - inventory_count(material)
            if missing <= 0:
                continue
            if material in stock:
                available[material] = missing
                cost += missing * shop_retail_price(stock[material])
            else:
                unavailable[material] = missing
        return available, unavailable, cost

    def forge_purchase_missing(bench):
        available, _unavailable, cost = forge_missing_purchase(bench["item"], bench["serial"] is not None, bench["fuel"])
        if not available:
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
        return base, ingredients, fuel, minimum, tools, points

    def forge_available_base(base):
        if base is None:
            return None
        candidates = [stack for stack in inventory["slots"]["equipment"]
                      if equipment_is_unit(stack) and stack[0] == base]
        return min(candidates, key=lambda stack: (equipment_is_worn(stack), equipment_durability(stack)))[2] if candidates else None

    def forge_start_problem(item_id, repair_serial, materials, fuel_count):
        repair = repair_serial is not None
        if item_id not in forge_recipes or (not repair and item_id not in forge_known):
            return _("Сначала спроси Айронклад о рецепте.")
        base, ingredients, fuel, minimum, tools, _points = forge_required(item_id, repair)
        if not repair and base is None and inventory_occupied("equipment") >= inventory_capacity("equipment"):
            return _("В сумке нет места для готового предмета.")
        if not all(tool in forge_owned_tools for tool in tools):
            return _("Не хватает инструментов.")
        if Counter(dict(ingredients)) != Counter(dict((key, amount) for key, amount in materials if key)):
            return _("Заполни все слоты подходящими материалами и количеством.")
        if not minimum <= fuel_count <= minimum + 3:
            return _("Добавь нужное количество топлива.")
        needed = forge_material_requirements(ingredients, fuel, fuel_count)
        if any(inventory_count(key) < amount for key, amount in needed.items()):
            return _("Не хватает материалов или топлива в сумке.")
        if base and forge_available_base(base) is None:
            return renpy.translate_string(_("В сумке нет основы: {item}.")).format(item=forge_item_name(base))
        if repair:
            stack = equipment_stack(repair_serial)
            if not stack or stack[0] != item_id or equipment_durability(stack) >= equipment_max_durability(stack):
                return _("Эта вещь не нуждается в ремонте.")
        return None

    def forge_begin(item_id, repair_serial, materials, fuel_count):
        problem = forge_start_problem(item_id, repair_serial, materials, fuel_count)
        if problem:
            renpy.notify(problem)
            return None
        base, ingredients, fuel, _minimum, _tools, points = forge_required(item_id, repair_serial is not None)
        needed = forge_material_requirements(ingredients, fuel, fuel_count)
        base_serial = forge_available_base(base)
        for key, amount in needed.items():
            inventory_remove(key, amount)
        return ForgeSession(item_id, repair_serial, base_serial, points, fuel_count)

    def forge_repair_max(current, maximum, chance):
        best = max(1, maximum - 2)
        worst = max(1, maximum // 2)
        restored = worst + (best - worst) * chance // 100
        return max(min(maximum, current + 1), restored)

    def forge_resolve(job):
        chance = job.chance()
        is_repair = job.repair_serial is not None
        success = renpy.random.randrange(100) < chance if is_repair else chance > 30
        rank = item_database[job.item_id].get("rarity", "common")
        if is_repair:
            stack = equipment_stack(job.repair_serial)
            target = forge_repair_max(equipment_durability(stack), equipment_max_durability(stack), chance)
            equipment_max_condition[stack[2]] = target
            equipment_condition[stack[2]] = target
            player_sync_mana_capacity()
            message = _("Удачный ремонт. Прочность {value}/{value}.") if success else _("Частичный ремонт. Прочность {value}/{value}.")
            result = renpy.translate_string(message).format(value=target)
        elif success:
            if job.base_serial is not None:
                slots = inventory["slots"]["equipment"]
                old = equipment_stack(job.base_serial)
                if old is None:
                    return _("Основа для улучшения исчезла из сумки.")
                slots[slots.index(old)] = (job.item_id, 1, job.base_serial)
                equipment_condition[job.base_serial] = item_database[job.item_id]["durability"]
                equipment_max_condition.pop(job.base_serial, None)
                serial = job.base_serial
            else:
                if not inventory_add(job.item_id):
                    return _("В сумке нет места для готового предмета.")
                serial = equipment_serial
            equipment_craft_qualities[serial] = chance
            if job.base_serial is not None:
                player_sync_mana_capacity()
            nyra_adventure_stats["equipment_forged"] = achievement_forged() + 1
            forge_completed[job.item_id] = True
            achievement_event("forge")
            message = _("Выковано: {item}.")
            result = renpy.translate_string(message).format(item=forge_item_name(job.item_id))
        else:
            result = _("Ковка не удалась. Топливо и материалы израсходованы.")
        if success:
            craft_gain("forge", 1 if is_repair else tuple(forge_tiers).index(rank) + 1)
        return result

    class ForgeSession:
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
            self.x, self.y = renpy.random.choice(forge_strike_positions)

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
            self.x, self.y = renpy.random.choice([pos for pos in forge_strike_positions if pos != previous])

        def tick(self):
            self.age += 1
            if self.age >= self.beat_ticks:
                self.mark = None
                return self.next_beat()

        def hit(self):
            self.mark = self.phase()[2]
            self.score = max(0, self.score + self.mark)
            return self.next_beat()

    def alchemy_brew(item_id):
        ingredients = alchemy_recipes[item_id]
        slots = inventory["slots"]["resources"]
        if any(inventory_ingredient_portions(key) < amount for key, amount in ingredients):
            return
        before = slots[:]
        for key, amount in ingredients:
            for portion_index in range(amount):
                inventory_take_portion(key)
        if not inventory_add(item_id):
            slots[:] = before
            renpy.notify(_("В сумке нет места для результата."))
            return
        craft_gain("alchemy")
        renpy.retain_after_load()
        renpy.notify(renpy.translate_string(_("Приготовлено: {dish}.")).format(dish=forge_item_name(item_id)))

    def dungeon_roll_forge_material(difficulty, rng=None):
        rng = renpy.random if rng is None else rng
        odds = {
            "common": 54 + 4 * difficulty, "uncommon": 26 + 4 * difficulty,
            "rare": 10 + 4 * difficulty, "epic": 2 + 2 * difficulty, "legendary": 1,
        }
        luck = daily_food_bonuses.get("luck", 0)
        ranks = tuple(odds)[:3 + min(2, max(0, difficulty - 1))]
        weights = [odds[rank] + (luck / 2 if rank in ("rare", "epic", "legendary") else 0) for rank in ranks]
        rank = rng.choices(ranks, weights=weights)[0]
        item_id = rng.choice(forge_chest_materials[rank])
        return item_id, rng.randint(1, 3) if rank == "common" else rng.randint(1, 2) if rank == "uncommon" else 1

define forge_strike_positions = ((366, 390), (774, 338), (1160, 430), (1570, 325),
                                (1900, 532), (1530, 800), (1100, 690), (770, 800), (405, 718))
