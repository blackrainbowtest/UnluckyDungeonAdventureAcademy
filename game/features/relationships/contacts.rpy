default player_contacts = {}

init python:
    def add_momo_contact():
        player_contacts.setdefault("momo", {"friendship": character_friendship("momo")})

define momo_bond_attack = 2
default momo_bond_earned = False

init python:
    def momo_change_friendship(activity, amount):
        global momo_bond_earned
        if not character_can_act("momo", activity):
            return False

        character_change_friendship("momo", activity, amount)
        if character_friendship("momo") == 100 and not momo_bond_earned:
            momo_bond_earned = True
            return True
        return False
