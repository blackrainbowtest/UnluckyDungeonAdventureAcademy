# Use the same recipes and completion path as regular workshop orders.
define workshop_assignments = {"gear_iron_sword": "practice_blade", "health_potion": "practice_brew"}

init python:
    def practice_pending(key):
        run = quest_current(workshop_assignments[key])
        return run and run["state"] == "accepted"

    def practice_assign(key):
        task = workshop_assignments[key]
        if quest_current(task) or not quest_can_accept(task, story=True):
            return
        quest_begin_story(task, track=not quest_tracked)
        if key == "gear_iron_sword":
            forge_known[key] = True
            fuel, count, tools, _points = forge_tiers[item_database[key].get("rarity", "common")]
            forge_owned_tools.update(dict.fromkeys(tools, True))
            ingredients = craft_plan(key, craft_limits(key)[0])["ingredients"]
            supplies = forge_material_requirements(ingredients, fuel, count).items()
        else:
            alchemy_owned_tools.update(dict.fromkeys(alchemy_required_tools(key), True))
            supplies = alchemy_recipes[key]
        for material, amount in supplies:
            inventory_add(material, amount, allow_overflow=True)

    def practice_finish(key):
        if key in workshop_assignments and practice_pending(key):
            quest_event("practice_craft", key)
            quest_complete_story(workshop_assignments[key])

label practice_blade_offer:
    window auto
    show vyrazitha neutral at partner_position
    show nyra curious at nyra_courtyard_position
    vyrazitha "Найра, чем будешь отбиваться, если слизень проглотит твоё оружие?" id blade_offer_1
    nyra "Погожу, пока переварит?" id blade_offer_2
    "Виразита положила на парту свёрток. По звону Найра насчитала два слитка." id blade_offer_3
    vyrazitha "Загляни в кузню. Скажи Айронклад, что от меня. Тут всё для запасного меча. Молоток тоже твой." id blade_offer_4
    $ practice_assign("gear_iron_sword")
    hide vyrazitha
    hide nyra
    return

label practice_brew_offer:
    window auto
    show momo awkward at partner_position
    show nyra curious at nyra_courtyard_position
    momo "Помнишь, я сказала, что научилась ловить стрелы?" id brew_offer_1
    nyra "Момо. Покажи ладони." id brew_offer_2
    momo "Да целы они! Просто завтра вторая попытка. Сваришь нам зелье здоровья?" id brew_offer_3
    "Момо сгрузила Найре в руки котелок со ступкой. Внутри лежали мята и баночка геля." id brew_offer_4
    nyra "Зелье будет у меня. А ты завтра ловишь мяч." id brew_offer_5
    $ practice_assign("health_potion")
    hide momo
    hide nyra
    return

label practice_workshop_intro(key):
    $ practice_run = quest_current(workshop_assignments[key])
    if practice_run.get("introduced"):
        return
    $ practice_run["introduced"] = True
    window auto
    show nyra curious at nyra_courtyard_position
    if key == "gear_iron_sword":
        $ nyra_meet_character("ironclad")
        $ player_contacts.setdefault("ironclad", {"friendship": forge_initial_friendship()})
        nyra "Я от Виразиты. Сказала, вы поможете мне с мечом." id blade_intro_1
        ironclad "Айронклад. Сразу договоримся, я держу железо, ты бьёшь. По железу." id blade_intro_2
        ironclad "У наковальни выбери железный меч. Оставь первый уровень, жми «Автозаполнение», потом «Начать ковку»." id blade_intro_3
        ironclad "Качай меха вверх-вниз, держи жар в зелёной зоне. А когда появится метка на клинке, бей по ней на зелёном." id blade_intro_4
        show nyra deadpan
        nyra "Теперь понимаю, почему вы сразу уточнили, куда бить." id blade_intro_5
    else:
        $ nyra_meet_character("morvel")
        $ player_contacts.setdefault("morvel", {"friendship": 0})
        nyra "Морвель, мне бы зелье здоровья. На случай, если Момо опять поймает стрелу." id brew_intro_1
        morvel "Опять? Так, к столу. Выбери зелье здоровья и нажми «Автозаполнение». Проверь, что в котелке и гель, и мята." id brew_intro_2
        morvel "Теперь «Начертить знак». Соедини три точки по образцу, вернись в первую и нажми «Сварить»." id brew_intro_3
        morvel "Флакон носи с собой. А лук я пока спрячу." id brew_intro_4
    hide nyra
    return
