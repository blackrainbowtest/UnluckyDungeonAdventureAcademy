init python:
    def bus_test_weaken():
        for enemy in squad_battle.living("enemy"):
            enemy["hp"] = int(enemy["key"]=="enemy_0")
        squad_battle.units[squad_battle.actor]["first_strike"] = True
        squad_battle.inspect("enemy_0")

label last_bus_test_start:
    $ dungeon_combat_taught = stream_briefed = True
    $ boss_reactions_seen.add("vishap")
    $ day_01_completed = True
    $ calendar_start_day(4,1)
    $ guild_test_unlock("F")
    $ web_stage = "done"
    $ bus_queue()
    $ world_state["current_location"] = "director_office"
    $ calendar_sleep_next_day()
    jump academy_location

testcase last_bus_dialogue_portraits:
    assert eval all(renpy.render(speaker.show_args["portrait"], 1024, 1536, 0, 0).get_size() == (size, size) for speaker, size in ((riven, 620), (gate_guard, 280), (bus_driver, 610), (bus_conductor, 610)))

testcase last_bus_route:
    run Language(None)
    run Start("last_bus_test_start")
    advance until "Автобус ходит кругами" timeout 25
    click "Автобус ходит кругами"
    advance until id "guild_liriel" timeout 20
    assert eval bus_day==6 and quest_completed("last_bus_5") and not bus_ready()
    run Function(calendar_sleep_next_day)
    run SetDict(world_state,"current_location","beginner_forest")
    run Jump("academy_location")
    click id "last_bus"
    advance until "Занять место на дереве до 20:00"
    click "Занять место на дереве до 20:00"
    advance until "Подслушать с дерева" timeout 15
    click "Подслушать с дерева"
    advance until id "academy_to_bus_stop" timeout 15
    assert eval bus_day==7 and bus_ready() and bus_flags["password"]
    run SetDict(world_state,"current_location","academy_guild")
    run Jump("academy_location")
    click id "last_bus"
    advance until "Передать Лириэль полный отчёт" timeout 18
    click "Передать Лириэль полный отчёт"
    advance until "Ответить тремя ударами и направить жуков к завалу" timeout 18
    click "Ответить тремя ударами и направить жуков к завалу"
    advance until id "squad_menu_physical" timeout 25
    run Function(bus_test_weaken)
    click id "squad_menu_physical"
    pause .4
    click id "squad_sector_attack"
    pause .35
    click id "squad_action_normal"
    pause until eval squad_battle.target_mode == "normal" timeout 10
    click id "squad_confirm"
    advance until id "guild_liriel" timeout 18
    assert eval quest_completed("last_bus_7")
    run Function(calendar_sleep_next_day)
    run Jump("academy_location")
    click id "last_bus"
    advance until "Оранжерея · переплести корни в изгородь" timeout 18
    click "Оранжерея · переплести корни в изгородь"
    advance until id "squad_menu_physical" timeout 25
    run Function(bus_test_weaken)
    click id "squad_menu_physical"
    pause .4
    click id "squad_sector_attack"
    pause .35
    click id "squad_action_normal"
    pause until eval squad_battle.target_mode == "normal" timeout 10
    click id "squad_confirm"
    advance until id "guild_liriel" timeout 18
    assert eval quest_completed("last_bus_8")
    run Function(calendar_sleep_next_day)
    run Jump("academy_location")
    click id "last_bus"
    advance until "Показать список Риот и доверить ей погоню" timeout 18
    click "Показать список Риот и доверить ей погоню"
    advance until id "squad_menu_physical" timeout 25
    run Function(bus_test_weaken)
    click id "squad_menu_physical"
    pause .4
    click id "squad_sector_attack"
    pause .35
    click id "squad_action_normal"
    pause until eval squad_battle.target_mode == "normal" timeout 10
    click id "squad_confirm"
    advance until id "guild_liriel" timeout 18
    assert eval quest_completed("last_bus_9")
    run Function(calendar_sleep_next_day)
    run Jump("academy_location")
    click id "last_bus"
    advance until "Водитель" timeout 18
    click "Водитель"
    advance until "Ученица" timeout 18
    click "Ученица"
    advance until "Пассажир в робе" timeout 18
    click "Пассажир в робе"
    advance until "Вишап подставил спину" timeout 18
    click "Вишап подставил спину"
    advance until id "guild_liriel" timeout 18
    assert eval quest_completed("last_bus_10")
    run Function(calendar_sleep_next_day)
    run Jump("academy_location")
    click id "last_bus"
    advance until "Перехватить охотников и показать им подложный договор" timeout 18
    click "Перехватить охотников и показать им подложный договор"
    advance until id "guild_liriel" timeout 18
    assert eval quest_completed("last_bus_11")
    run Function(calendar_sleep_next_day)
    run Jump("academy_location")
    click id "last_bus"
    advance until "Назвать пароль «Пустое место»" timeout 18
    click "Назвать пароль «Пустое место»"
    advance until "Показать подлог гильдии" timeout 18
    click "Показать подлог гильдии"
    advance until id "guild_liriel" timeout 18
    assert eval quest_completed("last_bus_12")
    run Function(calendar_sleep_next_day)
    run Jump("academy_location")
    click id "last_bus"
    advance until "Риот · Фальстарт · спасение от хвоста" timeout 18
    click "Риот · Фальстарт · спасение от хвоста"
    advance until "Бежать навстречу, натягивая верёвку" timeout 18
    click "Бежать навстречу, натягивая верёвку"
    advance until "Момо · Чужой голос · сорвать выдох" timeout 18
    click "Момо · Чужой голос · сорвать выдох"
    advance until "Книжной полки для Аурелии" timeout 18
    click "Книжной полки для Аурелии"
    advance until id "guild_liriel" timeout 18
    assert eval quest_completed("last_bus_13")
    run Function(calendar_sleep_next_day)
    run Jump("academy_location")
    run Jump("last_bus_model_test")
    advance until id "dragon_aim_button" timeout 30
    click id "dragon_aim_button"
    click id "dragon_cell_4"
    assert eval squad_battle.units["enemy_0"]["aim"]==4
    run SetDict(squad_battle.units["enemy_0"],"hp",1)
    run SetDict(squad_battle.units[squad_battle.actor],"first_strike",True)
    click id "squad_menu_physical"
    pause .4
    click id "squad_sector_attack"
    pause .35
    click id "squad_action_normal"
    pause until eval squad_battle.target_mode == "normal" timeout 10
    click id "squad_confirm"
    advance until "Обрушить шахту за последним автобусом" timeout 20
    click "Обрушить шахту за последним автобусом"
    advance until id "hud_inventory" timeout 20
    assert eval quest_completed("last_bus_14") and bus_day==15 and bus_flags["ending"]=="collapse"
    assert eval inventory_has("gear_ember_ring")

