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

    def cheat_item_groups(query):
        groups = {}
        for key, name in cheat_item_matches(query):
            category = inventory_category(key)
            rank = item_database[key].get("rarity", "common")
            if rank not in equipment_rarity_labels:
                rank = "common"
            groups.setdefault(category, {}).setdefault(rank, []).append((key, name))
        return groups

    def cheat_grant_item(item_id, quantity, overrides=None, perks=(), tier=0):
        first = equipment_serial + 1
        context = dict(perks=perks, tier=tier) if perks else None
        if inventory_add(item_id, quantity, allow_overflow=True, generation_context=context):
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
        else:
            renpy.notify(_("Выдача не удалась. Проверь доступность предмета и место в сумке."))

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
    hide screen create_nyra_tutorial
    if renpy.get_screen("create_nyra"):
        $ nyra_starting_strength = player["stats"]["atk"] + player["stats"]["vit"]
    if not day_01_completed:
        $ cheat_complete_registration()
        $ day_01_completed = True
        $ calendar_sleep_until(2, 1)

    $ day_02_give_breakfast_ingredients(1)
    $ day_02_breakfast_cooked = True
    $ day_02_breakfast_slots = (None,) * len(day_02_breakfast_slots)
    $ training_navigation_taught = True
    $ dungeon_combat_taught = True
    $ stream_briefed = True
    $ calendar_set_hour(academy_lesson_hours[0][0])
    $ world_state["current_location"] = "academy_hall"
    hide screen hud
    jump academy_location

label cheat_next_day:
    call academy_time_skip(calendar_sleep_next_day) from cheat_after_next_day
    jump academy_location

screen academy_cheat_hotkey():
    zorder 300
    if academy_alpha_cheats and not main_menu and not _menu:
        key "K_HOME" action ToggleScreen("academy_cheat_menu")
    if tester_enabled and not main_menu and not _menu:
        if renpy.variant("touch") and exploration_ui_active() and not renpy.get_screen("academy_cheat_menu"):
            textbutton _("Чит-меню"):
                id "cheat_touch_open"
                align (0.0, 1.0)
                offset (24, -20)
                xysize (250, 96)
                style "modal_button"
                text_size 37
                action Show("academy_cheat_menu")

