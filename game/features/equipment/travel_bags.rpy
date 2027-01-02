define -5 travel_bags = {
    "gear_pack_courier": dict(
        name=_("Сумка почтальона"), description=_("Письма весят мало. Особенно чужие."),
        rarity="common", value=65,
        bag_bonus={'spd': 1}, bag_penalty={'def': -1}),
}
