image training_dungeon_bg = day01_background("training_dungeon", "Учебное подземелье")
image training_slime_sprite = day01_sprite("slime", "neutral", "Слизень", renpy.list_files(), fallback=dungeon_enemy_placeholder())
image training_beetle_sprite = day01_sprite("cave_beetle", "neutral", "Пещерный жук", renpy.list_files(), mirror=False, fallback=dungeon_enemy_placeholder())
image dungeon_nyra = day01_sprite("nyra", "combat", "Найра", renpy.list_files(), mirror=False)

transform dungeon_nyra_position:
    xcenter combat_nyra_xcenter
    yalign 1.0
    yoffset -242
    zoom 0.80

transform dungeon_enemy_position:
    xcenter combat_enemy_xcenter
    yalign 1.0
    yoffset -242
    zoom 0.82

transform dungeon_nyra_hit:
    dungeon_nyra_position
    sprite_hit_motion

transform dungeon_enemy_hit:
    dungeon_enemy_position
    sprite_hit_motion

transform dungeon_enemy_departure:
    dungeon_enemy_position
    easeout 0.30 xoffset 135 alpha 0.0

default combat_turn = None
default combat_mp = 0
default combat_enemy = None
# Existing saves can resume during a guardian fight with no arm state yet.
default combat_arm_hp = starter_cave_enemies["stone_guardian"]["arm_hp"]
default combat_attack_target = None
default combat_feedback = ()
default training_navigation_taught = False
default dungeon_combat_taught = False

define dungeon_enemy_sprite_tags = {
    "slime": "training_slime_sprite",
    "beetle": "training_beetle_sprite",
    "cave_bat": "starter_cave_bat",
    "stone_guardian": "starter_cave_guardian",
    "cave_mimic": "starter_cave_mimic",
}

define training_dungeon_rooms = {
    "entrance": {
        "name": _("Вход"), "map_pos": (76, 536),
        "links": {"forward": "slime_hall"}, "background": "plain_forward", "exit": True,
    },
    "slime_hall": {
        "name": _("Зал слизня"), "map_pos": (76, 336),
        "links": {"forward": "fork", "back": "entrance"},
        "background": "plain_forward", "enemy": "slime", "blocked": "forward",
    },
    "fork": {
        "name": _("Развилка"), "map_pos": (76, 136),
        "links": {"right": "side_room", "back": "slime_hall"},
        "background": "plain_right", "enemy": "beetle", "blocked": "right", "exit": True,
    },
    "side_room": {
        "name": _("Боковая комната"), "map_pos": (202, 136),
        "links": {"left": "fork"}, "background": "plain_left",
    },
}

init python:
    def training_room_enemy(room_id):
        if room_id in training_run.get("resolved", ()):
            return None
        return training_dungeon_rooms[room_id].get("enemy")

    def training_room_blocker(room_id):
        return None if room_id in training_run.get("bypassed", ()) else training_room_enemy(room_id)

    def training_record_encounter(room_id, outcome):
        training_prepare_map(room_id)
        key = "bypassed" if outcome == "bypassed" else "resolved"
        training_run[key] = training_run.get(key, ()) + (room_id,)

    def training_prepare_map(room_id):
        if "room" not in training_run:
            # An older save can resume at a return point of the linear route.
            resolved = ("slime_hall",) if room_id == "fork" else ()
            training_run.update(room=room_id, resolved=resolved, niche_checked=(room_id != "entrance"),
                                side_open=False, side_collected=False)

label training_dungeon_entry:
    window auto
    if not training_permit:
        "Сначала нужно получить допуск у инструктора."
        jump academy_location
    if game_calendar["time_of_day"] not in ("day", "evening"):
        "Учебное подземелье открыто днём и вечером."
        jump academy_location
    menu:
        "Вход в учебное подземелье стоит [training_entry_cost] ед. энергии."

        "Войти":
            if not training_enter():
                if nyra_energy["locked"]:
                    "Энергия заблокирована до следующего дня."
                else:
                    "Для входа не хватает энергии."
                jump academy_location
        "Остаться на площадке":
            jump academy_location

    show screen hud(story_mode=True, location_title=_("Учебное подземелье"))
    scene training_dungeon_bg
    show day01_nyra_sprite curious at nyra_courtyard_position
    show screen training_dungeon_map
    if not training_navigation_taught:
        "Зелёная точка на карте показывает, где сейчас Найра. Квадраты — комнаты, линии между ними — проходы."
        "Нажми «Вперёд», чтобы войти в зал слизня. «Назад» вернёт к лестнице. На развилке появится путь в боковую комнату."
        "Подойди к слизню кнопкой «К противнику» и выбери «Сразиться». Чтобы выйти с добычей, вернись к лестнице."
        $ training_navigation_taught = True

