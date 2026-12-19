screen aurelia_food_donation():
    modal True
    zorder 150
    default portions = {}
    $ available_food = [(item_id, inventory_ingredient_portions(item_id)) for item_id, item in item_database.items()
                        if item.get("edible") and inventory_ingredient_portions(item_id)]
    key "game_menu" action Return(None)
    add "gui/overlay/confirm.png"
    frame:
        align (0.5, 0.5)
        xsize 950
        padding (36, 28)
        background Solid("#21152BF5")
        vbox:
            spacing 18
            text _("Еда для приюта") size 44 color "#FFF1C1"
            $ points = aurelia_food_donation_points(portions)
            text _("Сытость: [points] / [aurelia_food_goal]") size 32
            if not available_food:
                text _("В сумке нет еды.") size 28
            viewport:
                ymaximum 410
                mousewheel True
                draggable True
                scrollbars "vertical"
                vbox:
                    spacing 10
                    for item_id, available in available_food:
                        $ count = portions.get(item_id, 0)
                        $ name = renpy.translate_string(item_database[item_id]["name"])
                        hbox:
                            spacing 16
                            text "{} · +{}".format(name, food_satiety_points(item_id)):
                                xsize 490
                                size 28
                                yalign 0.5
                                substitute False
                            textbutton "−":
                                id ("aurelia_food_less_" + item_id)
                                style "inventory_action_button"
                                sensitive count > 0
                                action SetScreenVariable("portions", dict(portions, **{item_id: count - 1}))
                            text "[count]" size 30 yalign 0.5
                            textbutton "+":
                                id ("aurelia_food_more_" + item_id)
                                style "inventory_action_button"
                                sensitive count < available
                                action SetScreenVariable("portions", dict(portions, **{item_id: count + 1}))
            hbox:
                spacing 20
                textbutton _("Пожертвовать"):
                    id "aurelia_food_confirm"
                    style "inventory_action_button"
                    sensitive points >= aurelia_food_goal
                    action Return({item_id: count for item_id, count in portions.items() if count})
                textbutton _("Назад"):
                    style "inventory_action_button"
                    action Return(None)
