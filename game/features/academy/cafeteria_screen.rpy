screen academy_cafeteria_shop(feedback=None):
    modal True
    zorder 150
    use academy_shop(cafeteria=True, initial_feedback=feedback)

screen cafeteria_action(caption, result, duration=None, primary=False):
    button:
        id ("academy_lunch_" + result)
        style ("modal_primary_button" if primary else "modal_action_button")
        xsize 930
        padding (46, 0)
        action Return(result)
        alt (caption + (" · " + duration if duration else ""))
        fixed:
            ysize (152 if renpy.variant("touch") else 112)
            text caption:
                style "modal_button_text"
                size (39 if renpy.variant("touch") else 35)
                xalign (0.0 if duration else .5)
                xmaximum (640 if duration else 830)
                bold primary
            if duration:
                text duration align (1., .5) color "#FFDE91" size 35 bold True


screen academy_cafeteria_table():
    modal True
    zorder 150
    $ guest = academy_aurelia_at_table()
    $ lunch = academy_lunch_is_open()
    $ topics = guest and room_can_chat("aurelia")
    $ gift = guest and character_can_act("aurelia", "gift")
    $ busy = guest and character_visit_is_busy("aurelia")
    $ hour_cost = renpy.translate_string(_("1 ч."))
    $ columns = 2 if guest and lunch else 1
    $ rows = max(2 + int(topics) + int(gift) if guest else 0, 2 if lunch else 0)
    $ step = 168 if renpy.variant("touch") else 128
    $ footer_y = 326 + rows*step + (80 if lunch and rows == 2 else 0)
    $ table_size = (1130 + (columns-1)*1000, footer_y + step + 34)
    $ heading = renpy.translate_string(_("Столовая")) + "  ·  {:02d}:00".format(game_calendar["hour"])
    use nyra_player_panel(heading, _("Закрыть"), Return(False), table_size, close_id="academy_lunch_close"):
        hbox:
            xalign .5
            ypos 166
            spacing 70
            if guest:
                vbox:
                    spacing 16
                    fixed:
                        xysize (930,120)
                        add character_portrait("aurelia") xysize (112,112) fit "contain" align (.04,.5)
                        text character_name("aurelia") align (.5,.5) color "#FFE0A5" bold True size 44
                        add Solid("#BE925A") xysize (930,2) yalign 1.
                    use cafeteria_action(_("Поговорить"), "talk", None if busy else hour_cost, True)
                    if topics:
                        use cafeteria_action(_("Выбрать тему разговора"), "chat", hour_cost)
                    if gift:
                        use cafeteria_action(_("Угостить едой"), "gift", hour_cost)
                    use cafeteria_action(_("О персонаже"), "profile")
            if lunch:
                $ next_day, start, end, subject = academy_next_lesson()
                vbox:
                    spacing 16
                    fixed:
                        xysize (930,120)
                        text _("Обеденная перемена") align (.5,.5) color "#FFE0A5" bold True size 44
                        add Solid("#BE925A") xysize (930,2) yalign 1.
                    use cafeteria_action(_("Перекусить"), "snack", hour_cost, True)
                    use cafeteria_action(_("Дождаться урока"), "wait", renpy.translate_string(_("до {:02d}:00")).format(start))
                    text (renpy.translate_string(_("Дальше · {}")).format(renpy.translate_string(academy_subject_names[subject]))) xalign .5 yoffset 18 size 34 color "#E3CFFF"
        textbutton _("Встать из-за стола"):
            id "academy_lunch_stand"
            style "modal_action_button"
            xalign .5
            ypos footer_y
            xsize 790
            action Return(False)


screen academy_cafeteria_food():
    modal True
    zorder 150
    key "game_menu" action Return(False)
    add "gui/overlay/confirm.png"

    $ food = [(item_id, inventory_ingredient_portions(item_id)) for item_id, item in item_database.items()
              if item.get("edible") and inventory_has(item_id)]
    fixed:
        align (0.5, 0.5)
        xysize inventory_panel_size
        add Transform(inventory_art + "inventory_panel.webp", xysize=inventory_panel_size)
        text _("Перекусить") xalign 0.5 ypos 70 size 48 color "#FFF1C1"

        if food:
            viewport:
                id "academy_lunch_food_grid"
                pos inventory_grid_pos
                xysize inventory_grid_size
                child_size (inventory_grid_size[0], max(inventory_grid_size[1], ((len(food) + 1) // 2) * inventory_slot_step[1]))
                mousewheel True
                draggable True

                fixed:
                    for index, (item_id, amount) in enumerate(food):
                        button:
                            id ("academy_eat_" + item_id)
                            pos inventory_slot_position(index)
                            xysize (inventory_slot_size, inventory_slot_size)
                            padding (0, 0)
                            background Transform(inventory_art + "slot_idle.webp", xysize=(inventory_slot_size, inventory_slot_size))
                            hover_background Transform(inventory_art + "slot_hover.webp", xysize=(inventory_slot_size, inventory_slot_size))
                            alt renpy.translate_string(item_database[item_id]["name"])
                            action Return(item_id)
                            use inventory_slot((item_id, 1), show_drag_handle=False, amount_label="×{}".format(amount))

            if len(food) > 6:
                vbar:
                    style "nyra_inventory_scrollbar"
                    pos (709, 210)
                    xysize (36, 660)
                    value YScrollValue("academy_lunch_food_grid")
        else:
            text _("В сумке нет еды.") xalign 0.5 ypos 400 size 36 color "#E9DCEF"

        textbutton _("Назад"):
            id "academy_lunch_food_back"
            xalign 0.5
            ypos 942
            style "modal_action_button"
            action Return(False)
