image starter_cave_nyra = day01_sprite("nyra", "holding_map", "Найра", renpy.list_files())
define starter_cave_nyra_trap_art = "images/characters/nyra/sprites/Special/nyra_trapped.webp"
image starter_cave_nyra trapped = (
    day01_sprite("nyra", "trapped", "Найра", (starter_cave_nyra_trap_art,))
    if renpy.loadable(starter_cave_nyra_trap_art) else "day01_nyra_sprite shocked"
)
define starter_cave_nyra_potion_trap_art = "images/characters/nyra/sprites/Special/nyra_love_potion.webp"
image starter_cave_nyra potion_trap = (
    day01_sprite("nyra", "love_potion", "Найра", (starter_cave_nyra_potion_trap_art,))
    if renpy.loadable(starter_cave_nyra_potion_trap_art) else "day01_nyra_sprite shocked"
)
image starter_cave_nyra startled = "day01_nyra_sprite shocked"
image starter_cave_bat = day01_sprite("cave_bat", "neutral", "Пещерная летучая мышь", renpy.list_files(), fallback=dungeon_enemy_placeholder())
image starter_cave_guardian = day01_sprite("stone_guardian", "neutral", "Каменный страж", renpy.list_files(), fallback=dungeon_enemy_placeholder())
image starter_cave_guardian neutral = "starter_cave_guardian"
image starter_cave_guardian arm_broken = day01_sprite("stone_guardian", "arm_broken", "Каменный страж", renpy.list_files(), fallback=dungeon_enemy_placeholder())
image starter_cave_guardian heavy_attack = day01_sprite("stone_guardian", "heavy_attack", "Каменный страж", renpy.list_files())
image starter_cave_mimic = day01_sprite("cave_mimic", "neutral", "Мимик", renpy.list_files(), fallback=dungeon_enemy_placeholder())

define stone_guardian_heavy_attack_available = renpy.loadable(
    "images/characters/stone_guardian/sprites/stone_guardian_heavy_attack.png"
)

define cave_bat_sprite_dir = "images/characters/cave_bat/sprites/"
define cave_bat_idle_available = all(renpy.loadable(cave_bat_sprite_dir + "cave_bat_" + pose + ".webp")
                                    for pose in ("wings_up", "neutral", "wings_down"))

image starter_cave_bat_wings_up = day01_sprite("cave_bat", "wings_up", "Пещерная летучая мышь", renpy.list_files())
# Align the downstroke with the neutral pose before applying battle scale and mirroring.
image starter_cave_bat_wings_down = Transform(
    Composite((1330, 1330), (0, 48), cave_bat_sprite_dir + "cave_bat_wings_down.webp"),
    xysize=(960, 1020), fit="contain", yalign=1.0, xzoom=-1.0,
) if cave_bat_idle_available else "starter_cave_bat"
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

image starter_cave_bat flying = "starter_cave_bat_idle" if cave_bat_idle_available else "starter_cave_bat"

label starter_cave_entry:
    window auto
    if not training_permit:
        "Сначала нужно получить допуск у инструктора."
        jump academy_location
    if game_calendar["time_of_day"] not in ("day", "evening"):
        "Начальная пещера открыта днём и вечером."
        jump academy_location

    $ cave_level = player.get("level", 1)
    $ cave_normal_rooms = starter_cave_room_count(1, cave_level)
    $ cave_hard_rooms = starter_cave_room_count(2, cave_level)
    $ cave_dangerous_rooms = starter_cave_room_count(3, cave_level)
    menu:
        "Вход в Начальную пещеру стоит [starter_cave_entry_cost] ед. энергии."

        "Обычная · [cave_normal_rooms] комн.":
            $ cave_difficulty = 1
        "Средняя · [cave_hard_rooms] комн." if guild_cave_difficulty_allowed(2):
            $ cave_difficulty = 2
        "Средняя · требуется ранг D" if not guild_cave_difficulty_allowed(2):
            "Лириэль открывает этот маршрут с рангом D."
            jump starter_cave_entry
        "Сложная · [cave_dangerous_rooms] комн." if guild_cave_difficulty_allowed(3):
            $ cave_difficulty = 3
        "Сложная · требуется ранг C" if not guild_cave_difficulty_allowed(3):
            "Лириэль открывает этот маршрут с рангом C."
            jump starter_cave_entry
        "Остаться на площадке":
            jump academy_location

    if not starter_cave_enter(cave_difficulty):
        if nyra_energy["locked"]:
            "Энергия заблокирована до следующего дня."
        else:
            "Для входа не хватает энергии."
        jump academy_location

    show screen hud(story_mode=True, location_title=_("Начальная пещера"))