screen academy_cheat_menu():
    modal True
    zorder 301

    default folded = {"vitals": True, "world": True}
    default item_group = None
    default item_rank = None
    default overrides = {}
    default perk_flags = {}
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
        xysize ((2100, 1300) if touch else (1840, 1200))
        add opaque_panel

        text _("Чит-меню") xalign 0.5 ypos 42 size (64 if touch else 56) color "#FFF1C1"

        textbutton (_("Назад") if items_page else _("Предметы")):
            id "cheat_items_page"
            pos (60, 32)
            style "modal_button"
            yminimum (100 if touch else 82)
            text_size (38 if touch else 32)
            action SetScreenVariable("items_page", not items_page)

        textbutton "×":
            id "cheat_close"
            style "modal_button"
            xalign 1.0
            xoffset -60
            ypos 32
            xysize ((100, 100) if touch else (82, 82))
            text_size 52
            alt _("Закрыть")
            action close_cheats

        if items_page:
            use academy_cheat_item_catalog(item_search, item_amount, selected_item, item_scroll, touch, overrides, perk_flags, item_group, item_rank)
        else:
            viewport:
                xalign 0.5
                ypos 150
                xysize ((1890, 1060) if touch else (1640, 960))
                mousewheel True
                draggable True

                scrollbars "vertical"
                vbox:
                    xfill True
                    spacing 12

                    if not day_01_completed:
                        use academy_cheat_button("cheat_skip_prologue", _("Пропустить пролог и обучение"), [close_cheats, Jump("cheat_skip_prologue")], touch=touch)
                    elif can_skip_breakfast:
                        use academy_cheat_button("cheat_free_roam", _("Пропустить обучение"), [close_cheats, Jump("cheat_skip_to_free_roam")], touch=touch)

                    text _("Золото: [inventory['gold']]   ·   Уровень: [level]   ·   Опыт: [xp] XP"):
                        size (43 if touch else 35)
                        color "#FFF1C1"
                    text _("HP: [player['hp']]/[max_hp]   ·   MP: [player['mp']]/[max_mp]   ·   Энергия: [energy]/[energy_capacity]"):
                        size (40 if touch else 33)
                        color "#E9B2FF"

                    use cheat_fold(_("Время суток"), not folded.get("time"), SetDict(folded, "time", not folded.get("time")), touch)
                    if not folded.get("time"):
                        hbox:
                            spacing 14
                            for period, start in calendar_period_start_hours.items():
                                $ period_title = _("Рассвет") if period == "morning" else calendar_period_names[period]
                                textbutton ("{}  {:02d}:00".format(renpy.translate_string(period_title), start)):
                                    id ("cheat_period_" + period)
                                    style "modal_button"
                                    xysize ((440, 108) if touch else (380, 90))
                                    text_size (38 if touch else 32)
                                    selected game_calendar["time_of_day"] == period
                                    action Function(cheat_apply, calendar_set_period, period)
                        hbox:
                            spacing 16
                            text _("Время: [clock]") yalign 0.5 size (40 if touch else 33) color "#FFF1C1"
                            use academy_cheat_button("cheat_hour_back", _("На час назад"),
                                Function(cheat_apply, calendar_rewind_hour), enabled=can_rewind, touch=touch)
                            use academy_cheat_button("cheat_hour_forward", _("На час вперёд"),
                                Function(cheat_apply, calendar_advance_hour), enabled=can_advance, touch=touch)

                    use cheat_fold(_("Золото и опыт"), not folded.get("money"), SetDict(folded, "money", not folded.get("money")), touch)
                    if not folded.get("money"):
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

                    use cheat_fold(_("Восстановление"), not folded.get("vitals"), SetDict(folded, "vitals", not folded.get("vitals")), touch)
                    if not folded.get("vitals"):
                        hbox:
                            spacing 16
                            use academy_cheat_button("cheat_restore_vitals", _("Восстановить HP и MP"), Function(cheat_apply, cheat_restore_vitals), touch=touch)
                            use academy_cheat_button("cheat_restore_energy", _("Восстановить энергию"), Function(cheat_apply, cheat_restore_energy), touch=touch)

                    use cheat_fold(_("Контакты"), not folded.get("contacts"), SetDict(folded, "contacts", not folded.get("contacts")), touch)
                    if not folded.get("contacts"):
                        $ open_contacts = [npc_id for npc_id in character_profiles if nyra_character_has_met(npc_id)]
                        hbox:
                            spacing 16
                            use academy_cheat_button("cheat_unlock_contacts", _("Открыть все контакты"), Function(cheat_apply, cheat_unlock_contacts), touch=touch)
                            use academy_cheat_button("cheat_raise_contacts", _("Всем контактам +10%"), Function(cheat_apply, cheat_raise_contacts),
                                enabled=any(character_friendship(npc_id) < 100 for npc_id in open_contacts), touch=touch)

                    use cheat_fold(_("Мир и сюжет"), not folded.get("world"), SetDict(folded, "world", not folded.get("world")), touch)
                    if not folded.get("world"):
                        text _("Открыто локаций: [locations_open]/[locations_total]") size (40 if touch else 33) color "#E9B2FF"
                        use academy_cheat_button("cheat_unlock_locations", _("Открыть все локации"), Function(cheat_apply, cheat_unlock_locations), touch=touch)

                        if can_skip_day and not can_skip_breakfast:
                            use academy_cheat_button("cheat_next_day", _("Перейти к следующему дню"), [close_cheats, Jump("cheat_next_day")], touch=touch)

    key "K_HOME" action close_cheats
    key "game_menu" action (SetScreenVariable("items_page", False) if items_page else close_cheats)

screen cheat_fold(title, expanded, toggle, touch, tint="#FFE1A2"):
    button:
        style "modal_button"
        xfill True
        yminimum (98 if touch else 78)
        selected expanded
        action toggle
        has hbox
        spacing 14
        text ("−" if expanded else "+") xsize 60 text_align .5 size (44 if touch else 36) color tint yalign .5
        text title size (37 if touch else 31) bold True color tint yalign .5

