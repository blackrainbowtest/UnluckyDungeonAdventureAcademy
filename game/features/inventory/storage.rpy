default bedroom_stacks = []

init python:
    import renpy.pygame as bag_events

    def storage_here():
        return (world_state.get("current_location")=="dormitory_5" and player.get("room_access")
                and squad_battle is None and training_run is None and starter_cave_run is None)

    def bag_movable(stack):
        return stack and not equipment_is_worn(stack) and inventory_category(stack[0]) not in ("quest","keys")

    def bag_toggle(sheet,tab,index):
        slots = inventory["slots"][tab]
        if not 0<=index<len(slots) or not bag_movable(slots[index]):
            return
        batch = sheet.setdefault("batch",{})
        key = (tab,index)
        if key in batch:
            del batch[key]
            action_cue("cancel")
        else:
            batch[key] = slots[index]
            action_cue("confirm")
        sheet["inventory_selected"] = None

    def bag_transfer(sheet,selected,discard=False):
        if discard and any(item_protected(s) for s in selected.values()):
            renpy.notify(_("Сначала снимите защиту с предмета."))
            return
        if squad_battle is not None or (not discard and not storage_here()):
            return
        for (tab,i),stack in selected.items():
            slots = inventory["slots"][tab]
            if not 0<=i<len(slots) or slots[i]!=stack or not bag_movable(stack):
                renpy.notify(_("Содержимое изменилось. Выбери предметы заново."))
                action_cue("error")
                sheet.pop("batch",None)
                return
        for (tab,i),stack in selected.items():
            slots = inventory["slots"][tab]
            if discard:
                inventory_remove_at(slots,i,stack[1])
            else:
                _inventory_place(bedroom_stacks,stack[0],stack[1],item_database[stack[0]]["max_stack"],None,stack[2:])
                slots[i] = None
        sheet["inventory_selected"] = None
        sheet.pop("batch",None)
        renpy.retain_after_load()

    def withdraw_stack(i,stack):
        if not storage_here() or not 0<=i<len(bedroom_stacks) or bedroom_stacks[i]!=stack:
            return
        tab = inventory_category(stack[0])
        slots = inventory["slots"][tab]
        draft = slots[:]
        if not _inventory_place(draft,stack[0],stack[1],item_database[stack[0]]["max_stack"],inventory_capacity(tab),stack[2:]):
            renpy.notify(_("В сумке нет места для всей стопки."))
            return
        slots[:] = draft
        bedroom_stacks.pop(i)
        if equipment_is_unit(stack):
            squad_offer_drop(stack[2])
        renpy.hide_screen("storage_details")
        renpy.retain_after_load()

    def storage_resources():
        result = {}
        for i, stack in enumerate(inventory["slots"]["resources"]):
            if not stack:
                continue
            item = item_database[stack[0]]
            if (item.get("type") == "resource" and not item.get("cooking_ingredient")
                    and not item.get("uses") and not battle_consumable(stack[0])
                    and stack[0] != "spoiled_food" and bag_movable(stack)):
                result[("resources", i)] = stack
        return result

    def store_resources(sheet):
        if not storage_here() or sheet.get("batch") or sheet.get("inventory_selected") is not None:
            return
        selected = storage_resources()
        if selected:
            bag_transfer(sheet, selected)
            action_cue("bag_close")
            renpy.notify(renpy.translate_string(_("На склад перенесено предметов — {}")).format(
                sum(stack[1] for stack in selected.values())))

    def storage_rows(tab, field, descending):
        rows = [(i, stack) for i, stack in enumerate(bedroom_stacks) if inventory_category(stack[0]) == tab]
        return sorted(rows, key=lambda row: inventory_sort_key(row[1], field), reverse=descending)

    class BagHold(renpy.Displayable):
        def __init__(self,sheet,tab,index,side,handle):
            super().__init__()
            self.params = (sheet,tab,index)
            self.side,self.handle = side,handle
            self.press = None

        def render(self,width,height,st,at):
            return renpy.Render(self.side,self.side)

        def event(self,ev,x,y,st):
            if ev.type==bag_events.MOUSEBUTTONDOWN and ev.button==1:
                if 0<=x<self.side and 0<=y<self.side and max(x,y)>=self.handle:
                    self.press = (x,y,st)
                    renpy.timeout(.5)
            elif self.press:
                px,py,start = self.press
                if ev.type==bag_events.MOUSEBUTTONUP or abs(x-px)+abs(y-py)>18:
                    self.press = None
                elif st-start>=.5:
                    self.press = None
                    renpy.display.interface.after_longpress()
                    bag_toggle(*self.params)
                    renpy.restart_interaction()
                    raise renpy.IgnoreEvent()
                else:
                    renpy.timeout(.5-(st-start))

