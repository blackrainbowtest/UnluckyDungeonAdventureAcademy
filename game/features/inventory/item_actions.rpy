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
