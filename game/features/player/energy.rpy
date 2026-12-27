define energy_capacity = 8
define energy_drink_daily_limit = 3

default nyra_energy = _energy_initial_state()

init python:
    def _energy_initial_state():
        return {"regular": energy_capacity, "bonus": 0, "drinks": 0, "locked": False}

    def energy_can_spend(amount=1):
        return (
            type(amount) is int and amount > 0 and not nyra_energy["locked"]
            and amount <= nyra_energy["regular"] + nyra_energy["bonus"]
        )

    def energy_spend(amount=1):
        if not energy_can_spend(amount):
            return False

        bonus_used = min(amount, nyra_energy["bonus"])
        nyra_energy["bonus"] -= bonus_used
        nyra_energy["regular"] -= amount - bonus_used
        if not gear_roll(equipment_bonus("hunger_reduction")):
            satiety_change("nyra", -2 * amount)
        return True

    def _energy_free_slots():
        return max(0,energy_capacity + equipment_bonus("max_energy") - nyra_energy["regular"] - nyra_energy["bonus"])

    def _energy_fill(kind, amount):
        if type(amount) is not int or amount <= 0 or nyra_energy["locked"]:
            return 0
        added = min(amount, _energy_free_slots())
        nyra_energy[kind] += added
        return added

    def energy_restore(amount=1):
        return _energy_fill("regular", amount + int(gear_roll(equipment_bonus("energy_recovery"))))

    def energy_add_bonus(amount=1):
        return _energy_fill("bonus", amount)

    def energy_reset_day():
        nyra_energy.update(bonus=0, drinks=0, locked=False)

    def energy_can_use_drink():
        return (
            not nyra_energy["locked"] and inventory_has("energy_drink")
            and (nyra_energy["drinks"] + 1 >= energy_drink_daily_limit or _energy_free_slots() > 0)
        )

    def energy_use_drink(index=None):
        if not energy_can_use_drink():
            return False
        traits = inventory_take_potion("energy_drink",index)
        if not traits:
            return False

        nyra_energy["drinks"] += 1
        if nyra_energy["drinks"] >= energy_drink_daily_limit:
            nyra_energy["locked"] = True
        else:
            strength, turns, extra = traits[:3]
            alchemy_restore(traits)
            energy_add_bonus(1 + int(strength>=120) + int(bool(extra)))
            satiety_change("nyra", turns)
        quest_event("use", "energy_drink")
        return True

    def energy_capsules():
        if nyra_energy["locked"]:
            return ("unavailable",) * (energy_capacity+equipment_bonus("max_energy"))
        return (
            ("active",) * nyra_energy["regular"]
            + ("bonus",) * nyra_energy["bonus"]
            + ("empty",) * _energy_free_slots()
        )
