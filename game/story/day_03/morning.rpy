default guild_school_morning_seen = False
default guild_quest_tutorial = False

label guild_school_morning:
    $ guild_school_morning_seen = True
    $ quest_begin_story("momo_guild_breakfast")
    show day01_nyra_sprite yawning at nyra_courtyard_position
    show day01_momo_sprite curious at day01_partner_position
    window auto
    day01_momo "Постой, Найра! Остановку пока отложим, а то опять потеряешься. Сначала завтрак и уроки."
    day01_momo "После завтрака я отмечу в журнале алхимию. В «Активных» можешь сменить задание или снять отслеживание, а пройденные лежат в «Завершённых»."
    day01_momo "И позавтракай. Можешь съесть хлеб с вареньем, который я принесла вчера, или приготовить себе порцию на кухне."
    if not inventory_has("bread_with_jam") and not (inventory_has("bread") and inventory_has("jam")):
        $ inventory_add("bread_with_jam", allow_overflow=True)
    if not inventory_has("bread"):
        $ inventory_add("bread", allow_overflow=True)
    if not inventory_has("jam"):
        $ inventory_add("jam", allow_overflow=True)
    menu:
        "Съесть вчерашний хлеб с вареньем" if inventory_has("bread_with_jam"):
            window hide
            call screen nyra_inventory(tutorial_food="bread_with_jam")
            if not _return:
                jump guild_school_breakfast
        "Позавтракать на кухне":
            jump guild_school_breakfast
    jump guild_school_breakfast_done

label guild_school_breakfast:
    $ world_state["current_location"] = "dormitory_5_kitchen"
    scene day01_bg_dormitory_05_kitchen
    show day01_nyra_sprite neutral at nyra_courtyard_position
    window hide
    while True:
        call screen day_02_breakfast_cooking
        if _return != "cook":
            if inventory_has("bread_with_jam"):
                call screen nyra_inventory(tutorial_food="bread_with_jam")
                if _return:
                    jump guild_school_breakfast_done
            jump guild_school_breakfast
        $ kitchen_timing_session = KitchenTiming(tutorial=True)
        call screen kitchen_timing(kitchen_timing_session)
        if day_02_cook_breakfast(tutorial=True, quality=_return):
            $ calendar_advance_hour()
            call screen nyra_inventory(tutorial_food="bread_with_jam")
            if _return:
                jump guild_school_breakfast_done
            while not _return:
                call screen nyra_inventory(tutorial_food="bread_with_jam")
            jump guild_school_breakfast_done
        $ renpy.notify(_("Для завтрака нужно больше 30%. Попробуй ещё раз."))


label guild_school_breakfast_done:
    $ quest_complete_story("momo_guild_breakfast")
    $ quest_begin_story("academy_story_alchemy")
    $ guild_quest_tutorial = True
    jump academy_location
