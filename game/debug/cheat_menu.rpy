init python:
    def cheat_complete_registration():
        name = player["name"].strip()
        player["name"] = name if name and valid_nyra_name(name) else renpy.translate_string(character_registry["nyra"]["name"])
        day01_register_at_academy()
        add_momo_contact()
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
        achievement_observe_gold()
        inventory["gold"] = max(0, inventory["gold"] + amount)
        achievement_observe_gold()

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
        floors = role_stats(player["role"],current_level)
        for stat in reversed(player["stats"]):
            if player["free_points"] >= lost_points:
                break
            while player["free_points"] < lost_points and player["stats"][stat] > floors[stat]:
                change_nyra_stat(stat, -1)

        player["free_points"] = max(0, player["free_points"] - lost_points)
        player["exp"] = new_xp
        player["level"] = new_level
        if new_level<current_level:
            advance_nyra(current_level,new_level)
            player["hp"] = max(1,player["hp"])
            for passive in combat_passives["nyra"]:
                refund = min(character_skill_ranks.get(passive,0),max(0,-character_skill_points["nyra"]))
                if refund:
                    character_skill_ranks[passive] -= refund
                    character_skill_points["nyra"] += refund

    def cheat_apply(action, *args):
        action(*args)
        renpy.retain_after_load()

    def cheat_item_matches(query, category="all"):
        query = query.strip().casefold().replace("ё", "е")
        matches = []
        for item_id, item in item_database.items():
            if category != "all" and inventory_category(item_id) != category:
                continue
            name = renpy.translate_string(item["name"])
            terms = (item_id, item["name"], name)
            if any(query in term.casefold().replace("ё", "е") for term in terms):
                matches.append((item_id, name))
        return sorted(matches, key=lambda entry: (entry[1].casefold(), entry[0]))

    def cheat_grant_item(item_id, quantity, overrides=None):
        first = equipment_serial + 1
        if inventory_add(item_id, quantity, allow_overflow=True):
            if overrides and item_id in nyra_equipment_items:
                for serial in range(first,equipment_serial+1):
                    data = gear_instances[serial]
                    for key,value in overrides.items():
                        if value:
                            data["negative_stats"].pop(key,None)
                            data["stats"][key] = value
            renpy.retain_after_load()
            notification = renpy.translate_string(_("Добавлено: {item} ×{quantity}."))
            renpy.notify(notification.format(item=renpy.translate_string(item_database[item_id]["name"]), quantity=quantity))

    def cheat_unlock_contacts():
        add_momo_contact()
        for npc_id in character_profiles:
            initial = 15 if npc_id == "aurelia" else forge_initial_friendship() if npc_id == "ironclad" else character_friendship(npc_id)
            player_contacts.setdefault(npc_id, {}).setdefault("friendship", initial)
            nyra_meet_character(npc_id)
        renpy.notify(_("Все доступные контакты открыты."))

    def cheat_raise_contacts():
        global momo_bond_earned
        for npc_id in character_profiles:
            if not nyra_character_has_met(npc_id):
                continue
            current = min(100, character_friendship(npc_id) + 10)
            player_contacts.setdefault(npc_id, {})["friendship"] = current
            if npc_id == "momo" and current == 100:
                momo_bond_earned = True
        renpy.notify(_("Отношения с открытыми контактами повышены."))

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
        if renpy.variant("touch") and exploration_ui_active() and not renpy.get_screen("academy_cheat_menu"):
            textbutton _("Чит-меню"):
                id "cheat_touch_open"
                align (0.0, 1.0)
                offset (24, -20)
                xysize (250, 96)
                style "inventory_action_button"
                text_size 37
                action Show("academy_cheat_menu")

screen academy_cheat_menu():
    modal True
    zorder 301

    default amount = "100"
    default items_page = False
    default item_search = ""
    default item_amount = "1"
    default selected_item = None
    default item_scroll = ui.adjustment()
    $ touch = renpy.variant("touch")
    $ amount_value = ScreenVariableInputValue("amount", default=False)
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
        add Frame(inventory_art + "inventory_panel.webp", 85, 85)

        text _("Чит-меню") xalign 0.5 ypos 42 size (64 if touch else 56) color "#FFF1C1"

        textbutton (_("Назад") if items_page else _("Предметы")):
            id "cheat_items_page"
            pos (60, 32)
            style "inventory_action_button"
            yminimum (100 if touch else 82)
            text_size (38 if touch else 32)
            action SetScreenVariable("items_page", not items_page)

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

        if items_page:
            use academy_cheat_item_catalog(item_search, item_amount, selected_item, item_scroll, touch)
        else:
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

                    $ open_contacts = [npc_id for npc_id in character_profiles if nyra_character_has_met(npc_id)]
                    hbox:
                        spacing 16
                        use academy_cheat_button("cheat_unlock_contacts", _("Открыть все контакты"), Function(cheat_apply, cheat_unlock_contacts), touch=touch)
                        use academy_cheat_button("cheat_raise_contacts", _("Всем контактам +10%"), Function(cheat_apply, cheat_raise_contacts),
                            enabled=any(character_friendship(npc_id) < 100 for npc_id in open_contacts), touch=touch)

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
    key "game_menu" action (SetScreenVariable("items_page", False) if items_page else close_cheats)

