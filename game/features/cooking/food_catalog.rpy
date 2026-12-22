define pantry_ingredients = {
    "apple": (_("Яблоко"), 2, {"max_hp": 3}, 0),
    "pear": (_("Груша"), 2, {"max_mp": 3}, 0),
    "carrot": (_("Морковь"), 2, {"eva": 1}, 0),
    "potato": (_("Картофель"), 2, {"max_hp": 3}, 0),
    "onion": (_("Лук"), 2, {"def": 1}, 0),
    "tomato": (_("Помидор"), 2, {"max_hp": 3}, 0),
    "cucumber": (_("Огурец"), 2, {"max_mp": 3}, 0),
    "cabbage": (_("Капуста"), 2, {"vit": 1}, 0),
    "sweet_pepper": (_("Сладкий перец"), 3, {"mdef": 1}, 0),
    "strawberries": (_("Клубника"), 3, {"friendship": 1}, 0),
    "blueberries": (_("Черника"), 3, {"luck": 2}, 0),
    "plum": (_("Слива"), 2, {"spd": 1}, 0),
    "lemon": (_("Лимон"), 2, {"mdef": 1}, 0),
    "peppermint": (_("Мята"), 2, {"max_mp": 2}, 0),
    "rosemary": (_("Розмарин"), 2, {"loot": 2}, 0),
    "walnuts": (_("Грецкие орехи"), 3, {"atk": 1}, 0),
    "oats": (_("Овсяные хлопья"), 2, {"vit": 1}, 0),
    "cooked_chickpeas": (_("Варёный нут"), 3, {"def": 1}, 0),
    "smoked_fish": (_("Копчёная рыба"), 8, {"atk": 1}, 0),
    "cooked_chicken": (_("Отварная курица"), 8, {"def": 1}, 0),
    "dried_mushrooms": (_("Сушёные грибы"), 6, {"matk": 1}, 0),
    "milk": (_("Бутылка молока"), 5, {"max_hp": 4}, 3),
    "cheese": (_("Головка сыра"), 6, {"def": 1}, 4),
    "butter": (_("Пачка масла"), 5, {"max_hp": 2}, 5),
    "honey": (_("Банка мёда"), 6, {"max_mp": 4}, 5),
    "berry_preserves": (_("Банка черничного варенья"), 6, {"luck": 2}, 4),
    "tomato_paste": (_("Банка томатной пасты"), 5, {"vit": 1}, 4),
    "pickled_cucumbers": (_("Банка солёных огурцов"), 6, {"loot": 2}, 4),
    "salt": (_("Соль"), 4, {}, 8),
    "black_pepper": (_("Молотый чёрный перец"), 4, {}, 8),
    "cinnamon": (_("Корица"), 4, {}, 6),
    "flour": (_("Мука"), 4, {}, 5),
}

