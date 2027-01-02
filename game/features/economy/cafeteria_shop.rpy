define academy_lunch_menu = {
    **{dish: kitchen_dish_values[dish] for dish in ("bread_with_jam", "baked_apple", "vegetable_soup")},
    "apple": 2,
    "bread": 2,
}

init python:
    def academy_buy_lunch(item_id):
        price = shop_retail_price(academy_lunch_menu[item_id])
        if inventory["gold"] < price:
            return _("Не хватает монет для покупки.")
        if not inventory_add(item_id):
            return _("В сумке нет места для блюда.")
        inventory_spend_gold(price)
        return _("Блюдо добавлено в сумку.")


default academy_free_lunch_day = None

init python:
    def academy_can_take_free_lunch():
        return academy_free_lunch_day != calendar_elapsed_days()

    def academy_take_free_lunch(tutorial=False):
        global academy_free_lunch_day
        if not academy_can_take_free_lunch():
            return _("Сегодня ты уже получила бесплатный обед.")
        if not inventory_add("student_lunch", allow_overflow=tutorial):
            return _("В сумке нет места для блюда.")
        academy_free_lunch_day = calendar_elapsed_days()
        return _("Блюдо добавлено в сумку.")

default cook_gift_day = None

init python:
    def cook_can_help():
        return (satiety_value() < auto_meal_threshold and nyra_low_satiety_since is not None
                and calendar_elapsed_days()*24 + game_calendar["hour"] - nyra_low_satiety_since >= 2
                and cook_gift_day != calendar_elapsed_days() and not momo_morning_stage)

    def academy_cafeteria_shop_trade(item_id):
        global cook_gift_day
        gift = item_id == "cook_gift"
        if gift:
            if not cook_can_help():
                return
            if not inventory_add("vegetable_soup"):
                renpy.set_screen_variable("feedback", _("Освободи местечко в сумке. Я придержу для тебя суп."))
                return
            cook_gift_day = calendar_elapsed_days()
            message = _("Суп в сумке, а ложка в кармашке. Только поешь, пока горячий!")
        else:
            before = inventory_count(item_id)
            message = academy_take_free_lunch() if item_id == "student_lunch" else academy_buy_lunch(item_id)
            if inventory_count(item_id) == before:
                renpy.set_screen_variable("feedback", message)
                return
        renpy.set_screen_variable("feedback", message)
        renpy.set_screen_variable("serving", True)

transform cook_waiting:
    subpixel True
    align (.5,1.)
    ease 2.2 yzoom 1.008
    ease 2.2 yzoom 1.
    repeat

transform cook_serving:
    subpixel True
    align (.5, .5)
    zoom 1.04
    alpha 0.
    easeout .22 alpha 1. zoom 1.
    ease .65 zoom 1.035
    ease .55 zoom 1.