screen academy_cheat_item_catalog(query, amount, selected_item, scroll, touch):
    $ query_input = ScreenVariableInputValue("item_search", default=False)
    $ amount_input = ScreenVariableInputValue("item_amount", default=False)
    default category = "all"
    default overrides = {}
    $ rows = cheat_item_matches(query,category)
    $ quantity = int(amount or "0")
    $ list_width = 934 if touch else 790
    $ list_height = 840 if touch else 720
    $ detail_width = 550 if touch else 430
    $ heading_size = 35 if touch else 30
    $ row_size = 32 if touch else 27

    vbox:
        pos (82, 148)
        spacing 12
        hbox:
            spacing 6
            for kind,label in (("all",_("Всё")),("resources",_("Вещи")),("equipment",_("Экипировка")),("quest",_("Квесты")),("keys",_("Ключи"))):
                textbutton label:
                    style "inventory_tab_button"
                    text_size (28 if touch else 24)
                    padding (12,6)
                    selected category == kind
                    action [SetLocalVariable("category",kind), SetLocalVariable("overrides",{}), SetScreenVariable("selected_item",None), Function(scroll.change,0)]
        button:
            id "cheat_item_search"
            xysize (list_width, 66)
            padding (16, 8)
            background Solid("#211228")
            action query_input.Enable()
            input:
                id "cheat_item_search_input"
                value query_input
                size row_size
                color "#FFF1C1"
                length 100
                copypaste True

        viewport:
            id "cheat_item_list"
            xysize (list_width, list_height)
            yadjustment scroll
            mousewheel True
            draggable True
            scrollbars "vertical"
            vbox:
                spacing 8
                if not rows:
                    text _("Предметы не найдены.") size row_size color "#E9DCEF"
                for item_id, name in rows:
                    button:
                        id ("cheat_select_item_" + item_id)
                        style "inventory_tab_button"
                        xfill True
                        yminimum (82 if touch else 68)
                        selected (item_id == selected_item)
                        action [SetScreenVariable("selected_item", item_id), SetLocalVariable("overrides",{})]
                        vbox:
                            spacing 3
                            text name style "inventory_tab_button_text" size row_size substitute False
                            text item_id size (23 if touch else 19) color "#CAB5CE" substitute False

    frame:
        pos (list_width + 120, 148)
        xysize (detail_width, list_height + 130)
        padding (22, 20)
        background Solid("#211228")
        vbox:
            spacing 20
            if selected_item:
                use inventory_item_details(selected_item, heading_size, row_size)
                $ in_bag = inventory_count(selected_item)
                text _("В сумке: [in_bag]") id "cheat_item_owned" size row_size color "#E9B2FF"
                hbox:
                    spacing 16
                    text _("Количество") yalign 0.5 size row_size color "#FFF1C1"
                    button:
                        id "cheat_item_amount"
                        xysize (117, 57)
                        padding (12, 8)
                        background Solid("#432746")
                        action amount_input.Enable()
                        input:
                            id "cheat_item_amount_input"
                            value amount_input
                            align (0.5, 0.5)
                            size row_size
                            color "#FFF1C1"
                            allow "0123456789"
                            length 3
                            copypaste True
                if selected_item in nyra_equipment_items:
                    textbutton renpy.translate_string(_("Характеристики · {}")).format(sum(1 for v in overrides.values() if v)):
                        id "cheat_edit_stats"
                        style "inventory_tab_button"
                        text_size row_size
                        action Show("cheat_stats",values=overrides)
                use academy_cheat_button("cheat_grant_item", _("Добавить в сумку"),
                    Function(cheat_grant_item, selected_item, quantity, overrides), enabled=quantity > 0, touch=touch)
            else:
                text _("Выбери предмет из списка.") size heading_size color "#E9DCEF"

screen academy_cheat_button(button_id, title, cheat_action, enabled=True, touch=False):
    textbutton renpy.translate_string(title):
        id button_id
        style "inventory_action_button"
        yminimum (100 if touch else 80)
        text_size (38 if touch else 32)
        action cheat_action
        sensitive enabled

screen cheat_stats(values):
    modal True
    zorder 305
    key "game_menu" action Hide()
    add Solid("#0b0615ce")
    frame:
        align (.5,.5)
        padding (80,74)
        background Frame(inventory_art+"inventory_panel.webp",85,85)
        vbox:
            spacing 12
            text _("Бонусы снаряжения") size 44 color "#ffd990"
            text _("Авто сохраняет случайную характеристику. Выбор действует на всю партию.") size 26 color "#efdafa"
            for stat,title in tuple(nyra_stat_labels)+(("accuracy",_("Точность")),("combat_hp_regen",_("Восстановление HP"))):
                if stat in power_keys:
                    $ n = values.get(stat,0)
                    hbox:
                        spacing 18
                        text title xsize 440 size 32 color "#fff1dc" yalign .5
                        textbutton "−" style "inventory_tab_button" xysize (96,70) sensitive n>0 action SetDict(values,stat,n-1)
                        text ("+{}".format(n) if n else _("Авто")) xsize 140 text_align .5 size 32 color "#96edc0" yalign .5
                        textbutton "+" style "inventory_tab_button" xysize (96,70) sensitive n<power_keys[stat][3] action SetDict(values,stat,n+1)
            hbox:
                spacing 24
                textbutton _("Сбросить") style "modal_action_button" action Function(values.clear)
                textbutton _("Готово") style "modal_primary_button" action Hide()
