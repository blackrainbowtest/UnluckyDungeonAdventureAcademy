init offset = 5

define academy_shop_buy_stock = (
    ("bread", academy_bread_price),
    ("jam", academy_jam_price),
    *academy_lunch_menu.items(),
    ("health_potion", academy_potion_price),
    ("mana_potion", academy_mana_potion_price),
    ("energy_drink", academy_energy_drink_price),
    ("pickaxe", academy_pickaxe_price),
    ("lockpick", academy_lockpick_price),
)
define academy_shop_sell_stock = (("slime", academy_slime_price), ("copper_ore", academy_ore_price))
define academy_shop_categories = (
    ("all", _("Всё")),
    ("food", _("Еда")),
    ("resource", _("Ресурсы")),
    ("consumable", _("Расходники")),
    ("weapon", _("Оружие")),
)
define academy_shop_buy_icon = inventory_art + "shop_buy.png"

init python:
    def academy_shop_category(item_id):
        item = item_database[item_id]
        if item.get("edible") or item.get("cooking_ingredient"):
            return "food"
        return item["type"]

    def academy_shop_trade(buying, item_id, price):
        gold_before = inventory["gold"]
        trade = academy_buy_item if buying else academy_sell_item
        feedback = trade(item_id, price)
        if inventory["gold"] != gold_before:
            renpy.retain_after_load()
        renpy.set_screen_variable("feedback", feedback, screen="academy_shop")

screen academy_shop():
    modal True
    zorder 150
    key "game_menu" action Return()

    default buying = True
    default category = "all"
    default feedback = None
    default scroll = ui.adjustment()

    $ touch = renpy.variant("touch")
    $ panel_width, panel_height = (2100, 1280) if touch else (1640, 1200)
    $ inset = 74 if touch else 64
    $ list_y = 342 if touch else 304
    $ list_width = panel_width - 2 * inset - 53
    $ list_height = panel_height - list_y - 152
    $ stock = academy_shop_buy_stock if buying else academy_shop_sell_stock
    $ visible_stock = [(item_id, price) for item_id, price in stock if category == "all" or academy_shop_category(item_id) == category]

    add "gui/overlay/confirm.png"

    fixed:
        align (0.5, 0.5)
        xysize (panel_width, panel_height)
        add Frame(inventory_art + "inventory_panel.png", 85, 85)

        text _("Магазин академии") xalign 0.5 ypos 44 size (64 if touch else 56) color "#FFF1C1"
        textbutton "×":
            id "academy_shop_close"
            style "inventory_action_button"
            xalign 1.0
            xoffset -inset
            ypos 36
            xysize ((104, 104) if touch else (80, 80))
            text_size (58 if touch else 48)
            alt _("Закрыть магазин")
            action Return()

        hbox:
            pos (inset, 139 if touch else 126)
            spacing 16
            for buy_tab, title in ((True, _("Купить")), (False, _("Продать"))):
                textbutton renpy.translate_string(title):
                    id ("academy_shop_buy_tab" if buy_tab else "academy_shop_sell_tab")
                    style "inventory_tab_button"
                    ysize (82 if touch else 68)
                    text_size (38 if touch else 32)
                    selected (buying == buy_tab)
                    action [SetScreenVariable("buying", buy_tab), SetScreenVariable("category", "all"),
                            SetScreenVariable("feedback", None),
                            Function(scroll.change, 0)]

        text _("Золото: [inventory['gold']]"):
            id "academy_shop_balance"
            xalign 1.0
            xoffset -inset
            ycenter (180 if touch else 160)
            size (42 if touch else 36)
            color "#FFF1C1"

        hbox:
            pos (inset, 240 if touch else 210)
            spacing 16
            for category_id, title in academy_shop_categories:
                textbutton renpy.translate_string(title):
                    id ("academy_shop_category_" + category_id)
                    style "inventory_tab_button"
                    ysize (80 if touch else 68)
                    text_size (36 if touch else 31)
                    selected (category == category_id)
                    action [SetScreenVariable("category", category_id), SetScreenVariable("feedback", None),
                            Function(scroll.change, 0)]

        viewport:
            id "academy_shop_list"
            pos (inset, list_y)
            xysize (list_width, list_height)
            yadjustment scroll
            mousewheel True
            draggable True

            vbox:
                spacing 14
                for item_id, price in visible_stock:
                    use academy_shop_row(item_id, price, buying, list_width, touch)
                if not visible_stock:
                    text _("В этой категории товаров нет."):
                        id "academy_shop_empty"
                        size (36 if touch else 30)
                        color "#E0C9EB"

        vbar:
            style "nyra_inventory_scrollbar"
            unscrollable "hide"
            pos (inset + list_width + 15, list_y)
            xysize ((38 if touch else 32), list_height)
            value YScrollValue("academy_shop_list")

        if feedback:
            text renpy.translate_string(feedback):
                id "academy_shop_feedback"
                pos (inset, list_y + list_height + 24)
                xmaximum list_width
                size (36 if touch else 30)
                color "#E9B2FF"

screen academy_shop_row(item_id, price, buying, row_width, touch):
    $ icon_size, price_width, button_size = (156, 236, 116) if touch else (124, 185, 94)
    $ details_width = row_width - icon_size - price_width - button_size - 108
    $ trade_label = _("Купить: {item}") if buying else _("Продать: {item}")
    $ item_name = renpy.translate_string(item_database[item_id]["name"])

    frame:
        xsize row_width
        padding (18, 16)
        background Solid("#211228")

        hbox:
            spacing 24
            fixed:
                yalign 0.5
                xysize (icon_size, icon_size)
                add Transform(inventory_art + "slot_idle.png", xysize=(icon_size, icon_size))
                use inventory_slot((item_id, 1), show_drag_handle=False, show_amount=False, slot_size=icon_size)

            vbox:
                yalign 0.5
                xsize details_width
                spacing 8
                use inventory_item_details(item_id, 46 if touch else 38, 34 if touch else 29)
                if not buying:
                    $ amount = inventory_count(item_id)
                    text _("В сумке: [amount]") size (32 if touch else 27) color "#E9B2FF"

            fixed:
                xysize (price_width, button_size)
                yalign 0.5
                text _("[price] зол."):
                    align (0.5, 0.5)
                    size (40 if touch else 34)
                    color "#FFF1C1"

            button:
                id ("academy_shop_" + ("buy_" if buying else "sell_") + item_id)
                style "inventory_action_button"
                xysize (button_size, button_size)
                yalign 0.5
                padding (0, 0)
                alt renpy.translate_string(trade_label).format(item=item_name)
                action Function(academy_shop_trade, buying, item_id, price)
                sensitive (buying or inventory_has(item_id))

                if buying and renpy.loadable(academy_shop_buy_icon):
                    $ symbol_size = button_size * 2 // 3
                    add Transform(academy_shop_buy_icon, xysize=(symbol_size, symbol_size), fit="contain") align (0.5, 0.5)
                else:
                    text ("+" if buying else "−"):
                        style "inventory_action_button_text"
                        size (68 if touch else 56)
