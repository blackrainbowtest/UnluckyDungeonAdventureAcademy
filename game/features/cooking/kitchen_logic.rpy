default kitchen_learned_recipes = {}
default kitchen_recipe_successes = {}
default kitchen_open = False
define kitchen_mastery_thresholds = (1, 3, 6, 12, 20)

init python:
    def kitchen_mastery(dish):
        return sum(kitchen_recipe_successes.get(dish, 0) >= threshold for threshold in kitchen_mastery_thresholds)

    def kitchen_knows_recipe(dish):
        return dish in kitchen_starter_recipes or dish in kitchen_learned_recipes

    def kitchen_read_scroll(scroll_id):
        dish = item_database[scroll_id]["unlocks_recipe"]
        if kitchen_knows_recipe(dish) or not inventory_remove(scroll_id):
            return
        kitchen_learned_recipes[dish] = True
        action_cue("scroll", "item_fx")
        renpy.retain_after_load()
        name = renpy.translate_string(item_database[dish]["name"])
        renpy.notify(renpy.translate_string(_("Изучен рецепт · {dish}")).format(dish=name))

    def kitchen_provisions(items, source, chance):
        if player["level"] > 5 or renpy.random.randrange(100) >= chance:
            return
        scroll = next((k for k in items if k in kitchen_scroll_items), None)
        dish = kitchen_scroll_items[scroll]["unlocks_recipe"] if scroll else renpy.random.choice(kitchen_starter_recipes)
        ingredients = [k for k in kitchen_recipes[dish] if power_available(k,source)]
        for k in renpy.random.sample(ingredients, min(len(ingredients), 2 if scroll or source=="chest" else 1)):
            items[k] = items.get(k,0)+1

    def kitchen_roll_scroll(chance, reserved=None, rng=None):
        rng = renpy.random if rng is None else rng
        reserved = reserved or {}
        if rng.randrange(10000) >= round(chance * 100):
            return {}
        eligible = [scroll_id for scroll_id, item in kitchen_scroll_items.items()
                    if not kitchen_knows_recipe(item["unlocks_recipe"])
                    and not inventory_has(scroll_id) and not reserved.get(scroll_id)]
        levels = {"common":1, "uncommon":3, "rare":6, "epic":10, "legendary":15, "mythical":20}
        eligible = [k for k in eligible if levels[kitchen_scroll_items[k]["rarity"]] <= player["level"]]
        if not eligible:
            return {}
        return {rng.choice(eligible): 1}

    def kitchen_recipe_amounts(dish):
        ingredients = kitchen_recipes[dish]
        return {item_id: ingredients.count(item_id) for item_id in dict.fromkeys(ingredients)}

    def kitchen_missing_purchase(dish, only=None):
        prices = academy_shop_base_prices if academy_location_available("academy_hall") else {}
        available, unavailable = {}, {}
        cost = 0
        for item_id, required in kitchen_recipe_amounts(dish).items():
            if only is not None and item_id != only:
                continue
            missing = required - inventory_ingredient_portions(item_id)
            if missing <= 0:
                continue
            if item_id in prices:
                portions = item_database[item_id].get("uses", 1)
                units = (missing + portions - 1) // portions
                entry = market_supply(item_id,("academy",))
                if not entry or entry["left"]<units:
                    unavailable[item_id] = missing
                    continue
                available[item_id] = units
                cost += entry["price"] * units
            else:
                unavailable[item_id] = missing
        return available, unavailable, cost

    def kitchen_purchase_missing(dish, only=None, quote=None):
        if not kitchen_knows_recipe(dish):
            return
        available, unavailable, cost = kitchen_missing_purchase(dish, only)
        if not available or unavailable:
            return
        if quote is not None and (available, cost) != quote:
            renpy.notify(_("Покупка изменилась. Проверь количество и стоимость."))
            return
        if not market_buy_resources(available, cost, ("academy",)):
            return
        kitchen_select_recipe(dish)
        renpy.retain_after_load()

    class KitchenPreparation(renpy.python.RevertableObject):
        def __init__(self, dish, use_recipe=True):
            self.dish = dish
            self.use_recipe = use_recipe
            self.settled = False

        def finish(self, quality, automatic=False):
            if self.settled:
                return False
            self.settled = True
            if self.use_recipe:
                kitchen_select_recipe(self.dish, retain=False)
            if kitchen_selected_dish() != self.dish:
                return False
            self.stage = craft_stage(quality,True,int(quality<100))
            return day_02_cook_breakfast(quality=self.stage["score"],automatic=automatic)

    class KitchenTiming:
        step_size = 2
        required_hits = 1
        hits = 0
        quality = 100

        def __init__(self, tutorial=False, dish=None):
            self.tutorial = tutorial
            rank = kitchen_dish_rarity.get(dish, "common")
            self.required_hits, self.target_radius = {
                "common": (1, 13), "uncommon": (1, 11), "rare": (2, 9),
                "epic": (2, 7), "legendary": (3, 6), "mythical": (3, 5),
            }[rank]
            self.target_radius += 0 if tutorial else craft_mastery_level("cooking")-1
            self.radius = 14 if tutorial else self.target_radius
            self.center = 50 if tutorial else renpy.random.randint(self.radius, 100 - self.radius)
            self.step = 0

        def tick(self):
            self.step = (self.step + self.step_size) % 200

        def position(self):
            return 100 - abs(100 - self.step)

        def rating(self):
            distance = max(0, abs(self.position() - self.center) - self.radius)
            return max(0, 100 - 2 * distance)

        def complete_toss(self, rating):
            if self.required_hits == 1 or rating <= 30:
                return rating
            self.quality = min(self.quality, rating)
            if rating == 100:
                self.hits += 1
                if self.hits == self.required_hits:
                    return self.quality
                self.radius = self.target_radius
                previous = self.center
                centers = [center for center in range(self.radius, 101 - self.radius)
                           if abs(center - previous) > 2 * self.radius]
                self.center = renpy.random.choice(centers)
            self.step = 0

