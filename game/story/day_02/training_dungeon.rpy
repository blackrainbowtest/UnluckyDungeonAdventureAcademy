image training_dungeon_bg = day01_background("training_dungeon", "Учебное подземелье")
image training_slime_sprite = day01_sprite("slime", "neutral", "Слизень", renpy.list_files(), fallback=dungeon_enemy_placeholder())
image training_beetle_sprite = day01_sprite("cave_beetle", "neutral", "Пещерный жук", renpy.list_files(), mirror=False, fallback=dungeon_enemy_placeholder())
image dungeon_nyra = day01_sprite("nyra", "combat", "Найра", renpy.list_files(), mirror=False)

default training_navigation_taught = False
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
    $ training_background = "images/locations/dungeons/{}.webp".format(training_room["background"])
    scene expression location_backdrop(training_background, training_room["name"], fallback="images/locations/training_dungeon.webp")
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
