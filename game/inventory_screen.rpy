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
            sheet["inventory_selected"] = target_index
            renpy.restart_interaction()

    def inventory_drink_action():
        # Screen actions must leave the current dialogue or HUD interaction open.
        if energy_use_drink():
            renpy.retain_after_load()

    def inventory_health_potion_action():
        if health_potion_use():
            renpy.retain_after_load()

    def inventory_mana_potion_action():
        if mana_potion_use():
            renpy.retain_after_load()

    def inventory_eat_food(item_id, finish_tutorial=False, slot_index=None):
        if inventory_consume_food(item_id, slot_index):
            if finish_tutorial:
                return True
            renpy.retain_after_load()
            renpy.notify(_("Еда употреблена."))

screen nyra_inventory(tutorial_food=None):
    modal True
    zorder 150
    use nyra_character_sheet_content("inventory", "nyra_inventory", tutorial_food)

screen nyra_inventory_contents(sheet, owner, tutorial_food, panel_width, panel_height):
    $ tab = sheet["inventory_category"]
    $ selected = sheet["inventory_selected"]
    $ touch = renpy.variant("touch")
    $ columns = 3 if touch else 4
    $ slot_size, gap = (280, 22) if touch else (224, 20)
    $ handle_size = 90 if touch else inventory_drag_handle_size
    $ slot_step = (slot_size + gap, slot_size + gap)
    $ grid_x, grid_y = (78, 320) if touch else (68, 300)
    $ grid_width = columns * slot_step[0] - gap
    $ grid_height = panel_height - grid_y - 76
    $ grid_size = (grid_width, grid_height)
    $ details_x = grid_x + grid_width + 92
    $ details_width = panel_width - details_x - grid_x
    $ slots = inventory["slots"][tab]
    $ cell_count = inventory_visible_slot_count(tab, columns)
    $ rows = (cell_count + columns - 1) // columns
    $ content_height = rows * slot_step[1] - gap
    $ selected_stack = slots[selected] if selected is not None and selected < len(slots) else None
    $ item = item_database.get(selected_stack[0], {}) if selected_stack else {}

    hbox:
        pos (grid_x, 226 if touch else 219)
        spacing (16 if touch else 12)

        for category, title in inventory_tabs:
            textbutton renpy.translate_string(title):
                style "inventory_tab_button"
                ysize (82 if touch else 68)
                text_size (36 if touch else 31)
                selected (tab == category)
                action [
                    SetDict(sheet, "inventory_category", category),
                    SetDict(sheet, "inventory_selected", None),
                ]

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

                drag:
                    drag_name (tab, index)
                    pos inventory_slot_position(index, columns, slot_step, left=0)
                    draggable (stack is not None)
                    droppable True
                    drag_offscreen True
                    drag_handle ((0, 0, handle_size, handle_size) if stack else (0.0, 0.0, 1.0, 1.0))
                    mouse_drop True
                    clicked SetDict(sheet, "inventory_selected", index)
                    dragged renpy.curry(inventory_finish_drag)(owner, sheet, columns, slot_step, grid_size)

                    window:
                        xysize (slot_size, slot_size)
                        padding (0, 0)
                        background Transform(inventory_art + ("slot_hover.png" if index == selected else "slot_idle.png"), xysize=(slot_size, slot_size))
                        hover_background Transform(inventory_art + "slot_hover.png", xysize=(slot_size, slot_size))

                        fixed:
                            use inventory_slot(stack, slot_size=slot_size, handle_size=handle_size)

                            # Reserve the icon for moving the item. The rest
                            # of the slot lets the viewport claim a swipe.
                            if stack:
                                button:
                                    id ("inventory_select_%s_%d" % (tab, index))
                                    ypos handle_size
                                    xysize (slot_size, slot_size - handle_size)
                                    background None
                                    action SetDict(sheet, "inventory_selected", index)

                                button:
                                    xpos handle_size
                                    xysize (slot_size - handle_size, handle_size)
                                    background None
                                    keyboard_focus False
                                    action SetDict(sheet, "inventory_selected", index)

    if content_height > grid_height:
        vbar:
            style "nyra_inventory_scrollbar"
            pos (grid_x + grid_width + 18, grid_y)
            xysize ((40 if touch else 32), grid_height)
            value YScrollValue("inventory_grid_" + tab)

    frame:
        pos (details_x, grid_y)
        xysize (details_width, grid_height)
        padding (28, 30)
        background Solid("#211228")

        viewport:
            mousewheel True
            draggable True
            vbox:
                spacing (20 if touch else 16)
                if selected_stack:
                    $ item_id = selected_stack[0]
                    use inventory_item_details(item_id, 48 if touch else 38, 36 if touch else 30, inventory_food_quality(selected_stack))
                    if equipment_is_unit(selected_stack):
                        use equipment_item_attributes(selected_stack)
                    elif item.get("uses"):
                        $ uses = inventory_tool_uses(selected_stack)
                        $ maximum = item["uses"]
                        text _("Использований: [uses]/[maximum]") id "inventory_tool_uses" size (36 if touch else 30) color "#FFD992"
                    $ use_item = None
                    $ use_label = _("Выпить")
                    $ usable = True
                    if item_id == "energy_drink":
                        text _("Использовано за день: [nyra_energy['drinks']]/[energy_drink_daily_limit]") size (36 if touch else 30) color "#E0C9EB"
                        $ use_item = Function(inventory_drink_action)
                        $ usable = energy_can_use_drink()
                    elif item_id == "health_potion":
                        $ use_item = Function(inventory_health_potion_action)
                        $ usable = health_potion_can_use()
                    elif item_id == "mana_potion":
                        $ use_item = Function(inventory_mana_potion_action)
                        $ usable = mana_potion_can_use()
                    elif item.get("edible"):
                        $ use_label = _("Употребить")
                        $ use_item = Function(inventory_eat_food, item_id, item_id == tutorial_food, selected)
                    elif item.get("unlocks_recipe"):
                        if kitchen_knows_recipe(item["unlocks_recipe"]):
                            $ use_label = _("Выбросить")
                            $ use_item = [Function(inventory_remove, item_id), Function(renpy.retain_after_load)]
                        else:
                            $ use_label = _("Изучить рецепт")
                            $ use_item = Function(kitchen_read_scroll, item_id)
                    elif item_id == "spoiled_food":
                        $ use_label = _("Выбросить")
                        $ use_item = [Function(inventory_remove, item_id), Function(renpy.retain_after_load)]

                    if use_item is not None:
                        textbutton renpy.translate_string(use_label):
                            id "inventory_consume"
                            style "inventory_action_button"
                            xfill True
                            yminimum (104 if touch else 80)
                            text_size (42 if touch else 34)
                            action use_item
                            sensitive usable
                else:
                    if tab == "resources":
                        $ occupied = sum(stack is not None for stack in slots)
                        $ resource_capacity = inventory_resource_capacity()
                        text _("Занято слотов: [occupied]/[resource_capacity]") size (38 if touch else 32) color "#FFF1C1"
                    if touch:
                        text _("Смахните список для прокрутки. Перетаскивайте за значок в углу.") size 34 color "#E0C9EB"
                    else:
                        text _("Потяните список для прокрутки, а предмет — за значок в углу.") size 29 color "#E0C9EB"

