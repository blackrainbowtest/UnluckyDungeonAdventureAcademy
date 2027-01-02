define -5 travel_bags = {
    "gear_pack_courier": dict(
        name=_("Сумка почтальона"), description=_("Письма весят мало. Особенно чужие."),
        rarity="common", value=65,
        bag_bonus={'spd': 1}, bag_penalty={'def': -1}),
    "gear_pack_logger": dict(
        name=_("Ранец лесоруба"), description=_("Топор всегда под рукой. И всегда цепляется за ветки."),
        rarity="common", value=70,
        bag_bonus={'atk': 2}, bag_penalty={'spd': -1}),
    "gear_pack_sage": dict(
        name=_("Сумка травницы"), description=_("Пахнет мятой даже после трёх походов в стоки."),
        rarity="uncommon", value=145,
        bag_bonus={'mdef': 3}, bag_penalty={'atk': -1}),
    "gear_pack_medic": dict(
        name=_("Саквояж полевого лекаря"), description=_("Всё для первой помощи. Нести лучше двумя руками."),
        rarity="uncommon", value=175,
        bag_bonus={'combat_hp_regen': 1}, bag_penalty={'spd': -1}),
    "gear_pack_bastion": dict(
        name=_("Бастион за плечами"), description=_("Лев на щите принимает удары без единой жалобы."),
        rarity="rare", value=420,
        bag_bonus={'def': 5, 'vit': 1}, bag_penalty={'spd': -2}),
    "gear_pack_picks": dict(
        name=_("Пояс тихого взломщика"), description=_("Каждая отмычка сидит в отдельном бархатном гнезде."),
        rarity="rare", value=455,
        bag_bonus={'eva': 1, 'spd': 2}, bag_penalty={'def': -2}),
    "gear_pack_elixir": dict(
        name=_("Дорожная лаборатория"), description=_("Флаконы не бьются. Проверено падением с лестницы."),
        rarity="epic", value=1320,
        bag_bonus={'matk': 5, 'mana': 3}, bag_penalty={'atk': -3}),
    "gear_pack_rage": dict(
        name=_("Ранец ярости"), description=_("На каждом привале приходится кормить череп. Не спрашивай."),
        rarity="epic", value=1450,
        bag_bonus={'atk': 7, 'spd': 2}, bag_penalty={'mdef': -4}),
    "gear_pack_seraph": dict(
        name=_("Крылья хранителя"), description=_("Белые перья теплеют, когда хозяин ранен."),
        rarity="legendary", value=4300,
        bag_bonus={'def': 6, 'mdef': 6, 'combat_hp_regen': 2}, bag_penalty={'spd': -3}),
    "gear_pack_moon": dict(
        name=_("Архив полуночи"), description=_("Свитки сами раскрываются на нужной странице."),
        rarity="legendary", value=4650,
        bag_bonus={'matk': 9, 'mana': 6, 'mdef': 4}, bag_penalty={'def': -4}),
    "gear_pack_wyrm": dict(
        name=_("Пасть алого дракона"), description=_("Рубин отбивает пульс дракона. Спать с ним невозможно."),
        rarity="mythical", value=8400,
        bag_bonus={'atk': 10, 'spd': 4, 'accuracy': 6, 'vit': 3}, bag_penalty={'mdef': -6}),
    "gear_pack_phoenix": dict(
        name=_("Сердце ледяного феникса"), description=_("Снег на крыльях не тает даже у горна."),
        rarity="mythical", value=8800,
        bag_bonus={'matk': 10, 'mdef': 8, 'mana': 6, 'combat_hp_regen': 2}, bag_penalty={'atk': -6}),
}
