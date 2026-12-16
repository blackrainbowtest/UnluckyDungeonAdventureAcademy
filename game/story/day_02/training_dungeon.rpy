image training_dungeon_bg = day01_background("training_dungeon", "Учебное подземелье")
image training_slime_sprite = day01_sprite("slime", "neutral", "Слизень", renpy.list_files(), fallback=dungeon_enemy_placeholder())
image training_beetle_sprite = day01_sprite("cave_beetle", "neutral", "Пещерный жук", renpy.list_files(), mirror=False, fallback=dungeon_enemy_placeholder())
image dungeon_nyra = day01_sprite("nyra", "combat", "Найра", renpy.list_files(), mirror=False)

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
    call dungeon_combat(enemy_id, starting_hp=enemy_hp, background_kind="stone_dungeon") from training_after_combat
    if _return != "victory":
        return _return
    $ training_win(enemy_id)
    $ enemy_name = training_enemies[enemy_id]["name"]
    "[enemy_name!t] побеждён. Найра забирает добычу."
    return "passed"

label dungeon_combat(monster_id, starting_hp=None, difficulty=1, route_risk=None, support=(), background_kind=None):
    $ squad_battle_rewards = ()
    $ combat_pickpockets = ()
    call dungeon_squad_combat(monster_id, starting_hp, difficulty, route_risk, support, background_kind) from dungeon_after_squad_combat
    return _return

# Statement anchors for saves paused in either version of the original duel UI.
label dungeon_combat_round:
    call screen dungeon_battle_controls(monster_id, combat_feedback)
label dungeon_legacy_action_return:
    $ combat_action = _return
    if combat_action in ("attack", "magic", "abilities"):
        call screen dungeon_battle_controls(monster_id, combat_feedback, mode=combat_action)
        $ combat_action = _return
    if combat_attack_target == "arm":
        call screen dungeon_battle_controls(monster_id, combat_feedback, mode="target")
label dungeon_legacy_target_return:
    $ combat_attack_target = _return
    jump dungeon_restore_legacy_combat

label dungeon_combat_enemy_turn:
label dungeon_combat_defeat:
    jump dungeon_restore_legacy_combat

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
