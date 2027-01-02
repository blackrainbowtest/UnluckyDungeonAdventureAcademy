define quest_status_labels = {
    "locked": _("Заблокировано"), "available": _("Доступно"), "accepted": _("Принято"),
    "progress": _("В процессе"), "ready": _("Цели выполнены"), "claimed": _("Награда получена"),
    "failed": _("Провалено"), "cancelled": _("Отменено"),
}

init python:
    def quest_name(quest_id):
        return renpy.translate_string(quest_definitions[quest_id]["title"])

    def quest_subject_name(kind, subject):
        if subject=="queen_eye":
            return _("Печать перемирия") if spider_pact else _("Глаз или печать королевы")
        if kind == "episode":
            if subject in bus_quests:
                room = "bus_stop" if subject=="shelter_flower" and shelter.get("grave")=="flower" else bus_quests[subject]["waypoint"]
                return renpy.translate_string(location_database[room]["name"])
            return renpy.translate_string(location_database[subject]["name"])
        if subject is None or kind == "minigame":
            return ""
        catalog = {
            "kill": dungeon_enemies, "boss": dungeon_enemies, "visit": location_database,
        }.get(kind, item_database)
        if kind in ("talk", "friendship"):
            return character_name(subject)
        if kind == "quest":
            return quest_name(subject)
        if kind == "lesson":
            return renpy.translate_string(academy_subject_names.get(subject, subject))
        if kind == "dungeon":
            names = {"web_nest": _("Логово пауков"), "starter_cave": _("Начальная пещера"), "training_dungeon": _("Учебное подземелье"),
                     "beginner_watchpost": _("Лесная сторожка"), "beginner_spider_hollow": _("Паучья ложбина")}
            return renpy.translate_string(names.get(subject, subject))
        if kind in ("chest", "lockpick"):
            return renpy.translate_string(starter_cave_findings.get(subject, {}).get("name", subject))
        return renpy.translate_string(catalog.get(subject, {}).get("name", subject))

    def quest_board_rank(row):
        key, run, status = row
        definition = quest_definitions[key]
        return (definition.get("guild_rank") or (run or {}).get("rewards",{}).get("rank")
                or qp_ranks[quest_rank_index(quest_points(definition))])

    def quest_remote_claim(definition):
        return definition.get("source") in ("academy_board","guild_board") and not definition.get("story_turn_in")

    def quest_rows(tab, journal, board="academy_board", claim_at=None):
        rows = []
        for key, definition in quest_definitions.items():
            if definition.get("test") and not config.developer:
                continue
            if claim_at == "liriel" and not quest_remote_claim(definition):
                continue
            if not journal and (definition["source"] != board or (claim_at and definition.get("location") != claim_at)):
                continue
            run = quest_archived(key) if tab == "archive" else quest_current(key)
            status = quest_status(key, run)
            if claim_at == "liriel" and tab == "active" and status != "ready":
                continue
            if tab == "active" and status in ("accepted", "progress", "ready"):
                rows.append((key, run, status))
            elif tab == "archive" and run:
                rows.append((key, run, status))
            elif tab == "available":
                if quest_can_accept(key):
                    rows.append((key, None, "available"))
                elif run is None and not definition.get("hidden"):
                    rows.append((key, None, "locked"))
        return rows

screen academy_quests(journal=False, board="academy_board", claim_at=None):
    modal True
    zorder 156
    $ panel_size = (2180, 1250) if renpy.variant("touch") else (2020, 1170)
    $ title = _("Журнал заданий") if journal else _("Контракты гильдии") if board == "guild_board" else _("Доска заданий академии")
    use nyra_player_panel(title,
        _("Закрыть"), Hide("academy_quests"), panel_size, close_id="quest_board_close"):
        use academy_quest_contents(panel_size, journal, board=board, claim_at=claim_at)