label training_dungeon_explore:
    $ training_prepare_map("entrance")
    $ training_room = training_dungeon_rooms[training_run["room"]]
    $ training_background = "images/locations/dungeons/{}.png".format(training_room["background"])
    scene expression location_backdrop(training_background, training_room["name"], fallback="images/locations/training_dungeon.png")
    show day01_nyra_sprite curious at nyra_courtyard_position
    show screen training_dungeon_map
    window hide
    call screen training_dungeon_actions
    $ training_action, training_target = _return
    if training_action == "leave":
        jump training_dungeon_exit
    if training_action == "fight":
        if training_target == "slime":
            jump training_dungeon_slime
        jump training_dungeon_beetle
    if training_action == "move":
        if training_target == "side_room" and not training_run["side_open"]:
            if not energy_spend(training_side_cost):
                if nyra_energy["locked"]:
                    $ renpy.notify(_("Энергия заблокирована до следующего дня."))
                else:
                    $ renpy.notify(_("Не хватает энергии, чтобы открыть боковой проход."))
                jump training_dungeon_explore
            $ training_run["side_open"] = True
        $ training_run["room"] = training_target
    elif training_action == "niche":
        $ training_run["niche_checked"] = True
        $ training_run["slime"] += training_search_slime
        window auto
        "Найра собирает слизь со стенок ниши."
    elif training_action == "search_side":
        $ training_run["side_collected"] = True
        $ training_run["slime"] += training_side_slime
        window auto
        "За дверью Найра находит ещё немного слизи. Теперь можно вернуться к развилке."
    jump training_dungeon_explore

label training_dungeon_slime:
    hide screen training_dungeon_map
    show training_slime_sprite at day01_partner_position
    window auto
    "У прохода в следующую комнату растёкся слизень."
    call training_dungeon_encounter("slime") from training_after_slime
    if _return == "defeated":
        jump training_dungeon_defeat
    if _return == "retreat":
        jump training_dungeon_exit
    $ training_record_encounter("slime_hall", _return)
    jump training_dungeon_explore

label training_dungeon_beetle:
    hide screen training_dungeon_map
    show training_beetle_sprite at day01_partner_position
    window auto
    "В дальней комнате пещерный жук сторожит развилку. За ним видны лестница и низкая боковая дверь."
    call training_dungeon_encounter("beetle") from training_after_beetle
    if _return == "defeated":
        jump training_dungeon_defeat
    if _return == "retreat":
        jump training_dungeon_exit
    $ training_record_encounter("fork", _return)

label training_dungeon_fork:
    if "room" not in training_run:
        $ training_prepare_map("fork")
        $ training_run["resolved"] += ("fork",)
    $ training_run["room"] = "fork"
    jump training_dungeon_explore

screen training_dungeon_map():
    $ current_room = training_run.get("room", "entrance")
    use dungeon_room_map(training_dungeon_rooms, current_room, "training", enemy_id=training_room_enemy(current_room))

