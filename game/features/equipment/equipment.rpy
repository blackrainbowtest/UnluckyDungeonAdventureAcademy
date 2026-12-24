default equipment_serial = 0
default equipment_condition = {}
default equipment_max_condition = {}
default equipment_craft_qualities = {}
default nyra_equipped = {}

init python:
    def equipment_new_stack(item_id, instance=None):
        global equipment_serial
        equipment_serial += 1
        equipment_condition[equipment_serial] = item_database[item_id]["durability"]
        if instance:
            gear_install(equipment_serial,instance)
        else:
            row = item_database[item_id]
            gear_instances[equipment_serial] = dict(template_id=item_id,instance_id=equipment_serial,
                source_type="fixed",generation_version=1,rarity=row.get("rarity","common"),item_level=row.get("level_min",1),
                stats=dict(row["stats"]),negative_stats={},effects=[],quality_pct=55,reference_vp=academy_item_value(item_id),
                durability_max=row["durability"],durability_current=row["durability"],bound=row.get("bound",False))
        return item_id, 1, equipment_serial

    def equipment_slot_type(slot):
        return "ring" if slot in ("ring_left", "ring_right") else slot

    def equipment_is_unit(stack):
        return bool(stack and len(stack) == 3 and stack[0] in nyra_equipment_items)

    def equipment_stack(serial):
        if serial is not None:
            slots = inventory.get("slots", {})
            return next((stack for stack in slots.get("equipment", slots.get("resources", ()))
                         if equipment_is_unit(stack) and stack[2] == serial), None)

    def equipment_loadout(owner="nyra"):
        return nyra_equipped if owner == "nyra" else squad_equipped.get(owner, {})

    def equipment_wearer(stack):
        if not equipment_is_unit(stack):
            return None
        serial = stack[2]
        if serial in nyra_equipped.values():
            return "nyra"
        return next((owner for owner, loadout in squad_equipped.items() if serial in loadout.values()), None)

    def equipment_is_worn(stack):
        return equipment_wearer(stack) is not None

    def equipment_durability(stack):
        return equipment_condition.get(stack[2], 0) if stack else 0

    def equipment_max_durability(stack):
        return equipment_max_condition.get(stack[2], item_database[stack[0]]["durability"])

    def equipment_craft_quality(stack):
        return equipment_craft_qualities.get(stack[2])

    def equipment_item_stats(stack):
        item = item_database[stack[0]]
        data = gear_data(stack)
        if data and data.get("source_type")!="fixed":
            return dict(data["stats"],**data["negative_stats"])
        base = item["stats"]
        if item["slot"] == "bag":
            base = dict(base, slots=inventory_capacity_with_bag(stack) - inventory_resource_slots)
        fixed_stats = ("slots", "main_actions", "bonus_actions")
        quality = equipment_craft_quality(stack)
        if quality is None or 75 <= quality < 80:
            return base
        if quality < 75:
            return {key: value * quality // 100 if value > 0 and key not in fixed_stats else value
                    for key, value in base.items()}
        boost = quality - 75
        return {key: value + max(1, value * boost // 100) if value > 0 and key not in fixed_stats else value
                for key, value in base.items()}

    def equipment_modifiers(stack):
        if equipment_durability(stack) > 0:
            stats = equipment_item_stats(stack)
            if 4*equipment_durability(stack)<=equipment_max_durability(stack):
                return {k:v*3//4 if v>0 and k!="slots" else v for k,v in stats.items()}
            return stats
        if stack and item_database[stack[0]]["slot"] == "bag":
            return {"slots": inventory_capacity_with_bag(stack) - inventory_resource_slots}
        return {}

    def equipment_bonus(stat, owner="nyra"):
        return gear_totals(equipment_loadout(owner)).get(stat,0)

    def equipment_choices(slot):
        return [stack for stack in inventory["slots"]["equipment"]
                if equipment_is_unit(stack) and item_database[stack[0]]["slot"] == equipment_slot_type(slot)]

    def equipment_set(slot, serial, owner="nyra"):
        if slot not in dict(nyra_equipment_slots) or (owner != "nyra" and (owner not in squad_roles or not squad_editable())):
            return
        loadout = nyra_equipped if owner == "nyra" else squad_equipped.setdefault(owner, {})
        if slot == "bag" and owner == "nyra":
            if inventory_occupied("resources") > inventory_capacity_with_bag(equipment_stack(serial)):
                renpy.notify(_("Недостаточно места для смены сумки."))
                return
        if serial is None:
            loadout.pop(slot, None)
        else:
            stack = equipment_stack(serial)
            if not equipment_durability(stack) or item_database[stack[0]]["slot"] != equipment_slot_type(slot):
                return
            if not gear_level_ok(stack,owner):
                renpy.notify(_("Недостаточный уровень персонажа."))
                return
            wearer = equipment_wearer(stack)
            if wearer is not None and wearer != owner:
                return
            for other_slot, equipped_serial in tuple(loadout.items()):
                if equipped_serial == serial:
                    del loadout[other_slot]
            if slot=="main_hand" and item_database[stack[0]].get("two_handed"):
                loadout.pop("off_hand",None)
            if slot=="off_hand":
                main = equipment_stack(loadout.get("main_hand"))
                if main and item_database[main[0]].get("two_handed"):
                    loadout.pop("main_hand",None)
            loadout[slot] = serial
        player_sync_mana_capacity()
        renpy.retain_after_load()

    def equipment_wear(amount, allies=()):
        broken = []
        worn = tuple(nyra_equipped.values()) + tuple(serial for owner in allies for serial in equipment_loadout(owner).values())
        for serial in worn:
            condition = equipment_condition.get(serial, 0)
            if not condition:
                continue
            equipment_condition[serial] = max(0, condition - amount)
            if serial in gear_instances:
                gear_instances[serial]["durability_current"] = equipment_condition[serial]
            if equipment_condition[serial] == 0:
                stack = equipment_stack(serial)
                if stack:
                    broken.append(renpy.translate_string(item_database[stack[0]]["name"]))
        if broken:
            player_sync_mana_capacity()
            notice = renpy.translate_string(_("Экипировка сломалась · {items}"))
            renpy.notify(notice.format(items=", ".join(broken)))

init python:
    def ironclad_repair_candidate():
        stack = equipment_stack(equipment_loadout().get("main_hand"))
        if stack and equipment_durability(stack) * 2 <= equipment_max_durability(stack):
            return stack
