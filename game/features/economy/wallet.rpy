init python:
    def inventory_gain_gold(amount):
        inventory["gold"] += amount
        achievement_observe_gold()

    def inventory_spend_gold(amount):
        achievement_observe_gold()
        inventory["gold"] -= amount
        nyra_record_stat("gold_spent", amount)