screen training_dungeon_actions():
    $ room_id = training_run["room"]
    $ room = training_dungeon_rooms[room_id]
    $ enemy_id = training_room_enemy(room_id)
    $ blocker = training_room_blocker(room_id)
    $ panel_width = 710 if renpy.variant("touch") else 630
    $ travel_width = panel_width - 48
    frame:
        xalign 0.98
        yalign 0.43
        xsize panel_width
        padding (24, 22)
        background Solid("#141C25F5")
        vbox:
            spacing 14
            text renpy.translate_string(room["name"]) size 48 color "#FFF1C1" xalign 0.5
            add Solid("#A48F6B") xysize (travel_width, 2)

            for direction, destination in room["links"].items():
                $ title = renpy.translate_string(dungeon_direction_names[direction])
                if destination == "side_room" and not training_run["side_open"]:
                    $ title = renpy.translate_string(_("Направо · {cost} ед. энергии")).format(cost=training_side_cost)
                $ can_move = not (blocker and direction == room.get("blocked"))
                use travel_button("training_move_" + direction, title, Return(("move", destination)),
                                  travel_width, direction=direction, enabled=can_move)

            if room_id == "slime_hall" and not blocker and not training_run["niche_checked"]:
                textbutton _("Осмотреть нишу"):
                    id "training_inspect_niche"
                    style "starter_cave_button"
                    action Return(("niche", None))
            if enemy_id:
                text encyclopedia_name(enemy_id) color "#E9DCEF" size 32
                use travel_button("training_room_encounter", _("К противнику"), Return(("fight", enemy_id)), travel_width)
            if room_id == "side_room" and not training_run["side_collected"]:
                textbutton _("Осмотреться"):
                    id "training_search_side"
                    style "starter_cave_button"
                    action Return(("search_side", None))
            if room.get("exit") and not blocker:
                use travel_button("training_room_exit", _("Выйти с добычей"), Return(("leave", None)),
                                  travel_width, direction="exit")

label training_dungeon_encounter(enemy_id):
    $ stealth_talent = player_talent("stealth")
    $ already_bypassed = training_run.get("room") in training_run.get("bypassed", ())
    menu:
        "Сразиться":
            $ enemy_hp = dungeon_enemy_stats(enemy_id)["hp"]
            jump training_dungeon_combat
        "Обойти":
            $ change_player_hp(-dungeon_enemy_damage(dungeon_enemy_stats(enemy_id), bypass=True))
            $ shake_hit_sprite("day01_nyra_sprite", nyra_courtyard_position)
            if not player["hp"]:
                return "defeated"
            "При обходе Найра получает удар, но успевает проскочить дальше."
            return "passed"
        "Стать невидимой ([training_invisibility_cost] MP)" if stealth_talent == "invisibility" and not already_bypassed and player["mp"] >= training_invisibility_cost:
            $ change_player_mp(-training_invisibility_cost)
            "Найра проходит мимо противника под покровом невидимости."
            return "bypassed"
        "Вернуться с добычей":
            return "retreat"

label training_dungeon_combat:
    call dungeon_combat(enemy_id, starting_hp=enemy_hp) from training_after_combat
    if _return != "victory":
        return _return
    $ training_win(enemy_id)
    $ enemy_name = training_enemies[enemy_id]["name"]
    "[enemy_name!t] побеждён. Найра забирает добычу."
    return "passed"

label dungeon_combat(monster_id, starting_hp=None, difficulty=1, route_risk=None, support=()):
    $ squad_battle_rewards = ()
    $ combat_pickpockets = ()
    if any(squad_members) or support:
        call dungeon_squad_combat(monster_id, starting_hp, difficulty, route_risk, support) from dungeon_after_squad_combat
        return _return
    $ combat_enemy = dungeon_enemy_stats(monster_id, difficulty, route_risk)
    $ combat_hp = combat_enemy["hp"] if starting_hp is None else starting_hp
    $ combat_mp = combat_enemy.get("mp", 0)
    $ combat_arm_hp = combat_enemy.get("arm_hp", 0)
    $ combat_turn = 1
    $ combat_charging = False
    $ combat_feedback = ()
    $ dungeon_combat_start_timeline()
    hide day01_nyra_sprite
    show dungeon_nyra at dungeon_nyra_position
    $ dungeon_show_enemy(monster_id, dungeon_enemy_position)
    show screen combat_enemy_hud(monster_id)
    window auto
    if not dungeon_combat_taught:
        "Очередь вверху показывает, кто ходит следующим. Скорость и выбранная атака влияют на время до следующего хода." id dungeon_combat_f022f939
        "Физические атаки не расходуют ману. Тёмная магия наносит урон, а исцеление восстанавливает здоровье." id dungeon_combat_64bb839c
        "Если здоровье на исходе, можно отступить с добычей. Следи за предупреждениями противника: перед тяжёлым ударом доступна «Защита»." id dungeon_combat_136a09eb
        $ dungeon_combat_taught = True

