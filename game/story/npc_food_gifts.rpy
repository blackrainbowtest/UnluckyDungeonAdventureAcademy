label character_offer_food(npc_id):
    call screen character_food_picker(npc_id)
    $ gift_result = character_give_food(npc_id, _return)
    if gift_result is None:
        return None
    $ gift_affinity, gift_line, gift_new_bond = gift_result
    if npc_id == "momo" and gift_affinity == "liked":
        show momo excited
    $ renpy.say(character_registry[npc_id]["character"], "[gift_line!t]")
    return gift_new_bond