screen academy_quest_contents(panel_size, journal=False, top=0, board="academy_board", claim_at=None):
    default view = {"tab": "active" if journal or claim_at else "available", "selected": None}
    $ tab = view["tab"]
    $ selected = view["selected"]
    $ rows = quest_rows(tab, journal, board, claim_at)
    $ preferred = selected or (quest_tracked if journal and tab == "active" else None)
    $ chosen = next((row for row in rows if row[0] == preferred), rows[0] if rows else None)
    $ touch = renpy.variant("touch")
    $ groups = {}
    python:
        for row in rows:
            groups.setdefault(quest_board_rank(row), []).append(row)
    $ opened = view.get("opened") if view.get("opened") is not None else (quest_board_rank(chosen) if chosen else None)
    $ tabs = (("active", _("Активные")), ("archive", _("Завершённые")))
    $ tabs = tabs if journal or claim_at else (("available", _("Доступные")),) + tabs

    hbox:
        pos (90, 136 + top)
        spacing 18
        for tab_id, title in tabs:
            textbutton title:
                id ("quest_tab_" + tab_id)
                style "inventory_tab_button" xpadding 44
                text_size (37 if touch else 32)
                yminimum 94
                selected tab_id == tab
                action [SetDict(view, "tab", tab_id), SetDict(view, "selected", None), SetDict(view, "opened", None)]

        if quest_pending_bonus:
            textbutton _("Забрать бонусы") style "inventory_tab_button" xpadding 44 action Function(quest_collect_bonus)

    viewport:
        id "quest_list"
        pos (90, 250 + top)
        xysize (710, panel_size[1] - 340)
        mousewheel True
        draggable True
        vbox:
            spacing 12
            for tier in qp_ranks:
                if tier in groups:
                    $ group_rows = groups[tier]
                    $ expanded = opened == tier
                    button:
                        id ("quest_rank_" + tier)
                        background modal_list_panels["action" if expanded else "member"]
                        hover_background modal_list_panels["hover"]
                        padding (22, 0)
                        xysize (708, 94 if touch else 84)
                        selected expanded
                        action [SetDict(view,"opened","" if expanded else tier), SetDict(view,"selected",group_rows[0][0])]
                        fixed:
                            text ("−" if expanded else "+") size 44 color "#d7bddf" xcenter 26 yalign .5
                            text _("Ранг [tier]") size 34 color "#f6daaa" xpos 74 yalign .5
                            fixed:
                                xysize (68,54)
                                align (1.,.5)
                                add modal_list_panels["row"]
                                text str(len(group_rows)) size 28 color "#e0cde9" align (.5,.5)
                    if expanded:
                        for quest_id, run, status in group_rows:
                            $ current_row = bool(chosen and chosen[0] == quest_id)
                            $ tracking = quest_tracked == quest_id and tab == "active"
                            button:
                                id ("quest_row_" + quest_id)
                                background modal_list_panels["row"]
                                hover_background modal_list_panels["hover"]
                                selected_background modal_list_panels["focus"]
                                xalign 1.0
                                xsize 668
                                padding (24, 15)
                                yminimum (116 if touch else 104)
                                selected current_row
                                action SetDict(view, "selected", quest_id)
                                vbox:
                                    spacing 6
                                    yalign .5
                                    hbox:
                                        spacing 12
                                        if tracking:
                                            fixed:
                                                xysize (28,28)
                                                yalign .5
                                                add ForgeCircle(28,"#ffb446")
                                                add ForgeCircle(14,"#482538") align (.5,.5)
                                        text quest_name(quest_id) size (34 if touch else 30) xmaximum (580 if tracking else 620) color ("#ffe0a6" if current_row else "#f2eaf6")
                                    $ category = renpy.translate_string(quest_categories[quest_definitions[quest_id]["category"]])
                                    $ badge = renpy.translate_string(_("Тест")) + " · " if quest_definitions[quest_id].get("test") else ""
                                    if tracking:
                                        $ badge += renpy.translate_string(_("Отслеживается")) + " · "
                                    $ source = quest_definitions[quest_id]["source"]
                                    $ rank = quest_definitions[quest_id].get("guild_rank")
                                    $ issuer = _("Гильдия") if source == "guild_board" else _("Академия") if source == "academy_board" else None
                                    $ issuer_label = " · " + renpy.translate_string(issuer) + (" " + rank if rank else "") if issuer else ""
                                    text "{}{} · {}{}".format(badge, category, renpy.translate_string(quest_status_labels[status]), issuer_label) xmaximum 620 size (26 if touch else 24) color ("#99e3c0" if status == "ready" else "#ccbbd9")
            if not rows:
                text _("Здесь пока нет заданий.") size 32 color "#E0C9EB"

    vbar:
        style "nyra_inventory_scrollbar"
        pos (812, 250 + top)
        xysize (32, panel_size[1] - 340)
        value YScrollValue("quest_list")
        unscrollable "hide"
    if chosen:
        $ quest_id, run, status = chosen
        $ definition = quest_definitions[quest_id]
        viewport:
            pos (900, 242 + top)
            xysize (panel_size[0] - 1040, panel_size[1] - 409)
            id "quest_description"
            mousewheel True
            draggable True
            vbox:
                spacing 19
                hbox:
                    spacing 15
                    if not journal:
                        add Transform("images/ui/actions/academy_order.webp", xysize=(56, 56), fit="contain") yalign 0.5
                    text quest_name(quest_id) size (53 if touch else 47) color "#FFF1C1"
                if definition.get("test"):
                    text _("Тестовое задание") size 27 color "#FFC891"
                if director_waiting(quest_id):
                    text _("Свободное время до завтра. Утром зайди к директору.") size 38 color "#FFD992"
                else:
                    text renpy.translate_string(definition["description"]) size (37 if touch else 33) color "#F1E3F3"
                if status in ("ready", "claimed") and definition.get("outcome"):
                    text renpy.translate_string(definition["outcome"]) size 32 color "#B4EAA8"
                if quest_waiting_for_departure(quest_id):
                    text _("Выход после уроков, с 15:00 до 18:00.") size 32 color "#FFD992"
                if definition.get("npc"):
                    text quest_subject_name("talk", definition["npc"]) size 30 color "#E0C9EB"
                if definition.get("location"):
                    text quest_subject_name("visit", definition["location"]) size 30 color "#E0C9EB"
                if status == "locked" and definition.get("requires"):
                    text renpy.translate_string(_("Сначала выполни: {quests}")).format(
                        quests=", ".join(quest_name(key) for key in definition["requires"])) size 30 color "#FFC891"
                if status == "locked" and definition.get("availability_text"):
                    text renpy.translate_string(definition["availability_text"]) size 30 color "#FFC891"
                if quest_id in (guild_beetle_order, guild_spider_order) and not run:
                    text _("Хитин и кожа из сторожки, шёлк из ложбины. В кузне из них и перчаток с накладками можно сделать перчатки охотника.") size 30 color "#FFD992"
                if definition.get("related"):
                    text renpy.translate_string(_("Связанные задания: {quests}")).format(
                        quests=", ".join(quest_name(key) for key in definition["related"])) size 28 color "#E0C9EB"
                if not director_waiting(quest_id):
                    text _("Цели") size 34 color "#E9B2FF"
                for index, (kind, subject, amount) in enumerate(() if director_waiting(quest_id) else definition["objectives"]):
                    $ count = quest_progress(quest_id, index, run) if run else 0
                    $ caption = renpy.translate_string(quest_objective_labels[kind])
                    $ target = quest_subject_name(kind, subject)
                    text "{}{}   {}/{}".format(caption, " · " + target if target else "", count, amount):
                        id ("quest_objective_" + str(index))
                        size (33 if touch else 29)
                        color ("#B4EAA8" if count >= amount else "#FFF1C1")
                $ hours = quest_hours_left(quest_id, run) if run and status not in quest_terminal_states else None
                if hours is not None:
                    text renpy.translate_string(_("Осталось часов: {hours}")).format(
                        hours=hours) size 29 color "#FFC891"
                elif definition.get("time_limit_hours"):
                    text renpy.translate_string(_("Срок в игровых часах: {hours}")).format(
                        hours=definition["time_limit_hours"]) size 29 color "#FFC891"
                text _("Награды") size 34 color "#E9B2FF"
                $ reward = quest_reward(quest_id,run)
                use reward_grid(reward)
                if reward.get("bonus"):
                    text _("Дополнительные цели · по желанию") size 32 color "#E9B2FF"
                    for i, offer in enumerate(reward["bonus"]):
                        $ got = run.get("bonus_counts",{}).get(i,0) if run else 0
                        $ need = offer["required"]
                        $ caption = renpy.translate_string(offer["title"])
                        text "[caption] · [got]/[need]" size 28 color ("#99EBA8" if got>=need else "#FFF1C1")
                        use reward_grid(offer["reward"])
                for dish in reward.get("recipes", ()):
                    text renpy.translate_string(_("Рецепт · {name}")).format(name=quest_subject_name("cook", dish)) size 31
                for npc, amount in reward.get("friendship", {}).items():
                    text "{} {:+d}".format(quest_subject_name("talk", npc), amount) size 31
                for unlock in reward.get("unlock", ()):
                    text renpy.translate_string(_("Открывает · {quest}")).format(quest=quest_name(unlock)) size 31

        vbar:
            style "nyra_inventory_scrollbar"
            pos (panel_size[0] - 120, 242 + top)
            xysize (32, panel_size[1] - 409)
            value YScrollValue("quest_description")
            unscrollable "hide"
        $ action_width = (panel_size[0] - 1040) // (3 if tab == "active" and status == "ready" and not definition.get("story_turn_in") else 2)
        hbox:
            xpos 900
            ypos (panel_size[1] - 137 + top)
            spacing 14
            if tab == "available" and status == "available":
                textbutton _("Принять"):
                    id "quest_accept"
                    style "inventory_action_button"
                    xsize action_width xpadding 36
                    text_size (28 if action_width < 400 else 34 if touch else 31)
                    yminimum 100
                    if quest_id == "guild_web_nest":
                        action [Hide("academy_quests"), Jump("web_accept")]
                    else:
                        action [Function(quest_accept, quest_id), SetDict(view, "selected", quest_id), SetDict(view, "tab", "active"), SetDict(view,"opened",None)]
            elif tab == "active":
                $ handoff = definition.get("location")
                $ can_claim_here = (board == "academy_board" and handoff in (None, "quest_board") or (claim_at is not None and claim_at == handoff))
                if status == "ready" and ((journal and quest_remote_claim(definition)) or (not journal and can_claim_here and not definition.get("story_turn_in"))):
                    textbutton _("Получить награду"):
                        id "quest_claim"
                        style "inventory_action_button"
                        xsize action_width xpadding 36
                        text_size (28 if action_width < 400 else 34 if touch else 31)
                        yminimum 100
                        action (Confirm(_("Передать предметы и получить награду?"), Function(quest_claim, quest_id))
                            if quest_delivery(definition) else Function(quest_claim, quest_id))
                textbutton (_("Не отслеживать") if quest_tracked == quest_id else _("Отслеживать")):
                    id "quest_track"
                    style "inventory_action_button"
                    xsize action_width xpadding 36
                    text_size (28 if action_width < 400 else 34 if touch else 31)
                    yminimum 100
                    action Function(quest_track, None if quest_tracked == quest_id else quest_id)
                if quest_can_cancel(quest_id):
                    textbutton _("Отменить задание"):
                        id "quest_cancel"
                        style "inventory_action_button"
                        xsize action_width xpadding 36
                        text_size (28 if action_width < 400 else 34 if touch else 31)
                        yminimum 100
                        action Confirm(_("Отменить задание и сбросить прогресс?"), Function(quest_cancel, quest_id))


