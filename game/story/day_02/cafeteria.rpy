define academy_lunch_menu = {
    "bread_with_jam": 2,
    "baked_apple": 3,
    "vegetable_soup": 5,
}
define day_02_aurelia = Character(_("Аурелия Фоксблейд"), image="aurelia")

default day_02_aurelia_met = False
default day_02_aurelia_talked = False

init python:
    def academy_buy_lunch(item_id):
        price = shop_retail_price(academy_lunch_menu[item_id])
        if inventory["gold"] < price:
            return _("Не хватает монет для покупки.")
        if not inventory_add(item_id):
            return _("В сумке нет места для блюда.")
        inventory_spend_gold(price)
        return _("Блюдо добавлено в сумку.")

    def academy_aurelia_at_table():
        return academy_first_school_day() and academy_lunch_is_open()

label academy_cafeteria_buy:
    $ lunch_purchase_feedback = None
    while True:
        call screen academy_cafeteria_shop(lunch_purchase_feedback)
        if not _return:
            jump academy_location
        $ lunch_purchase_feedback = academy_buy_lunch(_return)

label academy_cafeteria_sit:
    if academy_aurelia_at_table() and not day_02_aurelia_met:
        show day01_momo_sprite curious at day01_partner_position
        window auto
        "Девушка за столом убрала белый плащ со свободного стула и подвинулась."
        day_02_aurelia "Вы ищете место? Садитесь к нам. Ой… ко мне. Я забыла, что сегодня обедаю одна."
        day01_momo "Найра, знакомься. Это Святая Аурелия."
        day_02_aurelia "Просто Аурелия, пожалуйста. А то я сейчас разолью чай, и будет неловко за титул."
        nyra "Если что, мы скажем, что это был обряд."
        "Аурелия смущённо улыбнулась и поставила чашку подальше от края."
        $ character_change_friendship("aurelia", "introduction", 15)
        $ day_02_aurelia_met = True
        hide day01_momo_sprite

label academy_cafeteria_table:
    window hide
    call screen academy_cafeteria_table
    if _return == "talk" and academy_aurelia_at_table():
        show screen character_relationship("aurelia")
        $ character_change_friendship("aurelia", "talk", 5)
        call academy_cafeteria_talk from academy_cafeteria_after_talk
        hide screen character_relationship
        $ calendar_advance_hour()
    elif _return in ("profile", "gift") and academy_aurelia_at_table():
        if _return == "profile":
            call screen character_profile("aurelia", in_visit=True)
        if _return == "gift":
            show screen character_relationship("aurelia")
            call character_offer_food("aurelia") from academy_cafeteria_after_food_gift
            hide screen character_relationship
            if _return is not None:
                $ calendar_advance_hour()
    elif _return == "snack" and academy_lunch_is_open():
        call screen academy_cafeteria_food
        if _return and inventory_consume_food(_return):
            $ calendar_advance_hour()
            $ renpy.notify(renpy.translate_string(_("Еда употреблена.")))
    elif _return == "wait":
        jump academy_cafeteria_wait
    else:
        jump academy_location

    if academy_lunch_is_open():
        jump academy_cafeteria_table
    jump academy_location

label academy_cafeteria_talk:
    window auto
    if not day_02_aurelia_talked:
        day_02_aurelia "Как прошёл твой первый урок? Я в первый день держала карту боком и думала, что вход нарисовали на стене."
        nyra "Я боялась перепутать развилки. Оказалось, если найти метку на стене, дальше проще."
        day_02_aurelia "Хорошая мысль. Я бы ещё отмечала путь обратно, пока он свеж в памяти. Если захочешь потренироваться с картой, садись рядом."
        $ day_02_aurelia_talked = True
    else:
        day_02_aurelia "Ты уже решила, куда пойдёшь после занятий? Я обычно остаюсь здесь допить чай, пока в коридоре не станет тише."
        nyra "Посмотрю, хватит ли у меня сил заглянуть на тренировочную площадку."
    return

label academy_cafeteria_wait:
    if academy_lunch_is_open():
        call academy_time_skip(calendar_set_hour, academy_lesson_hours[2][0]) from academy_after_cafeteria_wait
    jump academy_location

screen academy_lunch_wait_button(wait_action, location_panel=False):
    textbutton _("Дождаться следующего занятия"):
        id "academy_lunch_wait"
        style ("location_activity_button" if location_panel else "academy_activity_button")
        action wait_action

screen academy_cafeteria_shop(feedback):
    modal True
    zorder 150
    key "game_menu" action Return(False)
    add "gui/overlay/confirm.png"

    frame:
        align (0.5, 0.5)
        padding (36, 28)
        background Solid("#21152BF5")
        vbox:
            xsize 760
            spacing 18
            text _("Купить обед") size 46 color "#FFF1C1"
            text renpy.translate_string(_("Монеты: {gold}")).format(gold=inventory["gold"]) size 36 color "#E9DCEF"
            for item_id, value in academy_lunch_menu.items():
                $ price = shop_retail_price(value)
                $ dish = renpy.translate_string(item_database[item_id]["name"])
                textbutton renpy.translate_string(_("{dish} · {price} мон.")).format(dish=dish, price=price):
                    id ("academy_buy_" + item_id)
                    style "academy_activity_button"
                    action Return(item_id)
                $ amount = inventory_count(item_id)
                text _("В сумке: [amount]") size 27 color "#E9B2FF"
            if feedback:
                text renpy.translate_string(feedback):
                    id "academy_lunch_feedback"
                    size 32
                    color "#E9DCEF"
            textbutton _("Назад"):
                id "academy_lunch_shop_back"
                style "academy_activity_button"
                action Return(False)

screen academy_cafeteria_table():
    modal True
    zorder 150
    key "game_menu" action Return(False)
    add "gui/overlay/confirm.png"

    frame:
        align (0.5, 0.5)
        padding (36, 28)
        background Solid("#21152BF5")
        vbox:
            xsize 780
            spacing 18
            text "{:02d}:00".format(game_calendar["hour"]) size 36 color "#E9B2FF"
            if academy_aurelia_at_table():
                text _("Аурелия Фоксблейд") size 44 color "#FFF1C1"
                text _("Разговор и угощение занимают по 1 ч.") size 30 color "#E9B2FF"
                textbutton _("Поговорить"):
                    id "academy_lunch_talk"
                    style "academy_activity_button"
                    action Return("talk")
                textbutton _("О персонаже"):
                    id "academy_lunch_profile"
                    style "academy_activity_button"
                    action Return("profile")
                if character_can_act("aurelia", "gift"):
                    textbutton _("Угостить едой"):
                        id "academy_lunch_gift"
                        style "academy_activity_button"
                        action Return("gift")
            if academy_lunch_is_open():
                textbutton _("Перекусить"):
                    id "academy_lunch_snack"
                    style "academy_activity_button"
                    action Return("snack")
                use academy_lunch_wait_button(Return("wait"))
            textbutton _("Встать из-за стола"):
                id "academy_lunch_stand"
                style "academy_activity_button"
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
        add Transform(inventory_art + "inventory_panel.png", xysize=inventory_panel_size)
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
                            background Transform(inventory_art + "slot_idle.png", xysize=(inventory_slot_size, inventory_slot_size))
                            hover_background Transform(inventory_art + "slot_hover.png", xysize=(inventory_slot_size, inventory_slot_size))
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
            style "academy_activity_button"
            action Return(False)