screen inventory_item_details(item_id, name_size, body_size, food_quality=100):
    $ item = item_database.get(item_id, {})
    vbox:
        spacing 8
        text renpy.translate_string(item.get("name", item_id)) size name_size color "#FFF1C1" substitute False
        if item.get("type") == "equipment" or item.get("craft_material"):
            $ rank, rank_color = equipment_rarity_labels[item.get("rarity", "common")]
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

screen inventory_slot(stack, show_drag_handle=True, show_amount=True, slot_size=inventory_slot_size, handle_size=inventory_drag_handle_size, amount_label=None):
    if stack:
        $ item_id, amount = stack[:2]
        $ item = item_database.get(item_id, {})
        $ icon = next((path for path in item.get("icons", {}).values() if renpy.loadable(path)), None)
        if icon:
            $ icon_size = slot_size * 135 // inventory_slot_size
            add Transform(icon, xysize=(icon_size, icon_size), fit="contain") align (0.5, 0.5)
        else:
            text renpy.translate_string(item.get("name", item_id)):
                align (0.5, 0.5)
                xsize (slot_size - 24)
                text_align 0.5
                size (max(18, slot_size // 8))
                color "#FFF1C1"
                substitute False

        if show_amount:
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
            $ drag_icon = inventory_art + "drag_handle.png"
            if renpy.loadable(drag_icon):
                add Transform(drag_icon, xysize=(handle_size, handle_size))
            else:
                text "≡" pos (16, 9) size 35 color "#FFF1C1"
        if equipment_is_worn(stack):
            text _("Экипировано"):
                id ("inventory_equipped_" + str(stack[2]))
                pos (10, handle_size + 3 if show_drag_handle else 10)
                size 22
                color "#FFE4A3"
                outlines [(2, "#21152B", 0, 0)]

style nyra_inventory_scrollbar is vscrollbar:
    base_bar Frame(inventory_art + "scrollbar_track.png", 8, 15)
    thumb Transform(inventory_art + "scrollbar_thumb.png", xysize=(32, 102))
    thumb_shadow None
    unscrollable "insensitive"

style inventory_action_button is button:
    background Frame(inventory_art + "slot_idle.png", 22, 22)
    hover_background Frame(inventory_art + "slot_hover.png", 22, 22)
    insensitive_background Transform(Frame(inventory_art + "slot_idle.png", 22, 22), alpha=0.55)
    padding (18, 10)

style inventory_action_button_text is button_text:
    align (0.5, 0.5)
    color "#FFF1C1"
    hover_color "#FFF8E8"
    insensitive_color "#B6A5BF"

style inventory_tab_button is button:
    padding (20, 8)
    background Solid("#482445")
    hover_background Solid("#67365B")
    selected_background Solid("#713865")

style inventory_tab_button_text is button_text:
    color "#E9B2FF"
    selected_color "#FFF1C1"
