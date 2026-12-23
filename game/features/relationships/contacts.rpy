default player_contacts = {}

init python:
    def day01_add_momo_contact():
        player_contacts.setdefault("momo", {
            "name": momo_name,
            "residence": "Общежитие №5",
            "status": "подруга",
            "friendship": 40,
            "description": "Очень дружелюбная и общительная девушка. Первая подруга Найры в академии.",
        })

define momo_bond_attack = 2
default momo_bond_earned = False
default momo_action_dates = {}

init python:
    def momo_friendship():
        return character_friendship("momo")

    def momo_can_act(activity):
        return character_can_act("momo", activity)

    def momo_change_friendship(activity, amount):
        global momo_bond_earned
        if not momo_can_act(activity):
            return False

        character_change_friendship("momo", activity, amount)
        if momo_friendship() == 100 and not momo_bond_earned:
            momo_bond_earned = True
            return True
        return False
