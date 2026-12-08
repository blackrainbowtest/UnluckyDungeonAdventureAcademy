image training_dungeon_bg = day01_background("training_dungeon", "Учебное подземелье")
image training_slime_sprite = day01_sprite("slime", "neutral", "Слизень", renpy.list_files())
image training_beetle_sprite = day01_sprite("cave_beetle", "neutral", "Пещерный жук", renpy.list_files())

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
    "У входа белые стрелки на стенах указывают путь обратно к лестнице."
    menu:
        "У стены блестит влажная ниша."

        "Осмотреть нишу":
            $ training_run["slime"] += training_search_slime
            "Найра собирает слизь со стенок ниши."
        "Пройти мимо":
            pass
        "Вернуться с добычей":
            jump training_dungeon_exit

    show training_slime_sprite at day01_partner_position
    "У прохода в следующую комнату растёкся слизень."
    call training_dungeon_encounter("slime") from training_after_slime
    if _return == "defeated":
        jump training_dungeon_defeat
    if _return == "retreat":
        jump training_dungeon_exit
    hide training_slime_sprite

    show training_beetle_sprite at day01_partner_position
    "В дальней комнате пещерный жук сторожит развилку. За ним видны лестница и низкая боковая дверь."
    call training_dungeon_encounter("beetle") from training_after_beetle
    if _return == "defeated":
        jump training_dungeon_defeat
    if _return == "retreat":
        jump training_dungeon_exit
    hide training_beetle_sprite

label training_dungeon_fork:
    menu:
        "Лестница ведёт на площадку. Чтобы открыть боковой проход, нужна [training_side_cost] ед. энергии."

        "Выйти с добычей":
            jump training_dungeon_exit
        "Открыть боковой проход":
            if not energy_spend(training_side_cost):
                if nyra_energy["locked"]:
                    "Энергия заблокирована до следующего дня."
                else:
                    "Не хватает энергии, чтобы открыть боковой проход."
                jump training_dungeon_fork
            $ training_run["slime"] += training_side_slime
            "За дверью Найра находит ещё немного слизи и возвращается к лестнице."
            jump training_dungeon_exit

label training_dungeon_encounter(enemy_id):
    $ enemy = training_enemies[enemy_id]
    $ stealth_talent = player.get("talents", {}).get("stealth")
    menu:
        "Сразиться":
            $ enemy_hp = enemy["hp"]
            jump training_dungeon_combat
        "Обойти":
            $ change_player_hp(-training_enemy_damage(enemy, bypass=True))
            if not player["hp"]:
                return "defeated"
            "При обходе Найра получает удар, но успевает проскочить дальше."
            return "passed"
        "Пройти мимо слизня тихим шагом" if enemy_id == "slime" and stealth_talent == "silent_step":
            "Найра бесшумно проходит вдоль стены. Слизень её не замечает."
            return "passed"
        "Проскочить мимо жука быстрым рывком" if enemy_id == "beetle" and stealth_talent == "quick_dash":
            "Найра рывком пересекает комнату. Жук не успевает развернуться."
            return "passed"
        "Стать невидимой ([training_invisibility_cost] MP)" if stealth_talent == "invisibility" and player["mp"] >= training_invisibility_cost:
            $ change_player_mp(-training_invisibility_cost)
            "Найра проходит мимо противника под покровом невидимости."
            return "passed"
        "Вернуться с добычей":
            return "retreat"

label training_dungeon_combat:
    $ enemy_name = enemy["name"]
    menu:
        "[enemy_name!t]: [enemy_hp] HP. У Найры [player['hp']] HP и [player['mp']] MP."

        "Ударить":
            $ enemy_hp = max(0, enemy_hp - training_attack_damage(enemy))
        "Применить заклинание ([training_spell_cost] MP)" if player["mp"] >= training_spell_cost:
            $ enemy_hp = max(0, enemy_hp - training_attack_damage(enemy, magic=True))
        "Отступить с добычей":
            return "retreat"

    if not enemy_hp:
        $ training_win(enemy)
        $ record_monster_victory(enemy_id)
        $ encyclopedia_learn(enemy_id, "basic")
        "[enemy_name!t] побеждён. Найра забирает добычу."
        return "passed"
    $ retaliation = training_enemy_damage(enemy)
    $ change_player_hp(-retaliation)
    if not player["hp"]:
        return "defeated"
    "Противник наносит [retaliation] урона."
    jump training_dungeon_combat

label training_dungeon_exit:
    $ outing_gold, outing_slime, outing_waiting = training_finish()
    hide screen hud
    call training_show_grounds from training_exit_grounds
    "Добыча вылазки — золото: [outing_gold], слизь в сумке: [outing_slime]."
    if outing_waiting:
        "У инструктора осталось слизи: [outing_waiting] шт. Её можно забрать, когда в сумке появится место."
    jump academy_location

label training_dungeon_defeat:
    $ training_finish(defeated=True)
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
