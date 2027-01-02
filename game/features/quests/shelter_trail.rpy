default trail_help = 0
default trail_offer_day = -1
default trail_jibe_day = -1
default trail_seen_room = None
default trail_chests = []
default trail_watch = None
default trail_watch_day = -1

define trail_packs = (
    ("blacktail_scout",),
    ("blacktail_assassin", "blacktail_scout"),
    ("blacktail_heavy", "blacktail_assassin"),
    ("blacktail_heavy", "blacktail_scout", "blacktail_assassin"),
)

init python:
    def trail_encounter(room):
        global trail_seen_room, trail_watch, trail_watch_day, trail_offer_day, trail_jibe_day
        entering = room != trail_seen_room
        trail_seen_room = room
        if not entering or not day_01_completed or not training_permit or momo_morning_stage or not squad_editable():
            return
        today = calendar_elapsed_days()
        # Ignore compulsory story steps when measuring voluntary activity.
        active = tuple(sorted((key, tuple(sorted(runs[-1]["progress"].items())))
            for key,runs in quest_runs.items() if runs and runs[-1]["state"]=="accepted"
            and key in quest_definitions and quest_definitions[key]["source"] in ("academy_board","guild_board")))
        if active != trail_watch:
            trail_watch, trail_watch_day = active, today
        if room in ("training_grounds","beginner_forest") and trail_help < 3 and today > trail_offer_day:
            if len(active) <= 2 or today - trail_watch_day >= 2:
                trail_offer_day = today
                return "help"
        if (trail_help and room in ("academy_courtyard","academy_hall","main_gate")
                and today > trail_jibe_day and renpy.random.random() < .24):
            trail_jibe_day = today
            return renpy.random.choice(("odelle","maris"))

    def trail_rescue():
        global trail_help
        if trail_help >= 3:
            return
        if not trail_help:
            quest_begin_story("shelter_errands", track=False)
        trail_help += 1
        quest_event("shelter_help")
        if trail_help == 3:
            quest_complete_story("shelter_errands")
            quest_begin_story("shelter_hideout", track=not quest_tracked)

    def trail_unlock_cache():
        if trail_chests or quest_status("shelter_hideout") != "accepted":
            return
        pack = power_generate("gear_smuggler_pack","hideout",level=min(50,player["level"]),quality=100)
        for gem in ("amethyst","lapis_lazuli","fire_ruby","magma_pearl"):
            trail_chests.append(dict(gold=renpy.random.randint(95,155),items={gem:2}))
        trail_chests[-1]["items"]["gear_smuggler_pack"] = 1
        trail_chests[-1]["gear"] = {"gear_smuggler_pack":[pack]}
        quest_event("hideout_clear")
        quest_complete_story("shelter_hideout")

    def trail_take(index):
        gold, received = chest_loot_take(trail_chests[index])
        if gold:
            inventory_gain_gold(gold)
            received["gold"] = gold
        return received

    def trail_contents(chest):
        return dict(chest["items"],gold=chest["gold"]) if chest["gold"] else dict(chest["items"])

    def trail_available():
        return quest_status("shelter_hideout")=="accepted" or any(trail_contents(c) for c in trail_chests)