label dungeon_combat_round:
    if combat_timeline is None:
        $ dungeon_combat_start_timeline()
    if not renpy.showing("dungeon_nyra"):
        hide day01_nyra_sprite
        show dungeon_nyra at dungeon_nyra_position
        $ dungeon_show_enemy(monster_id, dungeon_enemy_position)
    elif monster_id == "stone_guardian" and not combat_arm_hp and not renpy.showing("starter_cave_guardian arm_broken"):
        $ dungeon_show_enemy(monster_id, dungeon_enemy_position)
    if renpy.get_screen("combat_enemy_hud") is None:
        show screen combat_enemy_hud(monster_id)
    window hide None
    if dungeon_next_actor(combat_timeline) == "enemy":
        jump dungeon_combat_enemy_turn
    if combat_buff_turns == 0:
        $ combat_buff = None

    call screen dungeon_battle_controls(monster_id, combat_feedback)
    $ combat_action = _return
    if combat_action in ("attack", "magic", "abilities"):
        call screen dungeon_battle_controls(monster_id, combat_feedback, mode=combat_action)
        $ combat_action = _return
    if combat_action == "back":
        jump dungeon_combat_round
    if combat_action == "retreat":
        hide screen combat_enemy_hud
        hide screen dungeon_enemy_hp_labels onlayer master
        $ combat_timeline = None
        $ equipment_wear(1)
        window auto
        return "retreat"

    $ combat_attack_target = "body"
    if combat_action in combat_physical_attacks and (monster_id == "stone_guardian" or (combat_enemy.get("arm_hp") and combat_arm_hp)):
        call screen dungeon_battle_controls(monster_id, combat_feedback, mode="target")
        if _return == "back":
            jump dungeon_combat_round
        $ combat_attack_target = _return

    $ combat_feedback = ()
    $ combat_healed = 0
    if combat_action in combat_physical_attacks or combat_action == "spell":
        $ damage, combat_critical = dungeon_player_damage(combat_action)
        if damage and combat_passive_selected("nyra") == "pickpocket" and combat_can_pickpocket("enemy_0"):
            if combat_passive_roll("nyra", "pickpocket"):
                $ stolen_gold = combat_pickpocket("enemy_0", combat_enemy["level"], difficulty)
                $ combat_feedback += (dungeon_combat_note(_("Найра добывает {gold} золота ловким ударом."), gold=stolen_gold),)
        if combat_attack_target == "arm":
            $ combat_arm_hp = max(0, combat_arm_hp - damage)
            if not combat_arm_hp:
                if combat_charging:
                    $ combat_charging = False
                    $ combat_staggered = True
                    $ combat_feedback += ((_("Каменная рука ломается. Тяжёлый удар сорван.") if monster_id == "stone_guardian" else _("Часть тела сломана. Тяжёлый удар сорван.")),)
                else:
                    $ combat_feedback += ((_("Каменная рука сломана.") if monster_id == "stone_guardian" else _("Часть тела сломана.")),)
        else:
            $ combat_hp = max(0, combat_hp - damage)
        if damage:
            $ dungeon_show_combat_number(-damage, monster_id)
            if combat_critical:
                $ combat_feedback += (dungeon_combat_note(_("Критический удар: {damage} урона."), damage=damage),)
            else:
                $ combat_feedback += (dungeon_combat_note(_("Найра наносит {damage} урона."), damage=damage),)
            $ dungeon_show_enemy(monster_id, dungeon_enemy_hit)
            $ renpy.pause(0.35)
        else:
            $ combat_feedback += (_("Противник уклоняется от удара."),)
    elif combat_action == "heal":
        $ combat_healed = dungeon_player_heal()
        $ combat_feedback += (dungeon_combat_note(_("Найра восстанавливает {hp} HP."), hp=combat_healed),)
    elif combat_action in ("guard", "evade"):
        $ combat_stance = "guard" if combat_action == "guard" else "dodge"
    elif combat_action == "talent":
        $ combat_buff = player_talent("physical")
        $ combat_used_ability = True
        $ combat_buff_turns = 2
        $ combat_feedback += (_("Навык активен на два следующих хода Найры."),)

    if not combat_hp:
        hide screen combat_enemy_hud
        hide screen dungeon_enemy_hp_labels onlayer master
        $ dungeon_show_enemy(monster_id, dungeon_enemy_departure)
        $ renpy.pause(0.30, hard=True)
        $ renpy.hide(dungeon_enemy_sprite_tag(monster_id))
        $ combat_timeline = None
        $ equipment_wear(1)
        window auto
        return "victory"

    $ dungeon_advance_timeline(combat_timeline, "nyra", combat_action)
    $ combat_regenerated = dungeon_combat_regenerate()
    $ dungeon_show_combat_number(combat_healed + combat_regenerated)
    $ dungeon_tick_player_effects()
    if not player["hp"]:
        jump dungeon_combat_defeat
    if combat_action != "talent" and combat_buff_turns:
        $ combat_buff_turns -= 1
    $ combat_turn += 1
    jump dungeon_combat_round

