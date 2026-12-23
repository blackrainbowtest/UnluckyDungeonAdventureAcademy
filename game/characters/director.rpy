define -10 director_name = _("Директор")

define academy_director = Character(director_name, image="director")

define 5 director_data = character_data(
    "director", director_name, academy_director,
    poses="amused curious deadpan explaining giving_key neutral reading serious strict warm_smile",
)