label last_bus_model_test:
    python:
        assert calendar_elapsed_days()==13
        squad_begin_expedition()
        sample = SquadCombat("vishap",None,2,None,(),roster=bus_party())
        dragon = sample.units["enemy_0"]
        assert len(set(dragon["cells"]))==9 and len(sample.living("enemy"))==1
        assert {"riot","mimic","proof"}.issubset(dragon["helps"])
        dragon["aim"] = 0
        dragon_damage(dragon,10,True)
        dragon["aim"] = 4
        assert dragon_damage(dragon,10)==14
        dragon["aim"] = dragon["warning"] = 1
        dragon_damage(dragon,10,True)
        assert dragon["staggered"] and dragon["warning"] is None
        test_room_clear("story",("shade_hound",),2)
        world_state["current_location"] = "bus_stop"
    jump last_bus

label bus_roster_check:
    $ squad_members = ("momo", "ironclad", "embertail", "riot")
    $ squad_battle = SquadCombat("shade_hound_alpha",None,2,None,(),roster=bus_party("aurelia", 1))
    show screen nyra_character_sheet(initial_tab="squad")
    pause
    return

testcase bus_roster_consistency:
    run Start("bus_roster_check")
    pause until id "story_guest_aurelia" timeout 15
    assert eval squad_display_roster() == ("momo", "aurelia", "embertail", "riot")
    assert eval squad_members == ("momo", "ironclad", "embertail", "riot")
    assert eval not squad_story_guest("momo") and bus_party("aurelia") is None
    assert eval bus_party("riot") == squad_members
    click id "squad_roster_2"
    assert id "story_guest_aurelia"
    click id "player_panel_close"
    run SetVariable("squad_battle", None)
    assert eval squad_display_roster() == squad_members and not squad_story_guest("aurelia")
    run SetVariable("squad_members", (None,None,None,None))
    assert eval bus_party() == (None,None,None,None)
    assert eval bus_party("aurelia") == ("aurelia",None,None,None)
    assert eval all(d["portrait"] != missing_art and renpy.loadable(d["portrait"]) for d in character_registry.values() if d["type"]=="npc")

label bus_ambush_check:
    $ squad_members = (None, None, None, None)
    $ bus_entry_paid = True
    $ dungeon_combat_taught = True
    $ player["stats"]["spd"] = 100
    call bus_fight(bus_packs["cult_patrol"], bus_enemy_arenas["cult_patrol"])
    return

testcase bus_ambush_solo:
    run Start("bus_ambush_check")
    advance until id "squad_end_turn" timeout 25
    assert eval [u["key"] for u in squad_battle.living("ally")] == ["nyra"]
    assert eval len(squad_battle.living("enemy")) == 3
