define inventory_art = "images/ui/inventory/"
define inventory_panel_size = (800, 1200)
define inventory_grid_pos = (104, 210)
define inventory_grid_size = (592, 660)
define inventory_slot_size = 210
define inventory_slot_step = (264, 220)
define inventory_drag_handle_size = 64

init python:
    def inventory_slot_position(index):
        return (50 + index % 2 * inventory_slot_step[0], index // 2 * inventory_slot_step[1])

    def inventory_finish_drag(drags, drop):
        source = drags[0]
        category, source_index = source.drag_name
        pointer_x = source.x + source.grab_x
        pointer_y = source.y + source.grab_y
        source.snap(*inventory_slot_position(source_index))
        if drop is None or drop.drag_name[0] != category:
            return

        viewport = renpy.get_displayable("nyra_inventory", "inventory_grid_" + category)
        if viewport is None:
            return
        visible_y = pointer_y - viewport.yadjustment.value
        if not (0 <= pointer_x < inventory_grid_size[0] and 0 <= visible_y < inventory_grid_size[1]):
            return

        target_index = drop.drag_name[1]
        if inventory_move(category, source_index, target_index):
            renpy.retain_after_load()
            renpy.set_screen_variable("selected", target_index, screen="nyra_inventory")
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

    def inventory_eat_food(item_id, finish_tutorial=False):
        if inventory_consume_food(item_id):
            if finish_tutorial:
                return True
            renpy.retain_after_load()
            renpy.notify(_("Еда употреблена."))

screen nyra_inventory(tutorial_food=None):
    modal True
    zorder 150
    $ close_inventory = Return(False) if tutorial_food else Hide("nyra_inventory")
    key "game_menu" action close_inventory

    default tab = "resources"
    default selected = None

    $ touch = renpy.variant("touch")
    $ slots = inventory["slots"][tab]
    $ cell_count = inventory_visible_slot_count(tab)
    $ selected_stack = slots[selected] if selected is not None and selected < len(slots) else None
    $ item = item_database.get(selected_stack[0], {}) if selected_stack else {}

    add "gui/overlay/confirm.png"

    # Leave the panel and its drag area outside the dismissal hitboxes.
    $ panel_width, panel_height = inventory_panel_size
    $ side_margin = (config.screen_width - panel_width) // 2
    $ top_margin = (config.screen_height - panel_height) // 2
    for x, y, width, height in (
        (0, 0, config.screen_width, top_margin),
        (0, top_margin + panel_height, config.screen_width, top_margin),
        (0, top_margin, side_margin, panel_height),
        (side_margin + panel_width, top_margin, side_margin, panel_height),
    ):
        button:
            pos (x, y)
            xysize (width, height)
            background None
            keyboard_focus False
            action close_inventory

    fixed:
        align (0.5, 0.5)
        xysize inventory_panel_size
        add Transform(inventory_art + "inventory_panel.png", xysize=inventory_panel_size)

        text _("Инвентарь") xalign 0.5 ypos 47 size 56 color "#FFF1C1"
        textbutton "×":
            pos (698, 36)
            xysize (64, 70)
            text_size 52
            alt _("Закрыть инвентарь")
            action close_inventory

        hbox:
            xalign 0.5
            ypos 131
            spacing 12

            for category, title in inventory_tabs:
                textbutton title:
                    ysize 64
                    padding (15, 4)
                    text_size 31
                    text_color "#E9B2FF"
                    text_selected_color "#FFF1C1"
                    background Solid("#482445")
                    hover_background Solid("#67365B")
                    selected_background Solid("#713865")
                    selected (tab == category)
                    action [
                        SetScreenVariable("tab", category),
                        SetScreenVariable("selected", None),
                    ]

        viewport:
            id ("inventory_grid_" + tab)
            pos inventory_grid_pos
            xysize inventory_grid_size
            child_size (inventory_grid_size[0], max(inventory_grid_size[1], ((cell_count + 1) // 2) * inventory_slot_step[1]))
            mousewheel True
            draggable True

            draggroup:
                for index in range(cell_count):
                    $ stack = slots[index] if index < len(slots) else None

                    drag:
                        drag_name (tab, index)
                        pos inventory_slot_position(index)
                        draggable (stack is not None)
                        droppable True
                        drag_offscreen True
                        drag_handle ((0, 0, inventory_drag_handle_size, inventory_drag_handle_size) if stack else (0.0, 0.0, 1.0, 1.0))
                        mouse_drop True
                        clicked SetScreenVariable("selected", index)
                        dragged inventory_finish_drag

                        window:
                            xysize (inventory_slot_size, inventory_slot_size)
                            padding (0, 0)
                            background Transform(inventory_art + ("slot_hover.png" if index == selected else "slot_idle.png"), xysize=(inventory_slot_size, inventory_slot_size))
                            hover_background Transform(inventory_art + "slot_hover.png", xysize=(inventory_slot_size, inventory_slot_size))

                            fixed:
                                use inventory_slot(stack)

                                # Reserve the icon for moving the item. The rest
                                # of the slot lets the viewport claim a swipe.
                                if stack:
                                    button:
                                        id ("inventory_select_%s_%d" % (tab, index))
                                        ypos inventory_drag_handle_size
                                        xysize (inventory_slot_size, inventory_slot_size - inventory_drag_handle_size)
                                        background None
                                        action SetScreenVariable("selected", index)

                                    button:
                                        xpos inventory_drag_handle_size
                                        xysize (inventory_slot_size - inventory_drag_handle_size, inventory_drag_handle_size)
                                        background None
                                        keyboard_focus False
                                        action SetScreenVariable("selected", index)

        vbar:
            style "nyra_inventory_scrollbar"
            pos (709, 210)
            xysize (36, 660)
            value YScrollValue("inventory_grid_" + tab)

        vbox:
            pos (79, 891)
            xsize 642
            spacing 10

            if selected_stack:
                text item.get("name", selected_stack[0]) size 36 color "#FFF1C1" substitute False
                if item.get("description"):
                    text item["description"] size 28 color "#E0C9EB"
                if selected_stack[0] == "energy_drink":
                    text _("Использовано за день: [nyra_energy['drinks']]/[energy_drink_daily_limit]") size 28 color "#E0C9EB"
                    textbutton _("Выпить"):
                        text_size 32
                        yminimum 62
                        action Function(inventory_drink_action)
                        sensitive energy_can_use_drink()
                elif selected_stack[0] == "health_potion":
                    textbutton _("Выпить"):
                        text_size 32
                        yminimum 62
                        action Function(inventory_health_potion_action)
                        sensitive health_potion_can_use()
                elif selected_stack[0] == "mana_potion":
                    textbutton _("Выпить"):
                        text_size 32
                        yminimum 62
                        action Function(inventory_mana_potion_action)
                        sensitive mana_potion_can_use()
                elif item.get("edible"):
                    textbutton _("Употребить"):
                        text_size 32
                        yminimum 62
                        action Function(inventory_eat_food, selected_stack[0], selected_stack[0] == tutorial_food)
            elif tab == "resources":
                $ occupied = sum(stack is not None for stack in slots)
                text _("Занято слотов: [occupied]/[inventory_resource_slots]") size 30 color "#E0C9EB"
            if not selected_stack:
                if touch:
                    text _("Смахните список для прокрутки. Перетаскивайте за значок в углу.") size 27 color "#E0C9EB"
                else:
                    text _("Потяните список для прокрутки, а предмет — за значок в углу.") size 27 color "#E0C9EB"

screen inventory_slot(stack, show_drag_handle=True, show_amount=True):
    if stack:
        $ item_id, amount = stack
        $ item = item_database.get(item_id, {})
        $ icon = next((path for path in item.get("icons", {}).values() if renpy.loadable(path)), None)
        if icon:
            add Transform(icon, xysize=(135, 135), fit="contain") align (0.5, 0.5)
        else:
            text item.get("name", item_id):
                align (0.5, 0.5)
                xsize 174
                text_align 0.5
                size 25
                color "#FFF1C1"
                substitute False

        if show_amount:
            text str(amount):
                align (1.0, 1.0)
                offset (-15, -12)
                size 35
                color "#FFF1C1"
                outlines [(2, "#21152B", 0, 0)]

        if show_drag_handle:
            $ drag_icon = inventory_art + "drag_handle.png"
            if renpy.loadable(drag_icon):
                add Transform(drag_icon, xysize=(inventory_drag_handle_size, inventory_drag_handle_size))
            else:
                text "≡" pos (16, 9) size 35 color "#FFF1C1"

style nyra_inventory_scrollbar is vscrollbar:
    base_bar Transform(inventory_art + "scrollbar_track.png", xysize=(36, 660))
    thumb Transform(inventory_art + "scrollbar_thumb.png", xysize=(32, 102))
    thumb_shadow None
    unscrollable "insensitive"
