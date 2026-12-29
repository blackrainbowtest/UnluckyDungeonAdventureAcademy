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
        renpy.retain_after_load()

    def chest_group(stack):
        item = item_database[stack[0]]
        if equipment_is_unit(stack):
            return "gear"
        if stack[0] in squad_potion_actions or stack[0] in tonic_items or stack[0] in ("health_potion","mana_potion","energy_drink"):
            return "potion"
        return "food" if item.get("edible") else "other"

    def chest_order(stack,order):
        if order==1:
            return -stack[1]
        if order==2:
            return -academy_item_value(stack[0])
        return forge_item_name(stack[0]).casefold()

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
    default order = 0
    default opened = "gear"
    use nyra_player_panel(_("Склад Найры · ∞"),_("Закрыть"),Hide("bedroom_storage"),(1750,1230)):
        vbox:
            pos (110,150)
            spacing 22
            hbox:
                spacing 18
                for i,label in enumerate((_("Название"),_("Количество"),_("Цена"))):
                    textbutton label style "modal_button" selected (order==i) action SetScreenVariable("order",i)
                textbutton _("Открыть сумку") style "modal_button" action [Hide("bedroom_storage"),Show("nyra_character_sheet",initial_tab="inventory")]
            hbox:
                viewport:
                    id "storage_scroll"
                    xysize (1496,870)
                    mousewheel True
                    draggable True
                    vbox:
                        spacing 12
                        for group,title in (("gear",_("Экипировка")),("food",_("Еда")),("potion",_("Зелья")),("other",_("Материалы и инструменты"))):
                            $ rows = sorted([(chest_order(stack,order),i,stack) for i,stack in enumerate(bedroom_stacks) if chest_group(stack)==group])
                            textbutton "{}   {}   ·   {}".format("▼" if opened==group else "▶",title,len(rows)) style "modal_button" xsize 1460 action SetScreenVariable("opened",None if opened==group else group)
                            if opened==group:
                                for sort_key,i,stack in rows:
                                    hbox:
                                        spacing 22
                                        fixed:
                                            xysize (110,110)
                                            use inventory_slot(stack,False,False,110)
                                        text forge_item_name(stack[0]) size 31 xsize 660 yalign .5
                                        text "×{}".format(stack[1]) size 30 xsize 145 yalign .5
                                        textbutton _("Забрать") style "modal_button" yalign .5 action Function(withdraw_stack,i,stack)
                vbar value YScrollValue("storage_scroll") style "nyra_inventory_scrollbar" xysize (34,870) unscrollable "hide"

screen bag_operations(sheet,selection):
    hbox:
        spacing 20
        if storage_here():
            textbutton _("На склад") style "modal_button" yalign .5 action Function(bag_transfer,sheet,selection)
        button:
            style "modal_button"
            alt _("Выбросить")
            xysize (108,92)
            action Confirm(renpy.translate_string(_("Выбросить стопки ({}) целиком? Предметы будут безвозвратно утрачены.")).format(len(selection)),Function(bag_transfer,sheet,selection,True))
            add "images/ui/inventory/trash.svg" xysize (62,62) align (.5,.5)
