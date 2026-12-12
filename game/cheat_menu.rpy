init python:
    def cheat_complete_registration():
        name = player["name"].strip()
        player["name"] = name if name and valid_nyra_name(name) else renpy.translate_string(_("Найра"))
        day01_register_at_academy()
        day01_add_momo_contact()
        player["room_access"] = True

    def cheat_unlock_locations():
        global training_permit
        day01_register_at_academy()
        player["room_access"] = True
        unlocked = world_state["unlocked_locations"]
        unlocked.extend(location_id for location_id in location_database if location_id not in unlocked)
        training_permit = True

    def cheat_restore_vitals():
        change_player_hp(player.get("max_hp", player_start_max_hp))
        change_player_mp(player.get("max_mp", player_start_max_mp))

    def cheat_restore_energy():
        energy_reset_day()
        energy_restore(energy_capacity)

    def cheat_change_gold(amount):
        inventory["gold"] = max(0, inventory["gold"] + amount)

    def cheat_change_xp(amount):
        if amount > 0:
            _, points = gain_player_exp(amount)
            notify_player_level(points)
            return

        current_level = player.get("level", 1)
        new_level = current_level
        new_xp = max(0, player.get("exp", 0) + amount)
        while new_level > 1 and new_xp < player_exp_for_level(new_level):
            new_level -= 1

        lost_points = (current_level - new_level) * player_level_stat_points
        # Reclaim invested points only when the unspent balance cannot cover the lost levels.
        for stat in reversed(player["stats"]):
            if player["free_points"] >= lost_points:
                break
            while player["free_points"] < lost_points and player["stats"][stat] > 5:
                change_nyra_stat(stat, -1)

        player["free_points"] = max(0, player["free_points"] - lost_points)
        player["exp"] = new_xp
        player["level"] = new_level

    def cheat_apply(action, *args):
        action(*args)
        renpy.retain_after_load()

    config.overlay_screens.append("academy_cheat_hotkey")

label cheat_skip_prologue:
label cheat_skip_to_free_roam:
    if not day_01_completed:
        $ cheat_complete_registration()
        $ day_01_completed = True
        $ calendar_sleep_until(2, 1)

    $ day_02_give_breakfast_ingredients(1)
    $ day_02_breakfast_cooked = True
    $ day_02_breakfast_slots = (None,) * len(day_02_breakfast_slots)
    $ training_navigation_taught = True
    $ dungeon_combat_taught = True
    $ calendar_set_hour(academy_lesson_hours[0][0])
    $ world_state["current_location"] = "academy_hall"
    hide screen hud
    jump academy_location

label cheat_next_day:
    call academy_time_skip(calendar_sleep_next_day) from cheat_after_next_day
    jump academy_location

screen academy_cheat_hotkey():
    zorder 300
    if not main_menu and not _menu:
        key "K_HOME" action ToggleScreen("academy_cheat_menu")

