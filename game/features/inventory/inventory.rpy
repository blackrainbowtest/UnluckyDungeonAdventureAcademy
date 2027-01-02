#   ____  ____  _     ___ _____ ____  _   _    _    ____  ____    ____ _____ _   _ ____ ___ ___
#  / ___||  _ \| |   |_ _|_   _/ ___|| | | |  / \  |  _ \|  _ \  / ___|_   _| | | |  _ \_ _/ _ \
#  \___ \| |_) | |    | |  | | \___ \| |_| | / _ \ | |_) | | | | \___ \ | | | | | | | | | | | | |
#   ___) |  __/| |___ | |  | |  ___) |  _  |/ ___ \|  _ <| |_| |  ___) || | | |_| | |_| | | |_| |
#  |____/|_|   |_____|___| |_| |____/|_| |_/_/   \_\_| \_\____/  |____/ |_|  \___/|____/___\___/

# /* ******************************************************************************************************** */
# /*                                                                                                          */
# /*   File: C:\renpy\games\UnluckyDungeonAdventureAcademy\game\data\inventory.rpy                            */
# /*                                                        /\_/\                                             */
# /*                                                       ( •.• )                                            */
# /*   By: unluckydungeonadventure.gmail.com                > ^ <                                             */
# /*                                                                                                          */
# /*   Created: 2026/11/27 00:46:16 by UDA                                                                    */
# /*   Updated: 2026/11/27 00:46:16 by UDA                                                                    */
# /*                                                                                                          */
# /* ******************************************************************************************************** */


# game/data/inventory.rpy

# Slots contain None or (ID, quantity), with a third field for equipment serials or remaining tool uses.
define inventory_resource_slots = 32
define inventory_category_limit = 200
define -5 inventory_bag_bonuses = dict(common=6, uncommon=8, rare=12, epic=24, legendary=36, mythical=48)

init python:
    def bag_capacity_bonus(key):
        return inventory_bag_bonuses[item_database[key].get("rarity","common")]

init python:
    def inventory_resource_capacity():
        return inventory_capacity_with_bag(equipment_stack(nyra_equipped.get("bag")))

    def inventory_capacity_with_bag(stack):
        return inventory_resource_slots + (equipment_item_stats(stack)["slots"] if stack else 0)

    def inventory_capacity(category):
        return inventory_resource_capacity() if category == "resources" else inventory_category_limit

    def inventory_occupied(category):
        return sum(stack is not None for stack in inventory["slots"][category])

define inventory_tabs = (("resources", _("Основной")), ("equipment", _("Экипировка")),
                         ("quest", _("Квестовые предметы")), ("keys", _("Ключи")))

default inventory = {
    "slots": {"resources": [], "equipment": [], "keys": [], "quest": []},
    "gold": 0
}
default inventory_seen_items = {}