default quest_tracker_collapsed = False

define tracker_icons = {
    "main": "encyclopedia/star_filled", "side": "inventory/tab_quest",
    "daily": "actions/academy_timetable_open", "weekly": "actions/guild_board",
    "personal": "hud/hud_icon_contacts", "lesson": "books/book_01",
    "repeatable": "hud/hud_icon_quests", "hidden": "hud/eye_closed",
    "chain": "quests/tracked",
}

screen quest_tracker():
    if quest_tracked in quest_definitions:
        use tracked_quest_card(quest_tracked)

screen tracked_quest_card(tracked_id):
    $ waypoint = quest_waypoint()
    $ category = quest_definitions[tracked_id]["category"]
    $ icon = tracker_icons.get(category, "quests/tracked")
    frame:
        id "quest_tracker"
        pos (32, 480)
        xsize 590
        padding (20, 16)
        background modal_surface("#21152BF5", "#956643", "#FFD382")
        vbox:
            spacing 10
            button:
                id "quest_tracker_toggle"
                background None
                hover_background Solid("#FFFFFF13")
                padding (0, 4)
                xsize 550
                yminimum 108
                alt (_("Развернуть задание") if quest_tracker_collapsed else _("Свернуть задание")) + " " + quest_name(tracked_id)
                action ToggleVariable("quest_tracker_collapsed")
                hbox:
                    yalign .5
                    spacing 14
                    add Transform("images/ui/" + icon + ".webp", xysize=(72,72), fit="contain") yalign .5
                    vbox:
                        xsize 398
                        text renpy.translate_string(quest_categories[category]) size 26 color "#D7B9EF"
                        text quest_name(tracked_id) size 32 bold True color "#FFDA88" xmaximum 398 substitute False
                    text ("+" if quest_tracker_collapsed else "−") size 44 color "#FFDA88" yalign .5
            if not quest_tracker_collapsed:
                add Solid("#946740") xysize (550, 2)
            if not quest_tracker_collapsed and director_waiting(tracked_id):
                text _("Свободное время до завтра. Утром зайди к директору.") size 34 color "#FFD992" xmaximum 550
            elif not quest_tracker_collapsed:
                for index, (kind, subject, required) in enumerate(quest_definitions[tracked_id]["objectives"]):
                    $ progress = quest_progress(tracked_id, index)
                    $ target = quest_subject_name(kind, subject)
                    $ caption = renpy.translate_string(quest_objective_labels[kind])
                    text "{}{} {}/{}".format(caption, " · " + target if target else "", progress, required):
                        id ("quest_tracker_goal_" + str(index))
                        xmaximum 550
                        size 29
                        color ("#B4EAA8" if progress >= required else "#FFF1C1")
                        substitute False
                if quest_waiting_for_departure(tracked_id):
                    text _("Выход после уроков, с 15:00 до 18:00.") size 26 color "#FFD992"
                elif waypoint and not momo_morning_stage:
                    text _("Путь: [location_database[waypoint]['name']!t]"):
                        size 26
                        color "#B4EAA8"
