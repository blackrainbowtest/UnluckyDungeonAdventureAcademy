label character_offer_food(npc_id):
    call screen character_food_picker(npc_id)
    $ gift_item = _return
    if not gift_item or not character_can_act(npc_id, "gift"):
        return None
    if not item_database.get(gift_item, {}).get("edible") or not inventory_take_portion(gift_item):
        return None

    $ gift_affinity = character_food_affinity(npc_id, gift_item)
    $ character_note_food(npc_id, gift_item, gift_affinity)
    $ gift_points = character_gift_points[gift_affinity]
    $ gift_profile = character_profiles[npc_id]
    $ gift_replies = gift_profile["night_replies"] if npc_id == "aurelia" and aurelia_dark_aspect() else gift_profile["replies"]
    if gift_item in gift_profile["likes"] or gift_item in gift_profile["dislikes"] or gift_affinity == "neutral":
        $ gift_line = gift_replies[gift_affinity]
    else:
        $ gift_line = character_new_food_replies[npc_id][gift_affinity]
    if npc_id == "momo":
        $ gift_new_bond = momo_change_friendship("gift", gift_points)
        if gift_affinity == "liked":
            show day01_momo_sprite excited
        day01_momo "[gift_line!t]"
        return gift_new_bond

    $ character_change_friendship(npc_id, "gift", gift_points)
    if npc_id == "ironclad":
        ironclad "[gift_line!t]"
    else:
        day_02_aurelia "[gift_line!t]"
    return False
