image starter_cave_bat = scene_sprite("cave_bat", "neutral", "Пещерная летучая мышь", renpy.list_files(), fallback=dungeon_enemy_placeholder())
image starter_cave_guardian = scene_sprite("stone_guardian", "neutral", "Каменный страж", renpy.list_files(), mirror=False, fallback_pose="combat")
image starter_cave_guardian neutral = "starter_cave_guardian"
image starter_cave_guardian arm_broken = scene_sprite("stone_guardian", "arm_broken", "Каменный страж", renpy.list_files(), mirror=False, fallback=dungeon_enemy_placeholder())
image starter_cave_guardian heavy_attack = scene_sprite("stone_guardian", "heavy_attack", "Каменный страж", renpy.list_files())
image starter_cave_mimic = scene_sprite("cave_mimic", "neutral", "Мимик", renpy.list_files(), fallback_pose="combat")


define cave_bat_sprite_dir = "images/characters/cave_bat/sprites/"
define cave_bat_idle_available = all(renpy.loadable(cave_bat_sprite_dir + "cave_bat_" + pose + ".webp")
                                    for pose in ("wings_up", "neutral", "wings_down"))

image starter_cave_bat_wings_up = scene_sprite("cave_bat", "wings_up", "Пещерная летучая мышь", renpy.list_files())
# Align the downstroke with the neutral pose before applying battle scale and mirroring.
image starter_cave_bat_wings_down = Transform(
    Composite((1330, 1330), (0, 48), cave_bat_sprite_dir + "cave_bat_wings_down.webp"),
    xysize=(960, 1020), fit="contain", yalign=1.0, xzoom=-1.0,
) if cave_bat_idle_available else missing_art
image starter_cave_bat_idle:
    "starter_cave_bat_wings_up"
    pause 0.12
    "starter_cave_bat"
    pause 0.12
    "starter_cave_bat_wings_down"
    pause 0.12
    "starter_cave_bat"
    pause 0.12
    repeat

image starter_cave_bat flying = "starter_cave_bat_idle" if cave_bat_idle_available else missing_art

label starter_cave_entry:
    window auto
    if not training_permit:
        "Сначала нужно получить допуск у инструктора."
        jump academy_location
    if game_calendar["time_of_day"] not in ("day", "evening"):
        "Начальная пещера открыта днём и вечером."
        jump academy_location

    $ cave_level = player.get("level", 1)
    call screen cave_difficulty_picker(cave_level)
    $ cave_difficulty = _return
    if not cave_difficulty:
        jump academy_location

    if not starter_cave_enter(cave_difficulty):
        if nyra_energy["locked"]:
            "Энергия заблокирована до следующего дня."
        else:
            "Для входа не хватает энергии."
        jump academy_location

    $ action_cue("stairs")
    show screen hud(story_mode=True, location_title=_("Начальная пещера"))