init python:
    def inventory_inspect_item(item_id):
        if item_id not in inventory_seen_items:
            inventory_seen_items[item_id] = True
            renpy.retain_after_load()

    def inventory_category(item_id):
        kind = item_database.get(item_id, {}).get("type")
        if kind == "equipment":
            return "equipment"
        if kind == "key":
            return "keys"
        if kind == "quest" or kind is None:
            return "quest"
        return "resources"

    def _inventory_place(slots, item_id, amount, stack_size, limit, metadata=()):
        for index, stack in enumerate(slots):
            if stack and stack[0] == item_id and stack[1] < stack_size and stack[2:] == metadata:
                added = min(amount, stack_size - stack[1])
                slots[index] = (item_id, stack[1] + added) + metadata
                amount -= added
            if not amount:
                return True

        needed = (amount + stack_size - 1) // stack_size
        if limit is not None and sum(stack is not None for stack in slots) + needed > limit:
            return False

        for index, stack in enumerate(slots):
            if stack is None:
                added = min(amount, stack_size)
                slots[index] = (item_id, added) + metadata
                amount -= added
            if not amount:
                return True

        while amount:
            added = min(amount, stack_size)
            slots.append((item_id, added) + metadata)
            amount -= added
        return True

    def inventory_add(item_id, amount=1, allow_overflow=False, food_quality=100, instance=None, source="grant", potion=None, generation_context=None):
        if instance is not None and (amount!=1 or instance.get("template_id")!=item_id or instance.get("generation_version")!=2):
            return False
        if item_id not in item_database or type(amount) is not int or amount <= 0:
            return False

        category = inventory_category(item_id)
        current = inventory["slots"][category]
        draft = current[:]
        limit = None if category == "resources" and allow_overflow else inventory_capacity(category)
        if limit is not None and inventory_occupied(category) > limit:
            return False
        metadata = (food_quality,) if food_quality < 100 and item_id in kitchen_recipes else ()
        if potion is not None:
            metadata = (potion,)
        if not _inventory_place(draft, item_id, amount, item_database[item_id]["max_stack"], limit, metadata):
            return False
        if item_id in nyra_equipment_items:
            indices = [i for i, stack in enumerate(draft) if stack == (item_id, 1)]
            items = [instance] if instance else [power_generate(item_id, source, context=generation_context) for i in indices]
            if len(items) != len(indices) or not all(items):
                return False
            for index, data in zip(indices, items):
                draft[index] = equipment_new_stack(item_id, data)
        elif "uses" in item_database[item_id]:
            for index, stack in enumerate(draft):
                if stack == (item_id, 1):
                    draft[index] = (item_id, 1, item_database[item_id]["uses"])
        current[:] = draft
        if item_id in nyra_equipment_items:
            for index in indices:
                squad_offer_drop(current[index][2])
        quest_event("obtain", item_id, amount)
        return True

    def inventory_transferable_count(item_id):
        slots = inventory["slots"][inventory_category(item_id)]
        return sum(stack[1] for stack in slots if stack and stack[0] == item_id and not equipment_is_worn(stack))

    def inventory_can_exchange(removals, additions):
        drafts = {category: slots[:] for category, slots in inventory["slots"].items()}
        for item_id, amount in removals.items():
            slots = drafts[inventory_category(item_id)]
            for index in range(len(slots) - 1, -1, -1):
                stack = slots[index]
                if stack and stack[0] == item_id and not equipment_is_worn(stack):
                    removed = min(stack[1], amount)
                    left = stack[1] - removed
                    slots[index] = (item_id, left) + stack[2:] if left else None
                    amount -= removed
                if amount == 0:
                    break
            if amount:
                return False
        for item_id, amount in additions.items():
            if item_id not in item_database or type(amount) is not int or amount <= 0:
                return False
            category = inventory_category(item_id)
            slots = drafts[category]
            limit = inventory_capacity(category)
            if sum(stack is not None for stack in slots) > limit:
                return False
            if not _inventory_place(slots, item_id, amount, item_database[item_id]["max_stack"], limit):
                return False
        return True

    def inventory_tool_uses(stack):
        return stack[2] if len(stack) == 3 else item_database[stack[0]]["uses"]

    def inventory_resource_draft(order):
        # Only new resource stacks. Transfers preserve their existing metadata.
        limit = inventory_resource_capacity()
        if not order or inventory_occupied("resources") > limit:
            return None
        draft = inventory["slots"]["resources"][:]
        for key, count in order.items():
            if type(count) is not int or count <= 0 or inventory_category(key) != "resources":
                return None
            row = item_database[key]
            metadata = (row["uses"],) if "uses" in row else ()
            if not _inventory_place(draft, key, count, row["max_stack"], limit, metadata):
                return None
        return draft

    def inventory_use_tool(tool_id, item_id=None, amount=0, slot_index=None):
        slots = inventory["slots"]["resources"]
        tools = [(inventory_tool_uses(stack), index) for index, stack in enumerate(slots)
                 if stack and stack[0] == tool_id and (slot_index is None or index == slot_index)]
        if not tools:
            return None

        uses, index = min(tools)
        draft = slots[:]
        draft[index] = (tool_id, 1, uses - 1) if uses > 1 else None
        if item_id and not _inventory_place(draft, item_id, amount, item_database[item_id]["max_stack"],
                                            inventory_resource_capacity()):
            return None
        slots[:] = draft
        if item_id:
            quest_event("obtain", item_id, amount)
        return uses - 1

    def inventory_count(item_id):
        return sum(
            stack[1] for stack in inventory["slots"][inventory_category(item_id)]
            if stack and stack[0] == item_id
        )

    def inventory_has(item_id, amount=1):
        return type(amount) is int and amount > 0 and inventory_count(item_id) >= amount

    def inventory_remove_at(slots, index, amount=1):
        stack = slots[index]
        left = stack[1] - amount
        if equipment_is_unit(stack):
            gear_instances.pop(stack[2],None)
        slots[index] = (stack[0], left) + stack[2:] if left else None

    def inventory_remove(item_id, amount=1):
        if not inventory_has(item_id, amount):
            return False

        slots = inventory["slots"][inventory_category(item_id)]
        if item_id in nyra_equipment_items:
            available = sum(1 for stack in slots if stack and stack[0] == item_id and not equipment_is_worn(stack))
            if available < amount:
                return False
        for index in range(len(slots) - 1, -1, -1):
            stack = slots[index]
            if stack and stack[0] == item_id and not equipment_is_worn(stack):
                removed = min(amount, stack[1])
                inventory_remove_at(slots, index, removed)
                amount -= removed
                if not amount:
                    break
        return True

    def inventory_visible_slot_count(category, columns=2):
        slots = inventory["slots"][category]
        if category == "resources":
            return max(inventory_resource_capacity(), len(slots))
        occupied = inventory_occupied(category)
        last = max((index + 1 for index, stack in enumerate(slots) if stack), default=0)
        cells = max(columns, occupied + 1, last)
        return min(max(inventory_capacity(category), last), ((cells + columns - 1) // columns) * columns)

    def inventory_sort_key(stack, field):
        name = renpy.translate_string(item_database.get(stack[0], {}).get("name", stack[0])).casefold()
        name = name.replace("ё", "е\uffff")
        value = {"name": name, "price": academy_item_value(stack[0]), "quantity": stack[1]}[field]
        return value, name, stack[0]

    def inventory_sort(category, field, descending):
        slots = inventory["slots"][category]
        slots[:] = sorted((stack for stack in slots if stack), key=lambda stack: inventory_sort_key(stack, field), reverse=descending)
        renpy.retain_after_load()

    def inventory_ingredient_portions(item_id):
        if "uses" not in item_database[item_id]:
            return inventory_count(item_id)
        return sum(inventory_tool_uses(stack) for stack in inventory["slots"]["resources"]
                   if stack and stack[0] == item_id)

    def inventory_take_portion(item_id, slot_index=None):
        if "uses" in item_database[item_id]:
            return inventory_use_tool(item_id, slot_index=slot_index) is not None
        return inventory_remove(item_id)

    def inventory_consume_food(item_id, slot_index=None, eater="nyra", battle=None, play_audio=True):
        item = item_database.get(item_id, {})
        if not item.get("edible"):
            return False
        if eater != "nyra":
            roster = squad_members if battle is None else battle.roster
            if eater not in squad_roles or eater not in roster or battle is not squad_battle:
                return False
        slots = inventory["slots"]["resources"]
        quality = 100
        if item_id in kitchen_recipes:
            if slot_index is None:
                slot_index = next((index for index in reversed(range(len(slots)))
                                   if slots[index] and slots[index][0] == item_id), None)
            if slot_index is None or not 0 <= slot_index < len(slots) or not slots[slot_index] or slots[slot_index][0] != item_id:
                return False
            quality = inventory_food_quality(slots[slot_index])
            inventory_remove_at(slots, slot_index)
        elif not inventory_take_portion(item_id, slot_index):
            return False
        if play_audio:
            meal_fx(item_id)
        if eater != "nyra" and eater in character_profiles:
            character_note_food(eater, item_id, character_food_affinity(eater, item_id))
        satiety_change(eater, food_satiety_points(item_id))
        if eater == "nyra":
            player_apply_food(food_bonuses(item_id, quality))
        else:
            companion_apply_food(eater, food_bonuses(item_id, quality))
        return True

    def inventory_food_quality(stack):
        return stack[2] if stack[0] in kitchen_recipes and len(stack) == 3 else 100

    def inventory_move(category, source, target, columns=2):
        slots = inventory["slots"].get(category)
        if (
            slots is None or type(source) is not int or type(target) is not int
            or not 0 <= source < len(slots) or not slots[source]
            or not 0 <= target < inventory_visible_slot_count(category, columns) or source == target
        ):
            return False

        while len(slots) <= target:
            slots.append(None)
        slots[source], slots[target] = slots[target], slots[source]
        action_cue("move")
        return True

init python:
    def inventory_take_potion(key,index=None):
        slots = inventory["slots"]["resources"]
        choices = range(len(slots)-1,-1,-1) if index is None else (index,)
        for i in choices:
            if 0 <= i < len(slots) and slots[i] and slots[i][0] == key:
                stack = slots[i]
                inventory_remove_at(slots,i)
                item_fx("drink" if key == "energy_drink" else "potion")
                return stack[2] if len(stack)>2 else (100,0,0)