screen academy_cheat_item_catalog(query, amount, selected_item, scroll, touch, overrides, perk_flags, item_group, item_rank):
    $ query_input = ScreenVariableInputValue("item_search", default=False)
    $ amount_input = ScreenVariableInputValue("item_amount", default=False)
    $ groups = cheat_item_groups(query)
    $ searching = bool(query.strip())
    $ quantity = int(amount or "0")
    $ list_width = 1020 if touch else 900
    $ list_height = 940 if touch else 850
    $ detail_width = 860 if touch else 720
    $ row_size = 34 if touch else 29
    $ heading_size = 41 if touch else 35

    vbox:
        pos (82, 156)
        spacing 12
        hbox:
            spacing 10
            button:
                id "cheat_item_search"
                xysize (list_width - 110, 92)
                padding (18, 10)
                background modal_surface("#211228", "#976B94", "#432746")
                action [query_input.Enable(), Function(scroll.change, 0)]
                if not query:
                    text _("Поиск по имени или ID") yalign .5 xoffset 15 size row_size color "#A78CAF"
                input:
                    id "cheat_item_search_input"
                    value query_input
                    yalign .5
                    size row_size
                    color "#FFF1C1"
                    length 100
                    copypaste True
            textbutton "×":
                style "modal_button"
                xysize (100, 92)
                alt _("Очистить поиск")
                action [SetScreenVariable("item_search", ""), Function(scroll.change, 0)]
        viewport:
            id "cheat_item_list"
            xysize (list_width, list_height)
            yadjustment scroll
            mousewheel True
            draggable True
            scrollbars "vertical"
            vbox:
                xfill True
                spacing 9
                if not groups:
                    text _("Предметы не найдены.") size row_size color "#E9DCEF"
                for kind, caption in (("equipment", _("Экипировка")), ("resources", _("Вещи")), ("quest", _("Квесты")), ("keys", _("Ключи"))):
                    if kind in groups:
                        $ ranks = groups[kind]
                        $ expanded = item_group == kind
                        if not searching:
                            use cheat_fold("{}  ·  {}".format(renpy.translate_string(caption), sum(map(len, ranks.values()))), expanded,
                                [SetScreenVariable("item_group", None if expanded else kind), SetScreenVariable("item_rank", None)], touch)
                        if searching or expanded:
                            for rank, info in equipment_rarity_labels.items():
                                if rank in ranks:
                                    $ rows = ranks[rank]
                                    $ opened = item_rank == rank
                                    if not searching:
                                        use cheat_fold("{}  ·  {}".format(renpy.translate_string(info[0]), len(rows)), opened,
                                            SetScreenVariable("item_rank", None if opened else rank), touch, info[1])
                                    if searching or opened:
                                        for item_id, name in rows:
                                            button:
                                                id ("cheat_select_item_" + item_id)
                                                style "modal_button"
                                                xfill True
                                                yminimum (112 if touch else 94)
                                                selected item_id == selected_item
                                                action [SetScreenVariable("selected_item", item_id), SetScreenVariable("overrides", {}), SetScreenVariable("perk_flags", {})]
                                                hbox:
                                                    spacing 18
                                                    add Transform(equipment_icon(item_id), xysize=(76,76), fit="contain") yalign .5
                                                    vbox:
                                                        xsize (list_width - 210)
                                                        text name size row_size color info[1] substitute False
                                                        text item_id size (24 if touch else 21) color "#E4CEE8" substitute False

    frame:
        pos (list_width + 118, 156)
        xysize (detail_width, list_height + 104)
        padding (26, 26)
        background modal_surface("#211228", "#976B94", "#432746")
        if selected_item:
            $ options, limit = gear_grant_perks(selected_item)
            $ perks = tuple(k for k in options if perk_flags.get(k))
            $ in_bag = inventory_count(selected_item)
            vbox:
                spacing 14
                viewport:
                    xfill True
                    ysize (list_height - 465)
                    mousewheel True
                    draggable True
                    scrollbars "vertical"
                    vbox:
                        spacing 12
                        use inventory_item_details(selected_item, heading_size, row_size)
                        if perks:
                            text (", ".join(renpy.translate_string(aw_names[k]) for k in perks)) size row_size color "#A4E5CB"
                text _("В сумке: [in_bag]") id "cheat_item_owned" size row_size color "#E9B2FF"
                hbox:
                    spacing 18
                    text _("Количество") yalign .5 size row_size color "#FFF1C1"
                    button:
                        id "cheat_item_amount"
                        style "modal_button"
                        xysize (180, 86)
                        action amount_input.Enable()
                        input:
                            id "cheat_item_amount_input"
                            value amount_input
                            align (.5, .5)
                            size row_size
                            color "#FFF1C1"
                            allow "0123456789"
                            length 3
                            copypaste True
                if selected_item in nyra_equipment_items:
                    textbutton renpy.translate_string(_("Характеристики · {}")).format(sum(1 for v in overrides.values() if v)):
                        id "cheat_edit_stats"
                        style "modal_button"
                        xfill True
                        yminimum 94
                        text_size row_size
                        action Show("cheat_stats", values=overrides)
                    if limit:
                        textbutton renpy.translate_string(_("Перки · {}/{}")).format(len(perks), limit):
                            id "cheat_edit_perks"
                            style "modal_button"
                            xfill True
                            yminimum 94
                            text_size row_size
                            action Show("cheat_perks", flags=perk_flags, options=options, limit=limit)
            textbutton _("Добавить в сумку"):
                id "cheat_grant_item"
                style "modal_primary_button"
                xfill True
                yalign 1.0
                ysize (116 if touch else 96)
                text_size heading_size
                sensitive quantity > 0
                action Function(cheat_grant_item, selected_item, quantity, overrides, perks, perk_flags.get("tier", 0))
        else:
            text _("Выбери предмет из списка.") align (.5, .5) size heading_size color "#E9DCEF"