label starter_cave_explore:
    $ dungeon_ambience(dungeon_room_sound(starter_cave_current_rooms()[starter_cave_state["room"]]))
    scene expression starter_cave_backdrop(starter_cave_state["room"])
    $ poke_enter("cave",starter_cave_state["room"])
    if poke_visible("nyra"):
        show nyra holding_map at nyra_courtyard_position
    $ cave_here = starter_cave_state["room"]
    $ cave_target = starter_cave_room_enemy(cave_here)
    if cave_here == "entrance" and rescue_map:
        $ rescue_map = False
        $ cave_bonus("iron_ore", 4)
    $ incident = cave_present_event(cave_here)
    if incident:
        call cave_incident(incident) from cave_incident_return
        if _return == "defeated":
            jump starter_cave_defeat
        if _return == "retreat":
            jump starter_cave_exit
        jump starter_cave_explore
    if starter_cave_state.get("ambush"):
        $ cave_target = starter_cave_state["ambush"]
        window auto
        nyra "Тихо… За нами кто-то увязался. Берегись!"
        jump starter_cave_ambush
    if cave_target and starter_cave_current_rooms()[cave_here].get("boss") and cave_here not in starter_cave_state.get("sealed",()):
        $ starter_cave_state.setdefault("sealed",[]).append(cave_here)
        window auto
        nyra "Слышали? Двери за нами захлопнулись. Пока не одолеем босса, отсюда не выйти."
    if cave_target and not starter_cave_current_rooms()[cave_here].get("boss") and starter_cave_enemy_aggressive(cave_target,cave_here):
        $ renpy.notify(_("Засада! Противник нападает."))
        jump starter_cave_ambush
    show screen starter_cave_map
    window hide
    call screen starter_cave_actions
    $ cave_action, cave_target = _return
    hide screen starter_cave_map

    if cave_action == "flee":
        jump starter_cave_exit
    if cave_action == "door":
        $ door_active = True
        while door_active and cave_door_locked(cave_target) and not starter_cave_room_enemy(cave_here):
            call screen cave_door_choice(cave_target)
            if _return == "pick":
                call start_lockpicking(cave_target,"common",_("Запертая дверь"),starter_cave_state["locks"], is_door=True)
                $ door_active = False
            elif _return == "force":
                $ door_hp_before = player["hp"]
                $ cave_force_door(cave_target)
                if player["hp"] < door_hp_before:
                    $ door_loss = door_hp_before - player["hp"]
                    nyra "Ай! Ещё и заноза… (−[door_loss] HP)" id cave_door_splinter
                    if not player["hp"]:
                        if dungeon_try_emergency_dash():
                            "[dungeon_dash_message!t]"
                            jump starter_cave_exit
                        jump starter_cave_defeat
            else:
                $ door_active = False
        if cave_door_locked(cave_target):
            jump starter_cave_explore
        $ cave_action = "move"
    if cave_action in ("move", "route"):
        if starter_cave_current_rooms()[cave_target].get("boss") and starter_cave_room_enemy(cave_target):
            $ action_cue("boss_near")
            call screen dungeon_boss_warning()
            if not _return:
                jump starter_cave_explore
        if cave_action == "route":
            $ cave_route(cave_target)
        else:
            $ starter_cave_move(cave_target)
    elif cave_action == "inspect":
        $ cave_description = starter_cave_discover(cave_target)
        $ cave_reveal_bonus(cave_here)
        if cave_search_door():
            $ action_cue("secret")
            $ cave_description = _("За осыпью обнаружилась запертая дверь. На карте отмечена кладовая.")
        show screen starter_cave_actions(interactive=False)
        window auto
        "[cave_description!t]"
        hide screen starter_cave_actions
    elif cave_action in ("harvest", "unlock_key", "lockpick"):
        if starter_cave_noticed_trap(cave_target):
            $ action_cue("trap_notice")
            window auto
            $ cave_trap_hint = starter_cave_findings[cave_target].get("trap_kind")
            if cave_trap_hint == "rope":
                nyra "Под свёртком натянута леска. Если потянуть, что-то сорвётся сверху."
            elif cave_trap_hint == "potion":
                nyra "Под пробкой торчит тонкая нить. Стоит поднять флакон, и пробка вылетит."
            else:
                nyra "Погоди. Здесь есть нажимная пластина."
            menu:
                "Оставить ловушку в покое":
                    jump starter_cave_explore
                "Всё равно проверить находку":
                    pass
        if cave_action == "unlock_key" and not starter_cave_use_chest_key(cave_target):
            jump starter_cave_explore
        if cave_action == "unlock_key":
            $ event_fx("chest_open")
        if cave_action == "lockpick":
            $ cave_finding = starter_cave_findings[cave_target]
            call start_lockpicking(cave_target, cave_finding["lock"]["rarity"], cave_finding["name"], starter_cave_state["locks"]) from starter_cave_after_lockpicking
            if not _return:
                jump starter_cave_explore
        if starter_cave_findings[cave_target].get("tool") and not starter_cave_state["hazards"].get(cave_target) and cave_target not in starter_cave_state.get("strikes",{}):
            $ mine_spots = renpy.random.sample([(265,338),(425,246),(515,412),(366,443),(490,320)],3)
            call screen cave_mine(cave_target,mine_spots)
            $ starter_cave_state.setdefault("strikes",{})[cave_target] = _return
        $ cave_hazard = starter_cave_harvest(cave_target)
        if isinstance(cave_hazard,tuple) and cave_hazard[0]=="collect" and cave_hazard[1]:
            call screen cave_finds(cave_hazard[1])
            call room_absorb(cave_hazard[1],cave_hazard[1],"cave")
        if isinstance(cave_hazard, tuple) and cave_hazard[0] == "chest":
            $ room_found = dict(cave_hazard[1]["items"])
            if cave_hazard[1]["gold"]:
                $ room_found["gold"] = cave_hazard[1]["gold"]
            call room_open(room_found)
            $ room_received = starter_cave_claim_chest(cave_target)
            call room_absorb(room_found,room_received,"chest")
            call nyra_react_to_find(nyra_find_reaction(room_received)) from cave_find_reaction
            $ room_received = room_found = None
        elif cave_hazard == "trap":
            $ action_cue("trap_fire")
            window auto
            $ cave_trap_kind = starter_cave_findings[cave_target].get("trap_kind")
            if cave_trap_kind == "rope":
                show nyra trapped
                nyra "Верёвки затянулись! И как я теперь до ножа дотянусь?" id starter_cave_rope_trap_nyra
            elif cave_trap_kind == "potion":
                show nyra love_potion
                nyra "Это точно не лечебное зелье… От розового дыма даже щёки горят." id starter_cave_potion_trap_nyra
            else:
                show nyra shocked
                nyra "Ай! В следующий раз сперва проверю, что там спрятано." id starter_cave_plain_trap_nyra
            "Найра теряет 12 HP." id starter_cave_trap_triggered
            if not player["hp"]:
                if dungeon_try_emergency_dash():
                    "[dungeon_dash_message!t]"
                    jump starter_cave_exit
                jump starter_cave_defeat
        elif cave_hazard == "mimic":
            window auto
            "Мимик! Щупальца схватили одного из нас. В первый ход у жертвы останутся только дополнительные действия." id starter_cave_mimic_reveal
            $ cave_target = "cave_mimic"
            jump starter_cave_ambush
    elif cave_action == "bypass":
        if starter_cave_bypass(cave_target):
            window auto
            "Найра становится невидимой и проскальзывает мимо противника." id starter_cave_invisible_pass
    elif cave_action == "fight":
        jump starter_cave_fight
    jump starter_cave_explore