label starter_cave_explore:
    scene expression starter_cave_backdrop(starter_cave_state["room"])
    show starter_cave_nyra at nyra_courtyard_position
    show screen starter_cave_map
    window hide
    call screen starter_cave_actions
    $ cave_action, cave_target = _return

    if cave_action == "flee":
        jump starter_cave_exit
    if cave_action == "move":
        $ starter_cave_move(cave_target)
    elif cave_action == "inspect":
        $ cave_description = starter_cave_discover(cave_target)
        show screen starter_cave_actions(interactive=False)
        window auto
        "[cave_description!t]"
        hide screen starter_cave_actions
    elif cave_action in ("harvest", "unlock_key", "lockpick"):
        if starter_cave_noticed_trap(cave_target):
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
        if cave_action == "lockpick":
            $ cave_finding = starter_cave_findings[cave_target]
            call start_lockpicking(cave_target, cave_finding["lock"]["rarity"], cave_finding["name"], starter_cave_state["locks"]) from starter_cave_after_lockpicking
            if not _return:
                jump starter_cave_explore
        $ cave_hazard = starter_cave_harvest(cave_target)
        if cave_hazard == "trap":
            window auto
            $ cave_trap_kind = starter_cave_findings[cave_target].get("trap_kind")
            if cave_trap_kind == "rope":
                show starter_cave_nyra trapped
                nyra "Верёвки затянулись! И как я теперь до ножа дотянусь?" id starter_cave_rope_trap_nyra
            elif cave_trap_kind == "potion":
                show starter_cave_nyra potion_trap
                nyra "Это точно не лечебное зелье… От розового дыма даже щёки горят." id starter_cave_potion_trap_nyra
            else:
                show starter_cave_nyra startled
                nyra "Ай! В следующий раз сперва проверю, что там спрятано." id starter_cave_plain_trap_nyra
            "Найра теряет 12 HP." id starter_cave_trap_triggered
            if not player["hp"]:
                if dungeon_try_emergency_dash():
                    "[dungeon_dash_message!t]"
                    jump starter_cave_exit
                jump starter_cave_defeat
        elif cave_hazard == "mimic":
            window auto
            "Сундук раскрывает пасть. Это мимик!" id starter_cave_mimic_reveal
            $ cave_target = "cave_mimic"
            jump starter_cave_fight
    elif cave_action == "bypass":
        if starter_cave_bypass(cave_target):
            window auto
            "Найра становится невидимой и проскальзывает мимо противника." id starter_cave_invisible_pass
    elif cave_action == "fight":
        jump starter_cave_fight
    jump starter_cave_explore

label starter_cave_fight:
    hide screen starter_cave_map
    hide starter_cave_nyra
    window auto
    $ cave_battle_room = starter_cave_current_rooms()[starter_cave_state["room"]]
    call dungeon_combat(cave_target, difficulty=starter_cave_difficulty(), route_risk=cave_battle_room.get("route_risk"), support=squad_cave_pack(starter_cave_state["room"], cave_target, starter_cave_difficulty()), background_kind="boss_room" if cave_battle_room.get("boss") else "cave") from starter_cave_after_combat
    if _return == "defeated":
        jump starter_cave_defeat
    if _return == "retreat":
        jump starter_cave_exit
    if cave_target == "cave_mimic":
        $ starter_cave_award_enemy(cave_target)
        "Мимик побеждён. Найра забирает добычу." id starter_cave_mimic_defeated
        jump starter_cave_explore
    $ starter_cave_win(starter_cave_state["room"])
    python:
        for support_enemy in squad_battle_rewards:
            starter_cave_award_enemy(support_enemy)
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
    $ cave_gold, cave_items = starter_cave_finish()
    hide screen starter_cave_map
    hide screen hud
    call training_show_grounds from starter_cave_exit_grounds
    window auto
    "Добыча из пещеры · золото: [cave_gold], предметы в сумке: [cave_items]."
    if starter_cave_waiting_loot:
        "Часть добычи оставлена у инструктора. За ней можно вернуться, освободив место в сумке."
    jump academy_location

label starter_cave_defeat:
    $ starter_cave_finish(defeated=True)
    hide screen starter_cave_map
    hide screen hud
    call training_show_grounds from starter_cave_defeat_grounds
    "Инструктор помогает Найре вернуться на площадку. Добыча этой вылазки потеряна."
    jump academy_location

label starter_cave_claim_loot:
    window auto
    $ cave_claimed = starter_cave_collect_loot()
    "Предметов получено: [cave_claimed]." id starter_cave_claim_loot_4bc7b4d5
    if starter_cave_waiting_loot:
        "В сумке пока нет места для остальной добычи."
    jump academy_location