screen academy_cheat_menu():
    modal True
    zorder 301

    default amount = "100"
    $ touch = renpy.variant("touch")
    $ amount_value = ScreenVariableInputValue("amount")
    $ quantity = int(amount or "0")
    $ close_cheats = Hide("academy_cheat_menu")
    $ energy = nyra_energy["regular"] + nyra_energy["bonus"]
    $ level, xp = player.get("level", 1), player.get("exp", 0)
    $ max_hp, max_mp = player.get("max_hp", player_start_max_hp), player.get("max_mp", player_start_max_mp)
    $ locations_open = sum(academy_location_available(location) for location in location_database)
    $ locations_total = len(location_database)
    $ hud_story_mode = renpy.get_screen_variable("story_mode", "hud") if renpy.get_screen("hud") else None
    $ can_skip_breakfast = hud_story_mode and academy_first_school_day() and game_calendar["hour"] < academy_lesson_hours[0][0]
    $ in_expedition = training_run is not None or starter_cave_run is not None
    $ can_skip_day = day_01_completed and hud_story_mode is False and not in_expedition
    $ hour = game_calendar["hour"]
    $ clock = "{:02d}:00".format(hour)
    $ first_day = game_calendar["day"] == 1 and game_calendar["month"] == 1
    # A date change resets daily dungeon progress, including the current cave room.
    $ can_rewind = hour > 0 or (not first_day and not in_expedition)
    $ can_advance = hour < 23 or not in_expedition

    add "gui/overlay/confirm.png"

    fixed:
        align (0.5, 0.5)
        xysize ((1740, 1220) if touch else (1450, 1080))
        add Frame(inventory_art + "inventory_panel.png", 85, 85)

        text _("Чит-меню") xalign 0.5 ypos 42 size (64 if touch else 56) color "#FFF1C1"

        textbutton "×":
            id "cheat_close"
            style "inventory_action_button"
            xalign 1.0
            xoffset -60
            ypos 32
            xysize ((100, 100) if touch else (82, 82))
            text_size 52
            alt _("Закрыть")
            action close_cheats

        viewport:
            xalign 0.5
            ypos 150
            xysize ((1560, 985) if touch else (1280, 850))
            mousewheel True
            draggable True

            vbox:
                xfill True
                spacing 20

                text _("Золото: [inventory['gold']]   ·   Уровень: [level]   ·   Опыт: [xp] XP"):
                    size (43 if touch else 35)
                    color "#FFF1C1"
                text _("HP: [player['hp']]/[max_hp]   ·   MP: [player['mp']]/[max_mp]   ·   Энергия: [energy]/[energy_capacity]"):
                    size (40 if touch else 33)
                    color "#E9B2FF"

                hbox:
                    spacing 16
                    text _("Время: [clock]") yalign 0.5 size (40 if touch else 33) color "#FFF1C1"
                    use academy_cheat_button("cheat_hour_back", _("На час назад"),
                        Function(cheat_apply, calendar_rewind_hour), enabled=can_rewind, touch=touch)
                    use academy_cheat_button("cheat_hour_forward", _("На час вперёд"),
                        Function(cheat_apply, calendar_advance_hour), enabled=can_advance, touch=touch)

                hbox:
                    spacing 18
                    text _("Количество") yalign 0.5 size (40 if touch else 34) color "#FFF1C1"
                    button:
                        id "cheat_amount"
                        ysize (92 if touch else 74)
                        xsize 280
                        padding (18, 10)
                        background Solid("#211228")
                        action amount_value.Enable()
                        input:
                            id "cheat_amount_input"
                            align (0.5, 0.5)
                            size (47 if touch else 38)
                            color "#FFF1C1"
                            value amount_value
                            allow "0123456789"
                            length 6
                            copypaste True

                hbox:
                    spacing 16
                    use academy_cheat_button("cheat_add_gold", _("Дать золото"), Function(cheat_apply, cheat_change_gold, quantity), enabled=quantity > 0, touch=touch)
                    use academy_cheat_button("cheat_remove_gold", _("Забрать золото"), Function(cheat_apply, cheat_change_gold, -quantity), enabled=quantity > 0 and inventory["gold"] > 0, touch=touch)
                    use academy_cheat_button("cheat_add_xp", _("Дать XP"), Function(cheat_apply, cheat_change_xp, quantity), enabled=quantity > 0, touch=touch)
                    use academy_cheat_button("cheat_remove_xp", _("Забрать XP"), Function(cheat_apply, cheat_change_xp, -quantity), enabled=quantity > 0 and xp > 0, touch=touch)

                hbox:
                    spacing 16
                    use academy_cheat_button("cheat_restore_vitals", _("Восстановить HP и MP"), Function(cheat_apply, cheat_restore_vitals), touch=touch)
                    use academy_cheat_button("cheat_restore_energy", _("Восстановить энергию"), Function(cheat_apply, cheat_restore_energy), touch=touch)

                add Solid("#684565") xysize ((1560 if touch else 1280), 2)

                text _("Открыто локаций: [locations_open]/[locations_total]") size (40 if touch else 33) color "#E9B2FF"
                use academy_cheat_button("cheat_unlock_locations", _("Открыть все локации"), Function(cheat_apply, cheat_unlock_locations), touch=touch)

                if not day_01_completed:
                    use academy_cheat_button("cheat_skip_prologue", _("Пропустить пролог и обучение"), [close_cheats, Jump("cheat_skip_prologue")], touch=touch)
                elif can_skip_breakfast:
                    use academy_cheat_button("cheat_free_roam", _("Пропустить обучение"), [close_cheats, Jump("cheat_skip_to_free_roam")], touch=touch)
                elif can_skip_day:
                    use academy_cheat_button("cheat_next_day", _("Перейти к следующему дню"), [close_cheats, Jump("cheat_next_day")], touch=touch)

    key "K_HOME" action close_cheats
    key "game_menu" action close_cheats

screen academy_cheat_button(button_id, title, cheat_action, enabled=True, touch=False):
    textbutton renpy.translate_string(title):
        id button_id
        style "inventory_action_button"
        yminimum (100 if touch else 80)
        text_size (38 if touch else 32)
        action cheat_action
        sensitive enabled
