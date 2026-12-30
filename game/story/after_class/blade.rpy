init 30 python:
    after_class_scenes["blade"] = ("academy_forge", 5, _("Эмбертейл · Реванш"), lambda: quest_status("ember_revenge") in ("accepted", "progress", "ready"))

label after_blade:
    show embertail neutral at partner_position
    if quest_status("ember_revenge") != "ready":
        embertail "Два куска меди. Не один, разрубленный пополам. Я уже пробовала."
        return "later"
    menu:
        "Отдать два куска меди и забрать бронзовый меч":
            $ quest_claim("ember_revenge")
        "Вернуться позже":
            return "later"
    if not quest_completed("ember_revenge"):
        return "later"
    "Эмбертейл разворачивает оба меча рукоятями к Найре."
    if after_class_memory.get("duel") == "duck":
        embertail "Пригнёшься — поймаю на обратном замахе."
    else:
        embertail "На этот раз не подставляй гарду. Я две ночи её шлифовала."
    menu:
        "Сделать ложный выпад":
            "Найра касается остриём её наплечника. Эмбертейл сияет."
            embertail "Ещё! Я почти поняла, как ты это делаешь!"
        "Ударить сверху":
            "Эмбертейл отводит меч и щёлкает Найру по носу."
            embertail "Один-ноль. Реванш за тобой."
    if bus_day in (13, 14) and embertail_joined:
        embertail "Слушай… Когда произносят «Вишап», у меня пальцы разжимаются. Первый раз такое."
        nyra "Тогда держи за вторую рукоять. Начнём вместе."
    return

init 25 python:
    quest_definitions["ember_revenge"] = dict(
        title=_("До первой искры"), description=_("Принеси Эмбертейл две медные руды в кузню академии и выбери «После занятий»."),
        category="personal", source="story", hidden=True, story_turn_in=True,
        location="academy_forge", waypoint="academy_forge", waypoint_button="after_class",
        objectives=(("deliver","copper_ore",2),), rewards={"items":{"gear_bronze_sword":1}})
