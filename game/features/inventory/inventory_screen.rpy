define inventory_art = "images/ui/inventory/"
define inventory_panel_size = (800, 1200)
define inventory_grid_pos = (104, 210)
define inventory_grid_size = (592, 660)
define inventory_slot_size = 210
define inventory_slot_step = (264, 220)
define inventory_drag_handle_size = 64

init python:
    def inventory_slot_position(index, columns=2, step=(264, 220), left=50):
        return (left + index % columns * step[0], index // columns * step[1])

    def inventory_select_slot(sheet, category, index, battle=None, owner=None):
        if sheet.get("batch"):
            bag_toggle(sheet,category,index)
            return
        sheet["inventory_selected"] = index
        slots = inventory["slots"][category]
        if index < len(slots) and slots[index]:
            item_id = slots[index][0]
            inventory_inspect_item(item_id)
            if battle is not None and category == "resources":
                cmd = battle_consumable(item_id)
                if cmd:
                    sheet["inventory_selected"] = None
                    renpy.show_screen("inventory_give",item_id=item_id,slot=index,sheet=sheet,owner=owner,
                                      battle=battle,potion=None if cmd=="inventory_use" else cmd)

    def inventory_finish_drag(owner, sheet, columns, step, grid_size, drags, drop):
        source = drags[0]
        category, source_index = source.drag_name
        pointer_x = source.x + source.grab_x
        pointer_y = source.y + source.grab_y
        source.snap(*inventory_slot_position(source_index, columns, step, left=0))
        if drop is None or drop.drag_name[0] != category:
            return

        viewport = renpy.get_displayable(owner, "inventory_grid_" + category)
        if viewport is None:
            return
        visible_y = pointer_y - viewport.yadjustment.value
        if not (0 <= pointer_x < grid_size[0] and 0 <= visible_y < grid_size[1]):
            return

        target_index = drop.drag_name[1]
        if inventory_move(category, source_index, target_index, columns):
            renpy.retain_after_load()
            sheet["inventory_selected"] = None
            renpy.restart_interaction()

screen nyra_inventory(tutorial_food=None):
    on "show" action Function(bag_cue, "bag_open", _update_screens=False)
    on "hide" action Function(bag_cue, "bag_close", _update_screens=False)
    modal True
    zorder 150
    use nyra_character_sheet_content("inventory", "nyra_inventory", tutorial_food)

screen nyra_inventory_contents(sheet, owner, tutorial_food, panel_width, panel_height, battle=None):
    default sort_field = "name"
    default sort_descending = False
    $ batch = sheet.get("batch",{})
    $ manageable = not tutorial_food and battle is None and squad_battle is None
    $ tab = sheet["inventory_category"]
    $ selected = sheet["inventory_selected"]
    $ touch = renpy.variant("touch")
    $ columns = 6 if touch else 7
    $ slot_size, gap = (300, 22) if touch else (250, 20)
    $ handle_size = 90 if touch else inventory_drag_handle_size
    $ slot_step = (slot_size + gap, slot_size + gap)
    $ grid_x, grid_y = (78, 320) if touch else (68, 300)
    $ grid_width = columns * slot_step[0] - gap
    $ grid_height = panel_height - grid_y - 157
    $ grid_size = (grid_width, grid_height)
    $ details_width = 1170 if touch else 1040
    $ slots = inventory["slots"][tab]
    $ tutorial_index = next((index for index, stack in enumerate(slots) if stack and stack[0] == tutorial_food), None) if tutorial_food else None
    $ cell_count = inventory_visible_slot_count(tab, columns)
    $ rows = (cell_count + columns - 1) // columns
    $ content_height = rows * slot_step[1] - gap
    $ selected_stack = slots[selected] if selected is not None and selected < len(slots) else None
    $ item = item_database.get(selected_stack[0], {}) if selected_stack else {}

    hbox:
        pos (grid_x, 226 if touch else 219)
        spacing (16 if touch else 12)

        for category, title in inventory_tabs:
            button:
                id ("inventory_tab_" + category)
                style "modal_filter_button"
                ysize (82 if touch else 68)
                selected (tab == category)
                sensitive (not tutorial_food or category == "resources")
                action [
                    Play("notice_fx", "audio/cues/tab.ogg") if renpy.loadable("audio/cues/tab.ogg") else NullAction(),
                    SetDict(sheet, "inventory_category", category),
                    SetDict(sheet, "inventory_selected", None),
                ]
                use inventory_control_caption("tab_" + category, title, 31 if touch else 28, "inventory_tab_button_text")

    if manageable and storage_here() and not batch:
        textbutton _("Ресурсы на склад"):
            id "inventory_store_resources"
            style "inventory_action_button" xpadding 38
            text_size (31 if touch else 28)
            xpos (panel_width - grid_x)
            xanchor 1.0
            ypos (226 if touch else 219)
            ysize (82 if touch else 68)
            sensitive (not selected_stack and bool(storage_resources()))
            action Function(store_resources, sheet)

    if batch:
        hbox:
            pos (grid_x,panel_height-139)
            spacing 22
            text renpy.translate_string(_("Выбрано стопок — {}")).format(len(batch)) size 32 yalign .5
            use bag_operations(sheet,dict(batch))
            textbutton _("Отмена") style "modal_button" yalign .5 action SetDict(sheet,"batch",{})
    else:
        hbox:
            pos (grid_x, panel_height - 139)
            spacing 12
            for field, title in (("name", _("По имени")), ("price", _("По цене")), ("quantity", _("По количеству"))):
                button:
                    id ("inventory_sort_" + field)
                    style "modal_filter_button"
                    selected sort_field == field
                    action [SetLocalVariable("sort_field", field), SetDict(sheet, "inventory_selected", None),
                            Function(inventory_sort, tab, field, sort_descending)]
                    use inventory_control_caption("sort_" + field, title, 30 if touch else 26)
            button:
                id "inventory_sort_direction"
                style "modal_filter_button"
                alt (_("По убыванию") if sort_descending else _("По возрастанию"))
                action [SetLocalVariable("sort_descending", not sort_descending), SetDict(sheet, "inventory_selected", None),
                        Function(inventory_sort, tab, sort_field, not sort_descending)]
                use inventory_control_caption(("sort_descending" if sort_descending else "sort_ascending"),
                    ("↓" if sort_descending else "↑"), 30 if touch else 26)

    text "{}/{}".format(inventory_occupied(tab), inventory_capacity(tab)):
        id "inventory_capacity"
        xpos (panel_width - grid_x)
        xanchor 1.0
        ypos (panel_height - 129)
        size (40 if touch else 34)
        color "#FFF1C1"

    viewport:
        id ("inventory_grid_" + tab)
        pos (grid_x, grid_y)
        xysize grid_size
        child_size (grid_width, max(grid_height, content_height))
        mousewheel True
        draggable True

        draggroup:
            for index in range(cell_count):
                $ stack = slots[index] if index < len(slots) else None
                $ tutorial_target = index == tutorial_index

                drag:
                    drag_name (tab, index)
                    pos inventory_slot_position(index, columns, slot_step, left=0)
                    draggable (stack is not None and not tutorial_food and not batch)
                    droppable True
                    drag_offscreen True
                    drag_handle ((0, 0, handle_size, handle_size) if stack else (0.0, 0.0, 1.0, 1.0))
                    mouse_drop True
                    clicked (Function(inventory_select_slot, sheet, tab, index, battle, owner) if not tutorial_food or tutorial_target else None)
                    dragged renpy.curry(inventory_finish_drag)(owner, sheet, columns, slot_step, grid_size)

                    window:
                        xysize (slot_size, slot_size)
                        padding (0, 0)
                        background Transform(inventory_art + ("slot_hover.webp" if index == selected or tutorial_target else "slot_idle.webp"), xysize=(slot_size, slot_size))
                        hover_background Transform(inventory_art + "slot_hover.webp", xysize=(slot_size, slot_size))

                        fixed:
                            use inventory_slot(stack, show_drag_handle=not batch, slot_size=slot_size, handle_size=handle_size, rarity_tint=True)

                            if stack and stack[0] not in inventory_seen_items and not tutorial_food:
                                text "●":
                                    id ("inventory_new_%s_%d" % (tab, index))
                                    align (0.70 if inventory_food_quality(stack) < 100 else 0.96, 0.08)
                                    size (36 if touch else 29)
                                    color "#FFD381"
                                    outlines [(3, "#392039")]

                            if tutorial_target and selected != index:
                                use tutorial_marker(slot_size // 2)

                            # Reserve the icon for moving the item. The rest
                            # of the slot lets the viewport claim a swipe.
                            if stack:
                                button:
                                    id ("inventory_select_tutorial" if tutorial_target else "inventory_select_%s_%d" % (tab, index))
                                    ypos (0 if tutorial_food or batch else handle_size)
                                    xysize (slot_size, slot_size if tutorial_food or batch else slot_size - handle_size)
                                    sensitive (not tutorial_food or tutorial_target)
                                    background None
                                    action Function(inventory_select_slot, sheet, tab, index, battle, owner)

                                    alternate (Function(bag_toggle,sheet,tab,index) if manageable and bag_movable(stack) else None)
                                if batch and bag_movable(stack):
                                    fixed:
                                        xysize (handle_size,handle_size)
                                        add Solid("#7bdcff")
                                        add Solid("#62697c") pos (4,4) xysize (handle_size-8,handle_size-8)
                                        if (tab,index) in batch:
                                            text "✓" color "#ffffff" size 44 align (.5,.5)
                                if not tutorial_food and not batch:
                                    button:
                                        xpos handle_size
                                        xysize (slot_size - handle_size, handle_size)
                                        background None
                                        keyboard_focus False
                                        action Function(inventory_select_slot, sheet, tab, index, battle, owner)
                                        alternate (Function(bag_toggle,sheet,tab,index) if manageable and bag_movable(stack) else None)
                                    if manageable and not touch and bag_movable(stack) and selected is None:
                                        add BagHold(sheet,tab,index,slot_size,handle_size)

    if content_height > grid_height:
        vbar:
            style "nyra_inventory_scrollbar"
            pos (grid_x + grid_width + 18, grid_y)
            xysize ((40 if touch else 32), grid_height)
            value YScrollValue("inventory_grid_" + tab)

    if selected_stack:
        $ dismiss_item = SetDict(sheet, "inventory_selected", None)
        button:
            xysize (panel_width, panel_height)
            background Solid("#0d0619cf")
            action dismiss_item
            keyboard_focus False
        $ card_height = panel_height - 180 if equipment_is_unit(selected_stack) else (900 if touch else 790)
        frame:
            modal True
            align (.5,.5)
            xysize (details_width, card_height)
            padding (68,66)
            background opaque_panel
            fixed:
                fixed:
                    xysize (124,124)
                    use inventory_slot(selected_stack,show_drag_handle=False,slot_size=124,rarity_tint=True)
                text _("Предмет") pos (152,28) size 46 color "#ffe1a4"
                hbox:
                    xalign 1.0
                    ysize (130 if touch else 124)
                    spacing 28
                    if manageable and bag_movable(selected_stack):
                        use bag_operations(sheet,{(tab,selected):selected_stack},detail=True)
                    textbutton "×":
                        id "inventory_detail_close"
                        style "modal_close_button"
                        yalign .5
                        action dismiss_item
                viewport:
                    ypos 145
                    ysize (card_height - 285)
                    mousewheel True
                    draggable True
                    vbox:
                        spacing (20 if touch else 16)
                        if selected_stack:
                            $ item_id = selected_stack[0]
                            use item_card(item_id,details_width-144,selected_stack,protect=manageable)
                            if equipment_is_unit(selected_stack):
                                $ worn_by = equipment_wearer(selected_stack)
                                if worn_by:
                                    hbox:
                                        spacing 18
                                        add Transform(character_portrait(worn_by), xysize=(86,86), fit="contain")
                                        text squad_display_name(worn_by) yalign .5 color "#FFD992" size 34
                            elif item.get("uses"):
                                $ uses = inventory_tool_uses(selected_stack)
                                $ maximum = item["uses"]
                                text _("Использований: [uses]/[maximum]") id "inventory_tool_uses" size (36 if touch else 30) color "#FFD992"
                            $ use_item = None
                            $ use_label = _("Выпить")
                            $ usable = True
                            if item_id == "energy_drink":
                                text _("Использовано за день: [nyra_energy['drinks']]/[energy_drink_daily_limit]") size (36 if touch else 30) color "#E0C9EB"
                                $ use_item = Function(inventory_drink_action, item_id == tutorial_food, selected)
                                $ usable = energy_can_use_drink()
                            elif item_id == "health_potion":
                                $ use_item = Function(inventory_health_potion_action, selected)
                                $ usable = health_potion_can_use()
                            elif item_id == "mana_potion":
                                $ use_item = Function(inventory_mana_potion_action, selected)
                                $ usable = mana_potion_can_use()
                            elif item.get("edible"):
                                $ use_label = _("Употребить")
                                $ use_item = Function(inventory_eat_food, item_id, item_id == tutorial_food, selected)
                            elif item.get("unlocks_recipe"):
                                if kitchen_knows_recipe(item["unlocks_recipe"]):
                                    text _("Уже изучено. Продайте свиток торговцу или передайте Аурелии для приюта во время дневной встречи.") size 32 color "#FFD992" xmaximum (details_width - 120)
                                    $ use_item = None
                                else:
                                    $ use_label = _("Изучить рецепт")
                                    $ use_item = Function(kitchen_read_scroll, item_id)


                            $ potion = None
                            if battle is None and item_id in tonic_items and manageable:
                                $ use_item = Function(inventory_share, item_id, selected, "nyra")
                                $ usable = inventory_recipient(item_id, "nyra", None)[1]
                                text _("Подействует в следующем бою.") size 30 color "#FFD992"
                            if battle is not None:
                                $ potion = next((key for key, spec in squad_potion_actions.items() if spec[0] == item_id), None)
                                if item_id in combat_throws:
                                    $ use_label = _("Выбрать врага")
                                    $ usable = battle.available(item_id)
                                    $ use_item = Show("inventory_give", item_id=item_id, slot=selected, sheet=sheet, owner=owner, battle=battle, potion=item_id)
                                elif potion:
                                    $ usable = battle.available(potion) and battle.units["nyra"] in battle.targets(potion)
                                    $ use_item = [Hide(owner), Return((potion, "nyra", False, selected))]
                                elif item.get("edible") or item_id == "energy_drink":
                                    $ usable = battle.available("inventory_use") and usable
                                    $ use_item = [Hide(owner), Return(("inventory_use", (item_id, selected), False))]
                                else:
                                    $ use_item = None

                            if use_item is not None and (not tutorial_food or item_id == tutorial_food):
                                if tutorial_food and usable:
                                    use tutorial_marker()
                                textbutton renpy.translate_string(use_label):
                                    id "inventory_consume"
                                    style "inventory_action_button" xpadding 38
                                    xfill True
                                    yminimum (104 if touch else 80)
                                    text_size (42 if touch else 34)
                                    action [dismiss_item, use_item]
                                    sensitive usable

                            if (not tutorial_food and (manageable or battle is not None) and tab == "resources"
                                and (item.get("edible") or item_id in tonic_items or item_id in ("health_potion", "mana_potion"))
                                and item_id != "energy_drink" and len(inventory_party(battle)) > 1):
                                textbutton _("Дать члену отряда"):
                                    style "inventory_action_button" xpadding 38
                                    xfill True
                                    yminimum (104 if touch else 80)
                                    text_size (42 if touch else 34)
                                    action Show("inventory_give", item_id=item_id, slot=selected, sheet=sheet, owner=owner, battle=battle, potion=potion)
                                    sensitive (battle is None or battle.available("inventory_use"))

screen inventory_control_caption(icon, title, font_size, text_style="inventory_action_button_text"):
    $ path = inventory_art + icon + ".webp"
    hbox:
        align (0.5, 0.5)
        spacing 7
        add Transform(game_art(path), xysize=(32, 32), fit="contain") yalign 0.5
        text renpy.translate_string(title) style text_style size font_size yalign 0.5

screen inventory_item_details(item_id, name_size, body_size, food_quality=100):
    $ item = item_database.get(item_id, {})
    vbox:
        spacing 8
        text renpy.translate_string(item.get("name", item_id)) size name_size color "#FFF1C1" substitute False
        $ rank, rank_color = item_rarity(item_id)
        text rank size body_size color rank_color
        if item.get("description"):
            text renpy.translate_string(item["description"]) size body_size color "#E0C9EB"
        if food_quality < 100:
            text _("Качество блюда: [food_quality]%") size body_size color "#FFD992"
            text food_bonus_text(item_id, food_quality) size body_size color "#E9B2FF"
        elif item.get("effect"):
            text renpy.translate_string(item["effect"]) size body_size color "#E9B2FF"
        elif item.get("food_bonus"):
            text food_bonus_text(item_id) size body_size color "#E9B2FF"
        if item.get("edible"):
            text renpy.translate_string(_("Сытость: +{points}")).format(points=food_satiety_points(item_id)) size body_size color "#FFD992"

screen inventory_slot(stack, show_drag_handle=True, show_amount=True, slot_size=inventory_slot_size, handle_size=inventory_drag_handle_size, amount_label=None, rarity_tint=False):
    if stack:
        $ item_id, amount = stack[:2]
        $ item = item_database.get(item_id, {})
        $ icon = equipment_icon(item_id)
        if rarity_tint:
            $ rank_label, tint = item_rarity(item_id)
            add Solid(tint + "40", xysize=(slot_size - 16, slot_size - 16)) align (0.5, 0.5)
        $ icon_size = slot_size * 135 // inventory_slot_size
        add Transform(icon, xysize=(icon_size, icon_size), fit="contain") align (0.5, 0.5)

        $ worn_owner = equipment_wearer(stack)
        if show_amount and not worn_owner:
            $ slot_amount = amount_label or ("{}/{}".format(inventory_tool_uses(stack), item["uses"]) if item.get("uses") else str(amount))
            text slot_amount:
                align (1.0, 1.0)
                offset (-15, -12)
                size (slot_size // 6)
                color "#FFF1C1"
                outlines [(2, "#21152B", 0, 0)]
            $ quality = inventory_food_quality(stack)
            if quality < 100:
                text "{}%".format(quality) align (1.0, 0.0) offset (-12, 10) size (slot_size // 9) color "#FFD992" outlines [(2, "#21152B", 0, 0)]

        if show_drag_handle:
            $ drag_icon = inventory_art + "drag_handle.webp"
            add Transform(game_art(drag_icon), xysize=(handle_size, handle_size))
        if worn_owner:
            $ badge = max(40,slot_size*2//5)
            $ portrait = character_portrait(worn_owner) or squad_sprite(worn_owner)
            frame:
                id ("inventory_equipped_" + str(stack[2]))
                align (1.,1.)
                offset (-6,-6)
                xysize (badge,badge)
                padding (3,3)
                background Solid("#FFDB88")
                fixed:
                    add Solid("#24172F")
                    add Transform(portrait,xysize=(badge-6,badge-6),fit="contain") align (.5,.5)

style nyra_inventory_scrollbar is vscrollbar:
    base_bar Frame(inventory_art + "scrollbar_track.webp", 8, 15)
    thumb Transform(inventory_art + "scrollbar_thumb.webp", xysize=(32, 102))
    thumb_shadow None
    unscrollable "insensitive"

style inventory_action_button is modal_button
style inventory_action_button_text is modal_button_text

style inventory_tab_button is modal_button:
    padding (20, 8)

style inventory_tab_button_text is modal_button_text:
    color "#E9C9FF"
    selected_color "#FFF1C1"

screen inventory_give(item_id, slot, sheet, owner, battle, potion):
    modal True
    zorder 260
    key "game_menu" action Hide("inventory_give")
    add Solid("#0D0619D9")
    default aim = None
    $ hostile = item_id in combat_throws
    $ party = [u["key"] for u in battle.living("enemy")] if hostile else inventory_party(battle)
    $ blast = []
    if hostile and aim in party:
        $ main_victim = battle.units[aim]
        $ blast = squad_secondary_targets(battle, battle.units[battle.actor], main_victim, item_id)
        for tile in squad_grid_tiles(battle, main_victim, blast):
            if tile.accent:
                add tile pos tile.origin at squad_target_glow
    $ width = min(350, 2340 // max(1, len(party)))
    $ edge = min(248, width - 16)
    frame:
        align (.5, 1.0 if battle is not None else .5)
        background opaque_panel
        padding (48, 24)
        vbox:
            spacing 14
            xalign .5
            text (_("В кого бросить?") if hostile else _("Кому дать?")) size 52 color "#FFD992" xalign .5
            text renpy.translate_string(item_database[item_id]["name"]) size 38 color "#FFF1DA" xalign .5
            if blast:
                text renpy.translate_string(_("Красный — цель · Золотой — урон по области (+{})")).format(len(blast)) size 28 color "#FFD992" xalign .5
            if item_id in tonic_items and battle is None:
                text _("Усиление сработает в следующем бою героя.") size 31 color "#CDB8E4" xalign .5
            hbox:
                spacing 10
                xalign .5
                for member in party:
                    $ meter, allowed = inventory_recipient(item_id, member, battle)
                    if battle is None:
                        $ give = [Hide("inventory_give"), SetDict(sheet, "inventory_selected", None), Function(inventory_share, item_id, slot, member)]
                    else:
                        $ command = (potion, member, False, slot) if potion else ("inventory_use", (item_id, slot, member), False)
                        $ allowed = allowed and battle.available(potion or "inventory_use")
                        $ give = [Hide("inventory_give")] + ([Hide(owner)] if owner else []) + [Return(command)]
                    button:
                        id ("give_to_"+member)
                        xysize (width, 448)
                        padding (0, 0)
                        background Solid("#852838" if hostile and aim == member else "#714818" if hostile and battle.units[member] in blast else "#352644")
                        hover_background Solid("#634475")
                        insensitive_background Solid("#251E30")
                        sensitive allowed
                        action (SetScreenVariable("aim", member) if hostile else give)
                        vbox:
                            align (.5, .5)
                            spacing 13
                            $ face = combat_portrait("enemy", battle.units[member]["entity"]) if hostile else character_portrait(member)
                            add Transform(face, xysize=(edge,edge), fit="contain", alpha=1.0 if allowed else .5) xalign .5
                            if hostile:
                                text ("№ " + str(int(member.split("_")[-1])+1)) size 30 color "#FFE4AA" xalign .5
                            else:
                                text squad_display_name(member) size 34 color "#FFE4AA" xalign .5
                            if meter:
                                $ title, current, maximum, tint = meter
                                $ symbol = "images/items/small/bread.webp" if item_database[item_id].get("edible") else combat_symbol("effects",title.lower())
                                hbox:
                                    xalign .5
                                    spacing 10
                                    add Transform(symbol,xysize=(46,46),fit="contain")
                                    bar:
                                        yalign .5
                                        xysize (width - 76, 20)
                                        value current
                                        range max(1, maximum)
                                        left_bar Solid(tint)
                                        right_bar Solid("#140E20")
                                text "[title]  [current] / [maximum]" size (26 if width < 300 else 29) color tint xalign .5
                            elif allowed:
                                add Transform(combat_symbol("effects","tonic_"+tonic_catalog[item_id][0]),xysize=(56,56),fit="contain") xalign .5
                            elif not allowed:
                                text (_("Уже подготовлено") if inventory_vitals(member, battle)["hp"] else _("Без сознания")) size 27 color "#BEACC8" xalign .5
            hbox:
                xalign .5
                spacing 30
                textbutton _("Назад") style "modal_action_button" action Hide("inventory_give")
                if hostile:
                    if aim in party:
                        text battle.units[aim]["name"] size 34 color "#FFD992" yalign .5 substitute False
                    textbutton _("Бросить"):
                        style "modal_primary_button"
                        sensitive (aim in party and battle.available(item_id))
                        action ([Hide("inventory_give")] + ([Hide(owner)] if owner else []) + [Return((item_id, aim, False, slot))])