screen cheat_perks(flags, options, limit):
    modal True
    zorder 305
    key "game_menu" action Hide("cheat_perks")
    key "K_HOME" action Hide("cheat_perks")
    add Solid("#0b0615ce")
    $ count = sum(1 for k in options if flags.get(k))
    frame:
        align (.5, .5)
        xysize (1680, 1240)
        padding (90, 78)
        background opaque_panel
        vbox:
            spacing 16
            text _("Перки экипировки · [count]/[limit]") size 46 color "#FFDA98"
            text _("Выбор действует на всю партию. Без выбора перки генерируются автоматически.") size 30 color "#EBDCF4"
            hbox:
                spacing 12
                for tier, title in enumerate(aw_titles):
                    textbutton renpy.translate_string(title):
                        style "modal_button"
                        xysize (360, 96)
                        text_size 32
                        text_color aw_colors[tier]
                        selected flags.get("tier", 0) == tier
                        action SetDict(flags, "tier", tier)
            viewport:
                xysize (1500, 660)
                mousewheel True
                draggable True
                scrollbars "vertical"
                vbox:
                    spacing 12
                    for passive, caption in ((False, _("Активные")), (True, _("Пассивные"))):
                        $ keys = [k for k in options if (k in power_keys) == passive]
                        if keys:
                            text caption size 33 color "#FFDA98"
                            for start in range(0, len(keys), 3):
                                hbox:
                                    spacing 12
                                    for perk in keys[start:start+3]:
                                        $ picked = flags.get(perk, False)
                                        textbutton (("✓  " if picked else "") + renpy.translate_string(aw_names[perk])):
                                            style "modal_button"
                                            xysize (470, 100)
                                            text_size 30
                                            selected picked
                                            sensitive picked or count < limit
                                            action SetDict(flags, perk, not picked)
            hbox:
                spacing 24
                textbutton _("Сбросить") style "modal_action_button" action Function(flags.clear)
                textbutton _("Готово") style "modal_primary_button" action Hide("cheat_perks")

screen academy_cheat_button(button_id, title, cheat_action, enabled=True, touch=False):
    textbutton renpy.translate_string(title):
        id button_id
        style "modal_button"
        yminimum (100 if touch else 80)
        text_size (38 if touch else 32)
        action cheat_action
        sensitive enabled

screen cheat_stats(values):
    modal True
    zorder 305
    key "game_menu" action Hide("cheat_stats")
    key "K_HOME" action Hide("cheat_stats")
    add Solid("#0b0615ce")
    frame:
        align (.5,.5)
        xysize (1460, 1280)
        padding (80,74)
        background opaque_panel
        vbox:
            spacing 12
            text _("Бонусы снаряжения") size 44 color "#ffd990"
            text _("Авто сохраняет случайную характеристику. Выбор действует на всю партию.") size 26 color "#efdafa"
            viewport:
                xysize (1300, 820)
                draggable True
                mousewheel True
                scrollbars "vertical"
                vbox:
                    spacing 10
                    for stat,title in tuple(nyra_stat_labels)+(("accuracy",_("Точность")),("combat_hp_regen",_("Восстановление HP"))):
                        if stat in power_keys:
                            $ n = values.get(stat,0)
                            hbox:
                                spacing 18
                                text title xsize 610 size 32 color "#fff1dc" yalign .5
                                textbutton "−" style "modal_button" xysize (144,100) sensitive n>0 action SetDict(values,stat,n-1)
                                text ("+{}".format(n) if n else _("Авто")) xsize 140 text_align .5 size 32 color "#96edc0" yalign .5
                                textbutton "+" style "modal_button" xysize (144,100) sensitive n<power_keys[stat][3] action SetDict(values,stat,n+1)
            hbox:
                spacing 24
                textbutton _("Сбросить") style "modal_action_button" action Function(values.clear)
                textbutton _("Готово") style "modal_primary_button" action Hide()
