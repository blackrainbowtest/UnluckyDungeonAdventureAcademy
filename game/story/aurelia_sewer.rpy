label aurelia_sewer_entry:
    if not aurelia_sewer_available():
        jump academy_location
    if not pay_expedition():
        jump academy_location
    $ squad_begin_expedition()
    $ dungeon_ambience("sewer", {0: "rat_squeaks", 1: "sewer_grate", 2: "cave_crawl"}.get(aurelia_sewer_section))
    scene expression day01_background("sewer_corridor", _("Канализация академии"), fallback="training_dungeon")
    window auto
    if aurelia_sewer_section == 0:
        "Под люком пахнет сыростью. Из бокового стока выскакивают две крысы."
        call dungeon_combat("cave_rat", support=("cave_rat",), background_kind="sewer_corridor", reward_kind="sewer") from aurelia_after_sewer_rats
        if _return != "victory":
            jump aurelia_sewer_retreat
        $ aurelia_sewer_section = 1

    if aurelia_sewer_section == 1:
        "За второй решёткой на кирпичах дрожит бесцветная слизь. Стоит Найре шагнуть ближе, как она срывается со стены."
        call dungeon_combat("slime", background_kind="sewer_corridor", reward_kind="sewer") from aurelia_after_sewer_slime
        if _return != "victory":
            jump aurelia_sewer_retreat
        $ aurelia_sewer_section = 2

    scene expression day01_background("sewer_weaver_nest", _("Гнездо Ткачихи"), fallback="starter_cave_guardian_hall")
    if aurelia_journal_quest() == aurelia_search_quest:
        "Под стеной лежит девочка. Найра окликает её, но ответа нет. Рядом с протянутой рукой застрял тряпичный заяц."
    else:
        "Тряпичный заяц висит над каналом, зацепившись уцелевшим ухом за паутину."
    "С потолка спускается женщина с длинными паучьими лапами. Одной лапой она перехватывает нить возле зайца, другой перекрывает проход."
    call dungeon_combat("sewer_weaver", background_kind="sewer_weaver_nest", reward_kind="sewer") from aurelia_after_sewer_weaver
    if _return != "victory":
        jump aurelia_sewer_retreat
    $ quest_event("boss", "sewer_weaver")
    $ nyra_record_stat("other_bosses")
    $ calendar_advance_hour()
    if aurelia_journal_quest() == aurelia_search_quest:
        "Найра забирает зайца и зовёт караул академии. Она ждёт у люка, пока караульные поднимают девочку наверх."
    else:
        "Найра снимает зайца с паутины. В приют он вернётся вместе с ней."
    $ dungeon_ambience()
    jump academy_location

label aurelia_sewer_retreat:
    $ dungeon_ambience()
    if not player["hp"]:
        $ change_player_hp(1)
        "Караульная вытаскивает Найру к люку и помогает ей перевязать раны."
    else:
        "Найра поднимается по лестнице во двор. Сюда ещё можно вернуться."
    $ calendar_advance_hour()
    jump academy_location