label starter_cave_ambush:
    $ action_cue("ambush")
    window hide None
    show screen dungeon_encounter_glimpse(cave_target)
    pause 1.2
    hide screen dungeon_encounter_glimpse
    $ cave_injured = dungeon_wounded()
    if cave_injured:
        $ cave_warning = renpy.translate_string(_("Засада! Мало здоровья")) + "\n" + "\n".join(cave_injured)
        window auto
        "[cave_warning!q]"
    jump starter_cave_fight

label starter_cave_fight:
    hide screen starter_cave_map
    hide nyra
    window auto
    $ cave_battle_room = starter_cave_current_rooms()[starter_cave_state["room"]]
    call dungeon_combat(cave_target, difficulty=starter_cave_difficulty(), route_risk=cave_battle_room.get("route_risk"), support=() if starter_cave_state.get("ambush") else squad_cave_pack(starter_cave_state["room"], cave_target, starter_cave_difficulty()), background_kind="boss_room" if cave_battle_room.get("boss") else "cave", reward_kind="cave") from starter_cave_after_combat
    if _return == "defeated":
        jump starter_cave_defeat
    if _return == "retreat":
        jump starter_cave_exit
    if starter_cave_state.get("ambush"):
        $ starter_cave_state.pop("ambush")
        jump starter_cave_explore
    if cave_target == "cave_mimic":
        "Мимик побеждён. Найра забирает добычу." id starter_cave_mimic_defeated
        jump starter_cave_explore
    $ starter_cave_win(starter_cave_state["room"])
    if starter_cave_current_rooms()[starter_cave_state["room"]].get("boss"):
        if starter_cave_boss_progress()[1] == 1:
            "Каменный страж рассыпается. Начальная пещера пройдена." id starter_cave_after_combat_dbdce210
        elif starter_cave_state["completed"]:
            "Оба босса побеждены. Начальная пещера пройдена." id starter_cave_both_bosses_defeated
        else:
            "Первый босс побеждён. На другой стороне пещеры остался второй." id starter_cave_first_boss_defeated
    elif cave_target == "cave_bat":
        "Летучая мышь побеждена. Теперь можно осмотреть коридор."
    else:
        "Противник побеждён. Найра может идти дальше." id starter_cave_depth_victory
    jump starter_cave_explore

label starter_cave_exit:
    $ action_cue("return_home")
    $ cave_gold, cave_items = starter_cave_finish()
    hide screen starter_cave_map
    hide screen hud
    call training_show_grounds from starter_cave_exit_grounds
    window auto
    show nyra happy at nyra_outing_jump
    "Добыча из пещеры · золото: [cave_gold], предметы в сумке: [cave_items]."
    if starter_cave_waiting_loot:
        "Часть добычи оставлена у инструктора. За ней можно вернуться, освободив место в сумке."
    call outing_shower_hint
    jump academy_location

label starter_cave_defeat:
    $ starter_cave_finish(defeated=True)
    hide screen starter_cave_map
    hide screen hud
    call training_show_grounds from starter_cave_defeat_grounds
    "Инструктор помогает Найре вернуться на площадку. Содержимое уже полученных сундуков осталось в сумке."
    jump academy_location

label starter_cave_claim_loot:
    window auto
    $ cave_claimed = starter_cave_collect_loot()
    "Предметов получено: [cave_claimed]." id starter_cave_claim_loot_4bc7b4d5
    if starter_cave_waiting_loot:
        "В сумке пока нет места для остальной добычи."
    jump academy_location
