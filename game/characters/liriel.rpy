define -10 liriel_name = _("Лириэль")

define liriel = Character(liriel_name, image="liriel")

define 5 liriel_data = character_data(
    "liriel", liriel_name, liriel,
    poses="neutral greeting explaining serious",
    fallbacks={"warm_smile": "greeting", "presenting_contract": "explaining", "checking_herbs": "explaining"},
)