define kitchen_dishes = {
    "honey_apple": (_("Яблоко с мёдом"), ("apple", "honey", "cinnamon"), {"max_hp": 10, "max_mp": 8}, 4, _("Печёное яблоко с мёдом и ароматной корицей.")),
    "spiced_pear": (_("Пряная груша"), ("pear", "butter", "cinnamon"), {"max_mp": 12, "mdef": 2}, 4, _("Тёплая груша с корицей в масляной глазури.")),
    "berry_oatmeal": (_("Овсянка с ягодами"), ("oats", "milk", "blueberries"), {"vit": 2, "luck": 6}, 7, _("Молочная овсянка с черникой.")),
    "honey_oatmeal": (_("Медовая овсянка"), ("oats", "milk", "honey"), {"vit": 2, "energy": 1}, 6, _("Мягкая молочная овсянка с мёдом.")),
    "walnut_porridge": (_("Каша с орехами"), ("oats", "walnuts", "butter"), {"atk": 3, "max_hp": 10}, 7, _("Густая каша с грецкими орехами и маслом.")),
    "mushroom_stew": (_("Грибное рагу"), ("dried_mushrooms", "potato", "onion", "salt"), {"matk": 3, "def": 2}, 8, _("Сытное рагу из сушёных грибов и картофеля.")),
    "chicken_broth": (_("Куриный бульон"), ("cooked_chicken", "carrot", "salt"), {"combat_hp_regen": 4, "max_hp": 12}, 9, _("Лёгкий куриный бульон с морковью.")),
    "fish_toast": (_("Тост с копчёной рыбой"), ("bread", "smoked_fish", "lemon"), {"atk": 3, "mdef": 2}, 8, _("Хрустящий тост с копчёной рыбой и лимоном.")),
    "cheese_toast": (_("Сырный тост"), ("bread", "cheese", "butter"), {"def": 3, "max_hp": 8}, 6, _("Поджаренный хлеб с расплавленным сыром.")),
    "blueberry_toast": (_("Тост с черничным вареньем"), ("bread", "berry_preserves", "butter"), {"luck": 7, "max_mp": 7}, 6, _("Тост с густым черничным вареньем.")),
    "garden_salad": (_("Огородный салат"), ("tomato", "cucumber", "sweet_pepper", "salt"), {"eva": 2, "mdef": 2}, 6, _("Хрустящий салат из свежих овощей.")),
    "chickpea_salad": (_("Салат с нутом"), ("cooked_chickpeas", "tomato", "rosemary"), {"def": 2, "loot": 7}, 7, _("Нут и томаты с ароматом розмарина.")),
    "trail_sandwich": (_("Походный бутерброд"), ("bread", "cheese", "pickled_cucumbers"), {"loot": 6, "vit": 2}, 7, _("Сытный бутерброд с сыром и солёными огурцами.")),
    "plum_compote": (_("Сливовый компот"), ("plum", "honey", "peppermint"), {"spd": 2, "energy": 1}, 6, _("Сливовый напиток с мятой и мёдом.")),
    "mint_lemonade": (_("Мятный лимонад"), ("lemon", "peppermint", "honey"), {"energy": 2, "mdef": 1}, 7, _("Освежающий лимонад с мятой.")),
    "berry_dessert": (_("Клубничный десерт"), ("strawberries", "milk", "honey"), {"friendship": 2, "max_mp": 8}, 7, _("Нежный молочный десерт со свежей клубникой.")),
    "strawberry_pancakes": (_("Блинчики с клубникой"), ("flour", "milk", "butter", "strawberries"), {"friendship": 2, "energy": 1}, 8, _("Мягкие блинчики со свежей клубникой.")),
    "cabbage_stew": (_("Тушёная капуста"), ("cabbage", "carrot", "tomato_paste", "black_pepper"), {"vit": 3, "eva": 2}, 7, _("Капуста и морковь в пряном томатном соусе.")),
    "pepper_chicken": (_("Курица с перцем"), ("cooked_chicken", "sweet_pepper", "black_pepper", "onion"), {"atk": 3, "def": 2}, 9, _("Курица с луком и двумя видами перца.")),
    "rosemary_potatoes": (_("Картофель с розмарином"), ("potato", "butter", "rosemary", "salt"), {"loot": 8, "max_hp": 8}, 7, _("Картофель с розмарином и сливочным маслом.")),
    "cheese_flatbread": (_("Сырная лепёшка"), ("flour", "cheese", "milk", "salt"), {"def": 3, "energy": 1}, 6, _("Подрумяненная лепёшка с сырной начинкой.")),
    "apple_oat_crumble": (_("Яблочная крошка с овсянкой"), ("apple", "oats", "butter", "cinnamon"), {"max_hp": 12, "vit": 2}, 7, _("Яблоки под хрустящей овсяной крошкой.")),
    "pear_walnut_salad": (_("Салат с грушей и орехами"), ("pear", "walnuts", "cheese"), {"atk": 3, "mdef": 2}, 8, _("Груша, сыр и грецкие орехи в лёгком салате.")),
    "forest_cream_soup": (_("Сливочный лесной суп"), ("dried_mushrooms", "milk", "butter", "onion"), {"matk": 4, "combat_hp_regen": 3}, 9, _("Нежный грибной суп на молоке.")),
    "chickpea_chowder": (_("Похлёбка из нута"), ("cooked_chickpeas", "potato", "tomato_paste", "rosemary"), {"vit": 3, "loot": 8}, 9, _("Густая томатная похлёбка с нутом и картофелем.")),
    "hunter_pita": (_("Лепёшка охотника"), ("bread", "cooked_chicken", "pickled_cucumbers", "black_pepper"), {"atk": 4, "spd": 2}, 10, _("Лепёшка с курицей, огурцом и чёрным перцем.")),
    "lemon_fish_salad": (_("Рыбный салат с лимоном"), ("smoked_fish", "cucumber", "lemon", "peppermint"), {"eva": 3, "mdef": 3}, 9, _("Копчёная рыба с огурцом, мятой и лимоном.")),
    "blueberry_curd": (_("Черничный крем"), ("blueberries", "milk", "lemon", "honey"), {"luck": 8, "max_mp": 9}, 9, _("Сладкий молочный крем с черникой.")),
    "plum_cheese_toast": (_("Тост с сыром и сливой"), ("bread", "plum", "cheese", "honey"), {"friendship": 3, "max_hp": 8}, 9, _("Тост с сыром, сливой и каплей мёда.")),
    "tomato_flatbread": (_("Томатная лепёшка"), ("flour", "tomato_paste", "rosemary", "cheese"), {"def": 4, "energy": 2}, 8, _("Лепёшка с томатами, розмарином и сыром.")),
    "berry_herbal_tea": (_("Ягодный чай с мятой"), ("berry_preserves", "peppermint", "lemon"), {"luck": 5, "energy": 2}, 6, _("Мятный чай с ягодным вареньем и лимоном.")),
}