label shelter_trail_meeting:
    window auto
    if trail_notice != "help":
        $ trail_speaker = renpy.translate_string(campus_cast[trail_notice][0])
        show nyra deadpan at nyra_courtyard_position, sprite_idle
        show expression character_sprite(trail_notice) as trail_rival at partner_position, sprite_idle
        if trail_notice == "odelle":
            "[trail_speaker]" "Найра, ты теперь с беспризорниками водишься? Смотри, сапоги утащат." (show_portrait=character_portrait(trail_notice)) id shelter_trail_line_0
            show nyra shrug
            nyra "Да кто ж их возьмёт? Подошва отходит." id shelter_trail_line_1
            show nyra shrug at nyra_exit_left
            "Одель машинально нагнулась проверить шов. Найра уже свернула за угол." id shelter_trail_line_2
        else:
            "[trail_speaker]" "Говорят, у тебя новая свита. Средний рост — по пояс." (show_portrait=character_portrait(trail_notice)) id shelter_trail_line_3
            show nyra smug
            nyra "Зато при встрече бегут обниматься. Твои к тебе так бегут?" id shelter_trail_line_4
        hide nyra
        hide trail_rival
        return
    show nami neutral at child_left
    if trail_help == 0:
        "Девочка с кошачьими ушами тянет за собой тележку. Одно колесо катится отдельно." id shelter_trail_line_5
        nami "Эй! Задержи его! Оно уже второй раз сбегает!" id shelter_trail_line_6
        menu:
            "Поймать колесо и помочь с ремонтом":
                nyra "Поймала. А гайка где?" id shelter_trail_line_7
                nami "В кармане. Я думала, она лишняя. Я Нами, из приюта." id shelter_trail_line_8
                "Найра придержала ось, пока Нами затягивала гайку. На этот раз лишних деталей не осталось." id shelter_trail_line_9
            "Пройти мимо":
                hide nami
                return
    elif trail_help == 1:
        nami "Постой. У тебя же когти острые? Можешь меня освободить?" id shelter_trail_line_10
        "Нами в трёх местах пришила рукав к одеялу." id shelter_trail_line_11
        menu:
            "Распороть шов и дошить вместе":
                nyra "А почему на одеяле карман?" id shelter_trail_line_12
                nami "Для руки. Если ночью страшно, соседка сунет туда свою. И будешь знать, что она рядом." id shelter_trail_line_13
                "Найра молча пришила второй карман с другого края." id shelter_trail_line_14
            "Извини, я спешу":
                hide nami
                return
    else:
        nami "У нас со двора мешки с мукой пропадают. Я караулила всю ночь. До самого ужина." id shelter_trail_line_15
        menu:
            "Помочь Нами поставить сигнализацию":
                "Из бечёвки, ложек и двух кружек получилась ловушка. На пробу сбежался весь двор." id shelter_trail_line_16
                nami "Слышали? Вот так и звенело в лесу! У них на поясе наши кружки!" id shelter_trail_line_17
            "Пройти мимо":
                hide nami
                return
    $ trail_rescue()
    if trail_help == 3:
        show lunetta neutral at child_right
        lunetta "Мы видели, где они живут. В Лесу новичков за поваленной сосной. Там ещё четыре сундука!" id shelter_trail_line_18
        nyra "А теперь обещайте, что за мной не пойдёте." id shelter_trail_line_19
        nami "А если очень тихо?" id shelter_trail_line_20
        nyra "Нами. Кружки." id shelter_trail_line_21
        hide lunetta
    hide nami
    return

label shelter_raid:
    if world_state["current_location"] != "beginner_forest" or not trail_available() or not squad_editable():
        jump academy_location
    scene beginner_clearing_bg
    window auto
    if not trail_chests:
        $ trail_cost = expedition_cost(2)
        "За сосной звякнули кружки. Бандиты из «Чёрного хвоста» пересчитывают кошельки. Четыре волны подряд. После отступления придётся начать заново." id shelter_trail_line_22
        menu:
            "Напасть · [trail_cost] энергии":
                if not pay_expedition(2):
                    jump academy_location
            "Вернуться за подкреплением":
                jump academy_location
        $ squad_begin_expedition()
        $ trail_wave = 0
        while trail_wave < len(trail_packs):
            $ trail_pack = trail_packs[trail_wave]
            $ trail_number = trail_wave + 1
            "Волна [trail_number] из 4" id shelter_trail_line_23
            call dungeon_combat(trail_pack[0], difficulty=1, support=trail_pack[1:], background_kind="forest") from shelter_wave_end
            if _return != "victory":
                if player["hp"] <= 0:
                    $ change_player_hp(1)
                $ calendar_advance_hour()
                jump academy_location
            $ trail_wave += 1
        $ trail_unlock_cache()
        $ calendar_advance_hour()
        scene beginner_clearing_bg
        "На мешках с мукой стоит печать приюта. Найра передала их дозору вместе со списком пропавших вещей." id shelter_trail_line_24
        nyra "А это, судя по инициалам на кошельках, личные сбережения господ разбойников." id shelter_trail_line_25
    while any(trail_contents(c) for c in trail_chests):
        window hide
        call screen shelter_treasure
        if _return == -1:
            jump academy_location
        $ trail_index = _return
        $ trail_drop = trail_contents(trail_chests[trail_index])
        call room_open(trail_drop) from shelter_open
        $ trail_received = trail_take(trail_index)
        call room_absorb(trail_drop,trail_received,"chest") from shelter_absorb
    jump academy_location

screen shelter_treasure():
    modal True
    key "game_menu" action Return(-1)
    text _("Тайник «Чёрного хвоста»") xalign .5 ypos 120 size 64 color "#FFE4AA" outlines [(4,"#160D26",0,0)]
    for index, chest in enumerate(trail_chests):
        $ pending = bool(trail_contents(chest))
        $ center = 590 + index * 460
        $ art = "guardian_chest" if index == 3 else "common_chest"
        add SquadGroundShadow(390) xcenter center ycenter 1044
        imagebutton:
            id ("shelter_chest_"+str(index))
            idle Transform("images/ui/dungeon_findings/"+art+(".webp" if pending else "_empty.webp"),xysize=(410,410))
            hover Transform("images/ui/dungeon_findings/"+art+".webp",xysize=(410,410),matrixcolor=BrightnessMatrix(.15))
            xcenter center
            ypos (677 if pending else 642)
            sensitive pending
            action Return(index)
    textbutton _("Вернуться в лес") style "modal_button" align (.5,.92) action Return(-1)