label dungeon_combat_enemy_turn:
    $ combat_enemy_turns += 1
    $ combat_arm_broken = combat_enemy.get("arm_hp") and not combat_arm_hp
    $ combat_bracing = False
    $ enemy_spell = None if combat_charging else dungeon_enemy_choose_spell()
    if combat_staggered:
        $ combat_staggered = False
    elif enemy_spell:
        $ dungeon_enemy_cast(enemy_spell, monster_id)
        if enemy_spell == "shock":
            show dungeon_nyra at dungeon_nyra_hit
        $ renpy.pause(0.35)
        if not player["hp"]:
            jump dungeon_combat_defeat
    elif not combat_charging and not combat_arm_broken and combat_enemy.get("charged_attack") and combat_enemy_turns % 3 == 2:
        $ combat_charging = True
        $ combat_bracing = True
    else:
        $ dungeon_enemy_regenerate(monster_id)
        $ combat_heavy_pose = monster_id == "stone_guardian" and combat_charging and stone_guardian_heavy_attack_available
        if combat_heavy_pose:
            $ dungeon_show_enemy(monster_id, dungeon_enemy_position, guardian_attack=True)
        $ retaliation = dungeon_enemy_strike(combat_charging)
        if combat_stance == "guard" and retaliation:
            $ combat_feedback += (_("Найра блокирует часть урона."),)
        $ combat_charging = False
        $ combat_stance = None
        if retaliation:
            $ change_player_hp(-retaliation)
            $ dungeon_show_combat_number(-retaliation)
            $ combat_feedback += (dungeon_combat_note(_("Противник наносит {damage} урона."), damage=retaliation),)
            if player["hp"]:
                $ dungeon_apply_enemy_effect()
            show dungeon_nyra at dungeon_nyra_hit
        else:
            $ combat_feedback += (_("Найра уклоняется от удара."),)
        if retaliation or combat_heavy_pose:
            $ renpy.pause(0.35)
        if combat_heavy_pose:
            $ dungeon_show_enemy(monster_id, dungeon_enemy_position)
        if not player["hp"]:
            jump dungeon_combat_defeat
    $ dungeon_advance_timeline(combat_timeline, "enemy", brace=combat_bracing)
    jump dungeon_combat_round

label dungeon_combat_defeat:
    hide screen combat_enemy_hud
    hide screen dungeon_enemy_hp_labels onlayer master
    $ combat_timeline = None
    $ equipment_wear(5)
    window auto
    if dungeon_try_emergency_dash():
        "[dungeon_dash_message!t]"
        return "retreat"
    return "defeated"

label training_dungeon_exit:
    $ outing_gold, outing_slime, outing_waiting = training_finish()
    hide screen training_dungeon_map
    hide screen hud
    call training_show_grounds from training_exit_grounds
    "Добыча вылазки — золото: [outing_gold], слизь в сумке: [outing_slime]."
    if outing_waiting:
        "У инструктора осталось слизи: [outing_waiting] шт. Её можно забрать, когда в сумке появится место."
    jump academy_location

label training_dungeon_defeat:
    $ training_finish(defeated=True)
    hide screen training_dungeon_map
    hide screen hud
    call training_show_grounds from training_defeat_grounds
    "Инструктор помогает Найре вернуться на площадку. Добыча этой вылазки потеряна."
    jump academy_location

label training_show_grounds:
    $ exit_scene_sprites()
    scene expression day01_background("training_grounds", "Тренировочная площадка")
    return

label training_claim_loot:
    window auto
    $ claimed_slime = training_collect_waiting()
    "Получено слизи: [claimed_slime] шт. Осталось у инструктора: [training_waiting_slime] шт."
    if training_waiting_slime:
        "Освободи место в сумке и возвращайся за остальной добычей."
    jump academy_location