define kitchen_recipes = {
    "bread_with_jam": ("bread", "jam"),
    "baked_apple": ("apple", "cinnamon"),
    "vegetable_soup": ("potato", "carrot", "onion", "salt"),
    **{item_id: row[1] for item_id, row in kitchen_dishes.items()},
}

define kitchen_starter_recipes = ("bread_with_jam", "baked_apple", "vegetable_soup", "honey_oatmeal")

define kitchen_dish_tiers = {
    "common": ("bread_with_jam", "baked_apple", "vegetable_soup"),
    "uncommon": ("honey_apple", "spiced_pear", "honey_oatmeal", "cheese_toast", "blueberry_toast", "garden_salad", "plum_compote", "cabbage_stew"),
    "rare": ("berry_oatmeal", "walnut_porridge", "mushroom_stew", "fish_toast", "chickpea_salad", "trail_sandwich",
             "berry_dessert", "rosemary_potatoes", "cheese_flatbread", "apple_oat_crumble", "pear_walnut_salad", "tomato_flatbread"),
    "epic": ("chicken_broth", "mint_lemonade", "strawberry_pancakes", "lemon_fish_salad", "blueberry_curd", "plum_cheese_toast", "berry_herbal_tea"),
    "legendary": ("forest_cream_soup", "pepper_chicken", "chickpea_chowder"),
    "mythical": ("hunter_pita",),
}
define kitchen_dish_rarity = {dish: rank for rank, dishes in kitchen_dish_tiers.items() for dish in dishes}
define kitchen_dish_price_bonus = {"common": 0, "uncommon": 7, "rare": 13, "epic": 21, "legendary": 34, "mythical": 50}
define kitchen_dish_values = {
    "bread_with_jam": 5, "baked_apple": 6, "vegetable_soup": 9,
    **{dish: row[3] + kitchen_dish_price_bonus[kitchen_dish_rarity[dish]] for dish, row in kitchen_dishes.items()},
}

