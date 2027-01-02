define -5 travel_bags = {
    "gear_pack_courier": dict(
        name=_("Сумка почтальона"), description=_("Письма весят мало. Особенно чужие."),
        rarity="common", value=65,
        bag_bonus={'spd': 1}, bag_penalty={'def': -1}),
    "gear_pack_logger": dict(
        name=_("Ранец лесоруба"), description=_("Топор всегда под рукой. И всегда цепляется за ветки."),
        rarity="common", value=70,
        bag_bonus={'atk': 2}, bag_penalty={'spd': -1}),
}
