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

# None marks an empty slot. An occupied slot contains an immutable (ID, quantity) pair.
define inventory_resource_slots = 12

init python:
    def inventory_resource_capacity():
        return inventory_resource_slots + max(0, player_stat_value("vit") - 5)
define inventory_tabs = (("resources", _("Ресурсы")), ("keys", _("Ключи")), ("quest", _("Квестовые предметы")))

default inventory = {
    "slots": {"resources": [], "keys": [], "quest": []},
    "gold": 0
}

init python:
    def inventory_category(item_id):
        kind = item_database.get(item_id, {}).get("type")
        if kind == "key":
            return "keys"
        if kind == "quest" or kind is None:
            return "quest"
        return "resources"

    def _inventory_place(slots, item_id, amount, stack_size, limit):
        for index, stack in enumerate(slots):
            if stack and stack[0] == item_id and stack[1] < stack_size:
                added = min(amount, stack_size - stack[1])
                slots[index] = (item_id, stack[1] + added)
                amount -= added
            if not amount:
                return True

        needed = (amount + stack_size - 1) // stack_size
        if limit is not None and sum(stack is not None for stack in slots) + needed > limit:
            return False

        for index, stack in enumerate(slots):
            if stack is None:
                added = min(amount, stack_size)
                slots[index] = (item_id, added)
                amount -= added
            if not amount:
                return True

        while amount:
            added = min(amount, stack_size)
            slots.append((item_id, added))
            amount -= added
        return True

    def inventory_add(item_id, amount=1, allow_overflow=False):
        if item_id not in item_database or type(amount) is not int or amount <= 0:
            return False

        category = inventory_category(item_id)
        current = inventory["slots"][category]
        draft = current[:]
        limit = inventory_resource_capacity() if category == "resources" and not allow_overflow else None
        if not _inventory_place(draft, item_id, amount, item_database[item_id]["max_stack"], limit):
            return False
        current[:] = draft
        return True

    def inventory_count(item_id):
        return sum(
            stack[1] for stack in inventory["slots"][inventory_category(item_id)]
            if stack and stack[0] == item_id
        )

    def inventory_has(item_id, amount=1):
        return type(amount) is int and amount > 0 and inventory_count(item_id) >= amount

    def inventory_remove(item_id, amount=1):
        if not inventory_has(item_id, amount):
            return False

        slots = inventory["slots"][inventory_category(item_id)]
        for index in range(len(slots) - 1, -1, -1):
            stack = slots[index]
            if stack and stack[0] == item_id:
                removed = min(amount, stack[1])
                left = stack[1] - removed
                slots[index] = (item_id, left) if left else None
                amount -= removed
                if not amount:
                    break
        return True

    def inventory_visible_slot_count(category, columns=2):
        slots = inventory["slots"][category]
        if category == "resources":
            return max(inventory_resource_capacity(), len(slots))
        # Keep one free destination when the grid is otherwise full.
        cell_count = max(6, len(slots) + int(all(slots)))
        return ((cell_count + columns - 1) // columns) * columns

    def inventory_consume_food(item_id):
        item = item_database.get(item_id, {})
        if not item.get("edible") or not inventory_remove(item_id):
            return False
        player_apply_food(item.get("food_bonus", {}))
        return True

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
        return True

    def _inventory_migrate_save():
        if "slots" in inventory:
            return

        inventory["slots"] = {"resources": [], "keys": [], "quest": []}
        for item_id in inventory.pop("items", []):
            category = inventory_category(item_id)
            stack_size = item_database.get(item_id, {}).get("max_stack", 1)
            # Retain every old item even if a legacy save exceeds the new limit.
            _inventory_place(inventory["slots"][category], item_id, 1, stack_size, None)
        renpy.block_rollback()

    config.after_load_callbacks.append(_inventory_migrate_save)
