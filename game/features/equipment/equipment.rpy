default equipment_serial = 0
default nyra_equipped = {}

init python:
    def equipment_new_stack(item_id, instance=None):
        global equipment_serial
        if instance is None:
            instance = power_generate(item_id, "grant")
        if not instance or instance.get("template_id") != item_id or instance.get("generation_version") != 2:
            return None
        equipment_serial += 1
        gear_install(equipment_serial, instance)
        return item_id, 1, equipment_serial

    def equipment_slot_type(slot):
        return "ring" if slot in ("ring_left", "ring_right") else slot

    def equipment_is_unit(stack):
        return bool(stack and len(stack) == 3 and stack[0] in nyra_equipment_items)

    def equipment_stack(serial):
        if serial is not None:
            slots = inventory.get("slots", {})
            return next((stack for stack in slots["equipment"]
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
        return gear_data(stack).get("durability_current", 0)

    def equipment_max_durability(stack):
        return gear_data(stack)["durability_max"]

    def equipment_craft_quality(stack):
        return gear_data(stack)["quality_pct"]

    def equipment_item_stats(stack):
        data = gear_data(stack)
        stats = dict(data["stats"], **data["negative_stats"])
        # Old saves still carry the former rolled capacity.
        if "slots" in stats:
            stats["slots"] = bag_capacity_bonus(stack[0])
        for e in data["effects"]:
            if e["trigger"]=="passive":
                k = e["effect_id"]
                stats[k] = stats.get(k,0)+e["magnitude"]
        return stats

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

    def equipment_lock_hint():
        if squad_battle is not None:
            return _("Дождитесь окончания боя, чтобы внести изменения.")
        cave_boss = (starter_cave_run is not None and
                     starter_cave_current_rooms().get(starter_cave_state.get("room"), {}).get("boss"))
        if cave_boss or web_boss_entered:
            return _("В комнате босса нельзя менять снаряжение.")
        return None

    def equipment_set(slot, serial, owner="nyra"):
        if equipment_lock_hint() or slot not in dict(nyra_equipment_slots) or (owner != "nyra" and owner not in squad_roles):
            return
        loadout = nyra_equipped if owner == "nyra" else squad_equipped.setdefault(owner, {})
        previous_loadout = dict(loadout)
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
                action_cue("locked")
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
        equipment_change_fx(previous_loadout, loadout)
        player_sync_mana_capacity()
        renpy.retain_after_load()

    def equipment_wear(amount, allies=()):
        broken = []
        worn = tuple(nyra_equipped.values()) + tuple(serial for owner in allies for serial in equipment_loadout(owner).values())
        for serial in worn:
            data = gear_instances[serial]
            if not data["durability_enabled"] or not data["durability_current"]:
                continue
            data["durability_current"] = max(0, data["durability_current"] - amount)
            if not data["durability_current"]:
                stack = equipment_stack(serial)
                if stack:
                    broken.append(renpy.translate_string(item_database[stack[0]]["name"]))
        player_sync_mana_capacity()
        if broken:
            action_cue("broken", "item_fx")
            notice = renpy.translate_string(_("Экипировка сломалась · {items}"))
            renpy.notify(notice.format(items=", ".join(broken)))

init python:
    def ironclad_repair_candidate():
        stack = equipment_stack(equipment_loadout().get("main_hand"))
        if stack and equipment_durability(stack) * 2 <= equipment_max_durability(stack):
            return stack