screen bedroom_storage():
    modal True
    zorder 172
    default tab = "resources" if any(inventory_category(s[0]) == "resources" for s in bedroom_stacks) or not bedroom_stacks else "equipment"
    default field = "name"
    default descending = False
    $ touch = renpy.variant("touch")
    $ cols, side, gap = (6, 300, 22) if touch else (7, 250, 20)
    $ width = cols * (side + gap) - gap
    $ rows = storage_rows(tab, field, descending)
    $ count = len(rows)
    $ cells = max(cols * 3, ((count + cols - 1) // cols) * cols)
    use nyra_player_panel(_("Склад Найры · ∞"), _("Закрыть"), Hide("bedroom_storage"), (2180,1330), "storage_close"):
        hbox:
            pos (118,150)
            spacing 16
            for category, title in inventory_tabs:
                if category in ("resources", "equipment"):
                    button:
                        id ("storage_tab_" + category)
                        style "inventory_tab_button"
                        ysize 82
                        selected tab == category
                        action SetScreenVariable("tab", category)
                        use inventory_control_caption("tab_" + category, title, 32, "inventory_tab_button_text")
        textbutton _("Открыть сумку"):
            pos (2050,150)
            xanchor 1.
            style "inventory_action_button"
            ysize 82
            action [Hide("bedroom_storage"), Show("nyra_character_sheet", initial_tab="inventory")]

        vpgrid:
            id ("storage_grid_" + tab)
            cols cols
            spacing gap
            pos (118,255)
            xysize (width,910)
            mousewheel True
            draggable True
            for n in range(cells):
                $ i, stack = rows[n] if n < count else (None, None)
                button:
                    id ("storage_item_" + str(n))
                    xysize (side,side)
                    padding (0,0)
                    background Transform(inventory_art+"slot_idle.webp", xysize=(side,side))
                    hover_background Transform(inventory_art+"slot_hover.webp", xysize=(side,side))
                    action (Show("storage_details", index=i, stack=stack) if stack else None)
                    fixed:
                        use inventory_slot(stack, show_drag_handle=False, slot_size=side, rarity_tint=True)
        if (cells // cols) * (side+gap) - gap > 910:
            vbar:
                style "nyra_inventory_scrollbar"
                pos (118+width+18,255)
                xysize (40,910)
                value YScrollValue("storage_grid_"+tab)
        hbox:
            pos (118,1185)
            spacing 12
            for key, title in (("name", _("По имени")), ("price", _("По цене")), ("quantity", _("По количеству"))):
                button:
                    id ("storage_sort_" + key)
                    style "inventory_action_button"
                    selected field == key
                    action SetScreenVariable("field", key)
                    use inventory_control_caption("sort_" + key, title, 30)
            button:
                id "storage_direction"
                style "inventory_action_button"
                action SetScreenVariable("descending", not descending)
                use inventory_control_caption("sort_descending" if descending else "sort_ascending", "↓" if descending else "↑", 30)
        text "[count] / ∞" pos (2050,1195) xanchor 1. size 40 color "#FFF1C1"

screen storage_details(index, stack):
    modal True
    zorder 173
    $ item_id = stack[0]
    use nyra_player_panel(_("Предмет"), _("Закрыть"), Hide("storage_details"), (1250,960), "storage_detail_close"):
        fixed:
            pos (85,175)
            xysize (190,190)
            use inventory_slot(stack, show_drag_handle=False, slot_size=190, rarity_tint=True)
        viewport:
            pos (305,175)
            xysize (845,535)
            mousewheel True
            draggable True
            scrollbars "vertical"
            vbox:
                spacing 16
                use item_card(item_id,790,stack,protect=True)
        textbutton _("Забрать стопку"):
            id "storage_take"
            style "modal_primary_button"
            xalign .5
            ypos 765
            action Function(withdraw_stack,index,stack)

screen bag_operations(sheet,selection,detail=False):
    $ diameter = 130 if renpy.variant("touch") else 88
    $ icon_size = int(diameter * .6) if detail else 62
    hbox:
        spacing (28 if detail else 20)
        yalign .5
        if storage_here():
            if detail:
                button:
                    style "modal_close_button"
                    alt _("На склад")
                    action Function(bag_transfer,sheet,selection)
                    add "images/ui/inventory/store_stack.svg" xysize (icon_size,icon_size) align (.5,.5)
            else:
                textbutton _("На склад") style "modal_button" yalign .5 action Function(bag_transfer,sheet,selection)
        button:
            style ("modal_close_button" if detail else "academy_danger")
            alt _("Выбросить")
            sensitive not any(item_protected(s) for s in selection.values())
            xysize ((diameter,diameter) if detail else (108,92))
            action Confirm(renpy.translate_string(_("Выбросить стопки ({}) целиком? Предметы будут безвозвратно утрачены.")).format(len(selection)),Function(bag_transfer,sheet,selection,True))
            add "images/ui/inventory/trash.svg" xysize (icon_size,icon_size) align (.5,.5)