define kitchen_scroll_items = {
    "recipe_scroll_" + dish: {
        "name": _("Свиток рецепта") + " · " + name,
        "description": _("Прочитай свиток, чтобы добавить рецепт блюда в кухонную книгу."),
        "type": "recipe", "max_stack": 20, "sellable": False, "unlocks_recipe": dish, "rarity": kitchen_dish_rarity[dish],
        "icons": {"small": "images/items/small/kitchen_recipe_scroll.png"},
    }
    for dish, name in tuple((item_id, row[0]) for item_id, row in kitchen_dishes.items())
    if dish not in kitchen_starter_recipes
}

define expanded_food_items = {
    **{item_id: dict(name=row[0], type="resource", cooking_ingredient=True, edible=bool(row[2]),
                     food_bonus=row[2], max_stack=1 if row[3] else 20, value=row[1],
                     rarity="uncommon" if row[1] >= 6 else "common",
                     icons={"small": "images/items/small/" + item_id + ".webp"},
                     **({"uses": row[3]} if row[3] else {}))
       for item_id, row in pantry_ingredients.items()},
    **{item_id: dict(name=row[0], type="resource", edible=True, food_bonus=row[2], max_stack=20,
                     description=row[4], value=kitchen_dish_values[item_id], rarity=kitchen_dish_rarity[item_id],
                     icons={"small": "images/items/small/" + item_id + ".webp"})
       for item_id, row in kitchen_dishes.items()},
    "spoiled_food": {
        "name": _("Испорченные продукты"), "description": _("Неудачное блюдо. Его можно выбросить."),
        "type": "resource", "max_stack": 20, "sellable": False,
        "icons": {"small": "images/items/small/spoiled_food.webp"},
    },
}

define food_satiety = {
    "peppermint": 2, "rosemary": 2, "lemon": 4, "jam": 4, "honey": 4, "butter": 4,
    "berry_preserves": 4, "tomato_paste": 4, "onion": 5, "pickled_cucumbers": 6,
    "strawberries": 6, "blueberries": 6, "plum": 7, "cucumber": 7,
    "tomato": 8, "sweet_pepper": 8, "cabbage": 8, "carrot": 8,
    "apple": 10, "pear": 10, "milk": 10, "dried_mushrooms": 10,
    "walnuts": 12, "cheese": 12, "bread": 12, "oats": 14, "potato": 14,
    "cooked_chickpeas": 16, "smoked_fish": 18, "cooked_chicken": 20,
    "berry_herbal_tea": 5, "mint_lemonade": 8, "plum_compote": 10,
    "baked_apple": 16, "honey_apple": 18, "spiced_pear": 18,
    "berry_dessert": 20, "blueberry_curd": 22, "garden_salad": 22,
    "student_lunch": 52, "bread_with_jam": 24, "blueberry_toast": 24, "pear_walnut_salad": 28,
    "cheese_toast": 28, "plum_cheese_toast": 28, "rosemary_potatoes": 28,
    "vegetable_soup": 30, "chicken_broth": 30, "cheese_flatbread": 30,
    "apple_oat_crumble": 30, "strawberry_pancakes": 32, "fish_toast": 32,
    "honey_oatmeal": 32, "berry_oatmeal": 32, "trail_sandwich": 34,
    "walnut_porridge": 34, "chickpea_salad": 34, "lemon_fish_salad": 34,
    "tomato_flatbread": 34, "cabbage_stew": 36, "mushroom_stew": 38,
    "forest_cream_soup": 40, "chickpea_chowder": 42, "pepper_chicken": 45,
    "hunter_pita": 48,
}

define food_bonus_labels = (
    ("max_hp", _("Макс. HP")), ("max_mp", _("Макс. MP")),
    ("atk", _("Атака")), ("def", _("Защита")), ("matk", _("Магическая атака")),
    ("mdef", _("Магическая защита")), ("spd", _("Скорость")), ("eva", _("Уклонение")),
    ("vit", _("Выносливость")), ("luck", _("Шанс редкой добычи, п. п.")),
    ("loot", _("Шанс дополнительной добычи, п. п.")), ("friendship", _("Прирост отношений")),
    ("combat_hp_regen", _("HP за ход в бою")),
)
