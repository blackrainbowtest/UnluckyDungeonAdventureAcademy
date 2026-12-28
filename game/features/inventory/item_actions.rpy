init python:
    def inventory_drink_action(finish_tutorial=False, index=None):
        # Screen actions must leave the current dialogue or HUD interaction open.
        if energy_use_drink(index):
            if finish_tutorial:
                return True
            renpy.retain_after_load()

    def inventory_health_potion_action(index=None):
        if health_potion_use(index):
            renpy.retain_after_load()

    def inventory_mana_potion_action(index=None):
        if mana_potion_use(index):
            renpy.retain_after_load()

    def inventory_eat_food(item_id, finish_tutorial=False, slot_index=None, eater="nyra"):
        if inventory_consume_food(item_id, slot_index, eater):
            quest_event("use", item_id)
            if finish_tutorial:
                return True
            renpy.retain_after_load()
            renpy.notify(_("Еда употреблена."))

# One prepared dose per stat, applied only when its recipient enters combat.
default prepared_tonics = {}

init python:
    def battle_consumable(item_id):
        if item_id == "energy_drink":
            return None
        if item_id in tonic_items or item_id in combat_throws:
            return item_id
        if item_id in ("health_potion", "mana_potion"):
            return "potion_hp" if item_id=="health_potion" else "potion_mp"
        if item_database.get(item_id, {}).get("edible"):
            return "inventory_use"

    def battle_bag_groups(battle):
        groups = {"supplies": [], "food": [], "potions": []}
        for row in battle_bag_rows(battle):
            item_id = row[1]
            if item_id in tonic_items or item_id in ("health_potion", "mana_potion"):
                category = "potions"
            elif item_database[item_id].get("edible"):
                category = "food"
            else:
                category = "supplies"
            groups[category].append(row)
        return groups

    def battle_bag_rows(battle):
        seen = set()
        for slot, stack in enumerate(inventory["slots"]["resources"]):
            if not stack:
                continue
            item_id, count = stack[:2]
            cmd = battle_consumable(item_id)
            if cmd:
                enabled = battle.available(cmd) and (cmd in combat_throws or any(inventory_recipient(item_id,k,battle)[1] for k in inventory_party(battle)))
                tag = cmd if cmd!="inventory_use" else item_id
                widget = "squad_action_" + tag + ("_"+str(slot) if tag in seen else "")
                seen.add(tag)
                yield slot, item_id, count, cmd, enabled, widget

    def inventory_party(battle):
        if battle is not None:
            return [u["key"] for u in battle.units.values() if u["side"] == "ally"]
        return ["nyra"] + [k for k in squad_members if k in squad_roles]

    def inventory_vitals(key, battle=None):
        if battle is not None:
            return battle.units[key]
        if key == "nyra":
            return player
        stats = squad_allied_stats(key)
        h, m = squad_health_limit(key, stats), squad_mana_limit(key, stats)
        hp, mp = squad_expedition_vitals.get(key, (h, m))
        return dict(hp=min(hp,h), mp=min(mp,m), max_hp=h, max_mp=m)

    def inventory_recipient(item_id, key, battle):
        unit = inventory_vitals(key, battle)
        if item_id in combat_throws:
            return ("HP", unit["hp"], unit["max_hp"], "#ED747C"), bool(unit["hp"] and unit["side"] == "enemy")
        if item_id in tonic_items:
            attr = tonic_catalog[item_id][0]
            ready = battle is not None or attr not in prepared_tonics.get(key, {})
            return None, bool(unit["hp"] and ready)
        if item_database[item_id].get("edible"):
            value = satiety_value(key)
            return (_("Сытость"), value, satiety_max, "#F4BE60"), bool(unit["hp"] and value < satiety_max)
        stat = "hp" if item_id == "health_potion" else "mp"
        value, cap = unit[stat], unit["max_" + stat]
        color = "#ED747C" if stat == "hp" else "#75BFFF"
        return (stat.upper(), value, cap, color), bool(value < cap and (stat == "hp" or unit["hp"]))

    def inventory_share(item_id, slot, key):
        slots = inventory["slots"]["resources"]
        if (squad_battle is not None or key not in inventory_party(None)
                or not 0 <= slot < len(slots) or not slots[slot] or slots[slot][0] != item_id
                or not inventory_recipient(item_id, key, None)[1]):
            return
        if item_database[item_id].get("edible"):
            if not inventory_consume_food(item_id, slot, key):
                return
            quest_event("use", item_id)
        elif item_id in tonic_items:
            traits = inventory_take_potion(item_id, slot)
            if not traits:
                return
            prepared_tonics.setdefault(key, {})[tonic_catalog[item_id][0]] = (item_id, traits)
        elif key == "nyra":
            use = health_potion_use if item_id == "health_potion" else mana_potion_use
            if not use(slot):
                return
        else:
            traits = inventory_take_potion(item_id, slot)
            if not traits:
                return
            strength, turns, extra = traits[:3]
            hp, mp = alchemy_extras(traits)
            if item_id == "health_potion":
                hp += health_potion_healing * strength // 100 + 2 * turns
                mp += 3 if extra else 0
            else:
                mp += mana_potion_healing * strength // 100 + 2 * turns
                hp += 3 if extra else 0
            v = inventory_vitals(key)
            squad_expedition_vitals[key] = (min(v["max_hp"], v["hp"] + hp), min(v["max_mp"], v["mp"] + mp))
        renpy.retain_after_load()
        renpy.notify(squad_display_name(key) + " · " + renpy.translate_string(item_database[item_id]["name"]))