screen cafeteria_counter(title, stock, feedback, guided, serving):
    $ offer = not guided and cook_can_help()
    $ free = academy_can_take_free_lunch()
    $ line = _("Погоди, это у тебя так живот урчит? Держи суп, за мой счёт!") if offer else _("Горячий обед для студентов — раз в день за счёт академии. Бери, пока не остыло!") if free else _("Если Момо спросит, последнюю булочку я не видела. А ты что будешь?")
    add "gui/overlay/confirm.png"
    fixed:
        pos (60,50)
        xysize (2440,1340)
        add opaque_panel
        fixed:
            pos (72,76)
            xysize (708,884)
            add Solid("#CC995C")
            fixed:
                pos (4,4)
                xysize (700,876)
                clipping True
                add "images/ui/shop/cook.webp" xysize (700,876) at cook_waiting
                if serving or offer:
                    add "images/ui/shop/cook_serve.webp" xysize (700,876) at cook_serving
        frame:
            pos (72,980)
            xysize (708,280)
            padding (38,30)
            background Frame("images/ui/shelter/brass.svg",44,42)
            text renpy.translate_string(feedback or line) id "academy_shop_feedback" size 34 color "#FFE8BC" align (.5,.5) text_align .5
        text title pos (822,56) size 48 bold True color "#FFE8B2"
        hbox:
            pos (2190,90)
            anchor (1.,.5)
            spacing 12
            add "images/ui/treasure/coin.svg" xysize (54,54)
            text str(inventory["gold"]) id "academy_shop_balance" size 44 color "#FFDA84" bold True yalign .5
        textbutton "×":
            id "academy_shop_close"
            style "modal_close_button"
            pos (2240,38)
            alt _("Закрыть магазин")
            action (Function(tutorial_focus_miss, "academy_shop", "academy_buy_student_lunch") if guided else Return())
        $ fullness = satiety_value()
        text _("Сытость Найры · [fullness]%") pos (825,185) size 36 color ("#FFA49B" if fullness < auto_meal_threshold else "#FFE8BC")
        if offer:
            button:
                id "cook_gift"
                style "academy_primary"
                pos (1480,148)
                xysize (820,110)
                padding (0,0)
                action Function(academy_cafeteria_shop_trade,"cook_gift")
                text _("Взять суп в подарок") align (.5,.5) size 36 bold True color "#FFEDBD"
        grid 3 2:
            id "academy_shop_list"
            pos (822,290)
            spacing 24
            for key,price in [("student_lunch",0)] + stock:
                $ daily = key=="student_lunch"
                $ name = renpy.translate_string(item_database[key]["name"])
                $ points = food_satiety_points(key)
                $ amount = inventory_count(key)
                fixed:
                    xysize (480,462)
                    add Frame(inventory_art+"slot_idle.webp",24,24) xysize (480,338)
                    fixed:
                        xysize (184,184)
                        xalign .5
                        ypos 8
                        use inventory_slot((key,1),show_drag_handle=False,show_amount=False,slot_size=184,rarity_tint=True)
                    add "images/ui/hud/hud_icon_inventory.webp" pos (18,18) xysize (48,48) fit "contain"
                    text str(amount) id ("academy_shop_owned_"+key) xcenter 42 ypos 70 size 28 color "#E4DBFF"
                    text name xalign .5 ycenter 232 xmaximum 450 size 34 text_align .5 color "#FFF1C1" bold True
                    text _("Сытость +[points]%") xalign .5 ycenter 302 size 30 color "#9DE8BE"
                    if not guided:
                        button:
                            id ("cafeteria_details_"+key)
                            xysize (480,338)
                            background None
                            hover_background Solid("#FFDC7715")
                            alt name
                            action Show("cafeteria_details", dish=key)
                    button:
                        id ("academy_buy_"+key)
                        pos (0,344)
                        xysize (480,118)
                        style ("academy_primary" if daily or price<=inventory["gold"] else "academy_secondary")
                        padding (0,0)
                        sensitive (not daily or free)
                        alt renpy.translate_string(_("Купить: {item}")).format(item=name)
                        if guided and daily:
                            action [Function(academy_take_free_lunch,tutorial=True),Return(True)]
                        elif guided:
                            action Function(tutorial_focus_miss,"academy_shop","academy_buy_student_lunch")
                        else:
                            action Function(shop_pay,academy_cafeteria_shop_trade,key)
                        if daily:
                            text (_("Бесплатно") if free else _("Получено")) align (.5,.5) size 36 color ("#FFEDBD" if free else "#B8ADC6") bold True
                            if guided:
                                use tutorial_marker(240,59)
                        else:
                            hbox:
                                align (.5,.5)
                                spacing 12
                                add "images/ui/treasure/coin.svg" xysize (46,46)
                                text str(price) yalign .5 size 37 bold True color ("#FFEDBD" if price<=inventory["gold"] else "#FFB59E")
    if serving:
        timer 1.8 action SetScreenVariable("serving",False)


screen cafeteria_details(dish):
    modal True
    zorder 178
    $ close = Hide("cafeteria_details")
    key "game_menu" action close
    use nyra_player_panel(_("Столовая академии"), _("Закрыть"), close, (1330,730), close_id="cafeteria_details_close"):
        hbox:
            pos (86,195)
            spacing 44
            fixed:
                xysize (240,240)
                use inventory_slot((dish,1),show_drag_handle=False,show_amount=False,slot_size=240,rarity_tint=True)
            vbox:
                xsize 860
                use inventory_item_details(dish,44,34)
