label bus_damage:
    if bus_flags["garden"]:
        "Сквозь провал в куполе видно звёзды. На месте телескопа торчит обломок оси."
        cael "Кто первым увидел трещину?"
        aelyn "Я. Сбила стрелой защёлку, чтобы все успели наружу. Простите за линзу."
        cael "За такую стрельбу я бы отдал и вторую."
    else:
        "Из-под двери оранжереи течёт тёплая вода. Сэльма держит в подоле горсть земли с двумя ростками."
        selma "Больше не унесла."
        vyrazitha "Это маточные побеги. Дай мне весну, и я ими весь двор засажу."
    $ quest_begin_story("bus_repair", track=False)
    liriel "Повреждённое здание я закрыла. Если найдёшь час на ремонт, бригада ждёт здесь, в гильдии."
    return

label bus_supplies:
    $ bus_site = world_state["current_location"]
    if "garden" in bus_flags and bus_site in ("greenhouse", "observatory") and academy_location_available(bus_site) and not bus_flags.get("supplies_" + bus_site):
        $ bus_flags["supplies_" + bus_site] = True
        $ bus_loot.extend(["forest_dry_leaf" if bus_site == "greenhouse" else "copper_ore"] * 3)
        $ bus_collect()
    jump academy_location

label bus_repair:
    if world_state["current_location"] != "academy_guild" or "garden" not in bus_flags or quest_completed("bus_repair"):
        jump academy_location
    if not quest_current("bus_repair"):
        $ quest_begin_story("bus_repair", track=False)
    if quest_status("bus_repair") in ("accepted", "progress"):
        if bus_flags["garden"]:
            zeyra "Купол на месте. Осталось закрепить ось телескопа."
        else:
            selma "Саженцы уже в земле. Поможешь стянуть рамы?"
        menu:
            "Отдать медную руду для скоб" if inventory_transferable_count("copper_ore") > 0:
                if not inventory_remove("copper_ore"):
                    jump academy_location
            "Поработать с бригадой · 1 час":
                $ calendar_advance_hour()
            "Вернуться позже":
                jump academy_location
        $ quest_event("episode", "bus_repair")
    $ quest_claim("bus_repair")
    if quest_completed("bus_repair"):
        if bus_flags["garden"]:
            aelyn "Обсерватория открыта. Загляни в окуляр. Видишь царапину? Это моя стрела."
        else:
            selma "Оранжерея открыта. Один росток уже вцепился в рукав. Узнал меня!"
    jump academy_location