define day_02_breakfast_ingredients = ("bread", "jam")
default day_02_breakfast_slots = (None, None, None, None)
default kitchen_active_recipe = None

init python:
    def day_02_breakfast_available_amount(index, item_id):
        reserved = day_02_breakfast_slots.count(item_id) - (day_02_breakfast_slots[index] == item_id)
        return max(0, inventory_ingredient_portions(item_id) - reserved)

    def day_02_set_breakfast_slot(index, item_id):
        global day_02_breakfast_slots
        if item_id is not None and not day_02_breakfast_available_amount(index, item_id):
            return
        if item_id and item_id != day_02_breakfast_slots[index]:
            game_fx("chop")
        day_02_breakfast_slots = day_02_breakfast_slots[:index] + (item_id,) + day_02_breakfast_slots[index + 1:]
        renpy.retain_after_load()

    def kitchen_has_ingredients(ingredients):
        return all(inventory_ingredient_portions(item_id) >= ingredients.count(item_id)
                   for item_id in set(ingredients))

    def kitchen_selected_dish(tutorial=False):
        ingredients = tuple(item_id for item_id in day_02_breakfast_slots if item_id)
        if not ingredients or not kitchen_has_ingredients(ingredients):
            return None
        if tutorial:
            return "bread_with_jam" if tuple(sorted(ingredients)) == day_02_breakfast_ingredients else None
        return next((dish for dish, recipe in kitchen_recipes.items() if sorted(ingredients) == sorted(recipe)),
                    "spoiled_food")

    def kitchen_select_recipe(dish, retain=True):
        global day_02_breakfast_slots, kitchen_active_recipe
        if not kitchen_knows_recipe(dish):
            return
        kitchen_active_recipe = dish
        ingredients = kitchen_recipes[dish]
        remaining = {item_id: inventory_ingredient_portions(item_id) for item_id in set(ingredients)}
        slots = []
        for item_id in ingredients:
            if remaining[item_id] > 0:
                slots.append(item_id)
                remaining[item_id] -= 1
            else:
                slots.append(None)
        day_02_breakfast_slots = tuple(slots) + (None,) * (4 - len(slots))
        if retain:
            if any(slots):
                game_fx("chop")
            renpy.retain_after_load()

    def day_02_cook_breakfast(tutorial=False, quality=100, automatic=False, story_meal=False):
        global day_02_breakfast_slots
        dish = kitchen_selected_dish(tutorial)
        if not dish:
            return False

        if automatic and (not craft_auto_ready(dish) or quality <= 30):
            return False
        if quality>30 and not automatic:
            quality = min(100,quality+equipment_bonus("cooking_bonus"))
        if quality <= 30:
            if tutorial:
                return False
            dish = "spoiled_food"
        resource_slots = inventory["slots"]["resources"]
        previous_slots = resource_slots[:]
        for item_id in day_02_breakfast_slots:
            if item_id is not None:
                inventory_take_portion(item_id)
        if not inventory_add(dish, allow_overflow=tutorial or story_meal, food_quality=quality):
            resource_slots[:] = previous_slots
            return False
        day_02_breakfast_slots = (None,) * len(day_02_breakfast_slots)
        if automatic:
            inventory_spend_gold(craft_auto_fee)
        game_fx("cook")
        if dish != "spoiled_food":
            if not kitchen_knows_recipe(dish):
                kitchen_learned_recipes[dish] = True
            craft_record("cooking",dish,quality,automatic)
            quest_event("cook", dish)
        return dish

init python:
    def food_bonuses(item_id, quality=100):
        base = item_database[item_id].get("food_bonus", {})
        return {key: value * quality // 100 for key, value in base.items()
                if value * quality // 100 > 0}

    def food_satiety_points(item_id):
        return food_satiety.get(item_id, 8) if item_database[item_id].get("edible") else 0

    def food_bonus_text(item_id, quality=100):
        bonuses = food_bonuses(item_id, quality)
        timed = ["{} +{}".format(renpy.translate_string(label), bonuses[key])
                 for key, label in food_bonus_labels if key in bonuses]
        lines = []
        if timed:
            lines.append(renpy.translate_string(_("До конца дня: {bonuses}")).format(bonuses=", ".join(timed)))
        if bonuses.get("energy"):
            lines.append(renpy.translate_string(_("Восстанавливает энергию: +{amount}.")).format(amount=bonuses["energy"]))
        if not lines and quality < 100:
            lines.append(renpy.translate_string(_("У этой порции нет бонусов.")))
        return "\n".join(lines)

init 1 python:
    class GuildBreakfastTiming(KitchenTiming):
        def __init__(self):
            super(GuildBreakfastTiming,self).__init__(dish="walnut_porridge")
            self.required_hits = 5
            self.radius = 14
            self.center = renpy.random.randint(14,86)

        def complete_toss(self,rating):
            if rating != 100:
                self.step = 0
                return
            self.target_radius = 12-2*self.hits
            return super(GuildBreakfastTiming,self).complete_toss(rating)

init python:
    def duplicate_recipe(scroll):
        return scroll in kitchen_scroll_items and kitchen_knows_recipe(kitchen_scroll_items[scroll]["unlocks_recipe"])

    def spare_recipes():
        return [key for key in kitchen_scroll_items if duplicate_recipe(key) and inventory_has(key)]
