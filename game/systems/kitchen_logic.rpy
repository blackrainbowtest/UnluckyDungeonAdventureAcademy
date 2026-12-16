default kitchen_learned_recipes = {}
default kitchen_recipe_successes = {}
default kitchen_open = False
define kitchen_mastery_thresholds = (1, 5, 10)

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
        renpy.retain_after_load()
        name = renpy.translate_string(item_database[dish]["name"])
        renpy.notify(renpy.translate_string(_("Изучен рецепт · {dish}")).format(dish=name))

    def kitchen_roll_scroll(chance, reserved=None, rng=None):
        rng = renpy.random if rng is None else rng
        reserved = reserved or {}
        if rng.randrange(100) >= chance:
            return {}
        eligible = [scroll_id for scroll_id, item in kitchen_scroll_items.items()
                    if not kitchen_knows_recipe(item["unlocks_recipe"])
                    and not inventory_has(scroll_id) and not reserved.get(scroll_id)]
        return {rng.choice(eligible): 1} if eligible else {}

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
                available[item_id] = units
                cost += shop_retail_price(prices[item_id]) * units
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
        if inventory["gold"] < cost:
            renpy.notify(_("Не хватает золота."))
            return
        slots = inventory["slots"]["resources"]
        draft = slots[:]
        limit = inventory_resource_capacity()
        for item_id, units in available.items():
            item = item_database[item_id]
            metadata = (item["uses"],) if item.get("uses") else ()
            if inventory_occupied("resources") > limit or not _inventory_place(
                    draft, item_id, units, item["max_stack"], limit, metadata):
                renpy.notify(_("В сумке нет места для всей покупки."))
                return
        slots[:] = draft
        inventory_spend_gold(cost)
        for item_id, amount in available.items():
            quest_event("buy", item_id, amount)
            quest_event("obtain", item_id, amount)
        kitchen_select_recipe(dish)
        renpy.retain_after_load()

    class KitchenPreparation(renpy.python.RevertableObject):
        def __init__(self, dish, use_recipe=True):
            self.dish = dish
            self.use_recipe = use_recipe
            self.settled = False

        def finish(self, quality):
            if self.settled:
                return False
            self.settled = True
            if self.use_recipe:
                kitchen_select_recipe(self.dish, retain=False)
            if kitchen_selected_dish() != self.dish:
                return False
            return day_02_cook_breakfast(quality=quality)

    class KitchenTiming:
        step_size = 2

        def __init__(self, tutorial=False):
            self.tutorial = tutorial
            self.center = 50 if tutorial else renpy.random.randint(25, 75)
            self.radius = 14 if tutorial else 7
            self.step = 0

        def tick(self):
            self.step = (self.step + self.step_size) % 200

        def position(self):
            return 100 - abs(100 - self.step)

        def rating(self):
            distance = max(0, abs(self.position() - self.center) - self.radius)
            return max(0, 100 - 2 * distance)
