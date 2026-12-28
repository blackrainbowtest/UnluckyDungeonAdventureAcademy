init python:
    def expedition_cost(difficulty, field=False):
        return difficulty + (0 if field else 1)

    def pay_expedition(difficulty=1, field=False):
        cost = expedition_cost(difficulty, field)
        if energy_spend(cost):
            return True
        renpy.notify(renpy.translate_string(_("Вход недоступен. Нужно энергии: {cost}")).format(cost=cost))
        return False

    def dungeon_can_enter():
        return (training_permit and game_calendar["time_of_day"] in ("day", "evening")
                and training_run is None and starter_cave_run is None)

    def dungeon_reset_day():
        global starter_cave_state
        renpy.store.outings_since_shower = 0
        training_daily_progress.clear()
        starter_cave_state = starter_cave_initial_state()

    def dungeon_return_to_grounds(period, defeated):
        renpy.store.outings_since_shower += 1
        calendar_set_period("evening" if period == "day" else "night")
        world_state["current_location"] = "training_grounds"
        if defeated and player["hp"] < 1:
            change_player_hp(1 - player["hp"])

    def dungeon_deliver_item(item_id, amount, pending=None):
        delivered = 0
        queue = (pending or {}).get(item_id,[])
        while delivered < amount and inventory_add(item_id,instance=queue[0] if queue else None):
            if item_id in nyra_equipment_items:
                squad_offer_drop(equipment_serial)
            if queue:
                queue.pop(0)
            delivered += 1
        return delivered

default outings_since_shower = 0
default shower_hint_day = -1

transform nyra_outing_jump:
    nyra_courtyard_position
    yoffset 0
    easeout .24 yoffset -135
    easein .23 yoffset 0
    easeout .14 yoffset -36
    easein .14 yoffset 0

label outing_shower_hint:
    if outings_since_shower >= 2 and nyra_energy["regular"] + nyra_energy["bonus"] <= 2 and shower_hint_day != calendar_elapsed_days():
        $ shower_hint_day = calendar_elapsed_days()
        show nyra exhausted at nyra_courtyard_position
        nyra "Уф… У меня даже в волосах пещерная пыль. Вот бы сейчас в душ, в общежитие."
    return
