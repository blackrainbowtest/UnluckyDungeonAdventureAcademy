init offset = 5

define academy_shop_buy_stock = (
    ("bread", academy_bread_price),
    ("jam", academy_jam_price),
    *academy_lunch_menu.items(),
    *((item_id, row[1]) for item_id, row in pantry_ingredients.items()),
    *((item_id, kitchen_dishes[item_id][3]) for item_id in (
        "honey_apple", "cheese_toast", "garden_salad", "chicken_broth", "plum_compote",
    )),
    ("health_potion", academy_potion_price),
    ("mana_potion", academy_mana_potion_price),
    ("energy_drink", academy_energy_drink_price),
    ("pickaxe", academy_pickaxe_price),
    ("lockpick", academy_lockpick_price),
    *nyra_equipment_prices.items(),
)
define expedition_shop_buy_stock = tuple((item_id, item_database[item_id]["value"]) for item_id in (
    "gear_bronze_helm", "gear_ranger_boots", "gear_silver_buckler", "gear_azure_rapier", "gear_sapphire_ring",
    "blue_steel_ingot", "silver_wire", "lapis_lazuli",
))
define academy_shop_base_prices = dict(academy_shop_buy_stock)
define academy_shop_categories = (
    ("all", _("Всё")),
    ("food", _("Еда")),
    ("resource", _("Ресурсы")),
    ("consumable", _("Расходники")),
    ("tool", _("Инструменты")),
    ("equipment", _("Экипировка")),
)
define academy_shop_buy_icon = inventory_art + "shop_buy.png"

init python:
    def shop_retail_price(value):
        return (value * 135 + 99) // 100

    def academy_shop_category(item_id):
        item = item_database[item_id]
        if item.get("edible") or item.get("cooking_ingredient"):
            return "food"
        return item["type"]

    def academy_item_value(item_id):
        item = item_database.get(item_id, {})
        values = {"common": 3, "uncommon": 4, "rare": 6, "epic": 10, "legendary": 16}
        return academy_shop_base_prices.get(item_id, item.get("value", values.get(item.get("rarity"), 3)))

    def academy_shop_sale_offer(item_id):
        item = item_database[item_id]
        if item["type"] in ("key", "quest") or not item.get("sellable", True):
            return None
        value = academy_item_value(item_id)
        offers = []
        for index, stack in enumerate(inventory["slots"][inventory_category(item_id)]):
            if not stack or stack[0] != item_id or equipment_is_worn(stack):
                continue
            if equipment_is_unit(stack):
                condition, maximum = equipment_durability(stack), item["durability"]
            elif item.get("uses"):
                condition, maximum = inventory_tool_uses(stack), item["uses"]
            else:
                condition, maximum = 1, 1
            price = max(1, value * 4 * condition // (5 * maximum))
            offers.append((price, index))
        if offers:
            price, index = min(offers)
            return index, price

    def academy_shop_owned_stock():
        ids = dict.fromkeys(stack[0] for category in ("resources", "equipment") for stack in inventory["slots"][category] if stack)
        result = []
        for item_id in ids:
            offer = academy_shop_sale_offer(item_id)
            if offer:
                result.append((item_id, offer[1]))
        return result

    def academy_shop_trade(buying, item_id, price):
        gold_before = inventory["gold"]
        feedback = academy_buy_item(item_id, price) if buying else academy_sell_item(item_id)
        if inventory["gold"] != gold_before:
            renpy.retain_after_load()
        renpy.set_screen_variable("feedback", feedback, screen="academy_shop")

screen academy_shop(expedition=False):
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
    $ shop_title = _("Лавка экспедиций") if expedition else _("Магазин академии")
    $ buy_stock = expedition_shop_buy_stock if expedition else academy_shop_buy_stock
    $ stock = [(item_id, shop_retail_price(value)) for item_id, value in buy_stock] if buying else academy_shop_owned_stock()
    $ visible_stock = [(item_id, price) for item_id, price in stock if category == "all" or academy_shop_category(item_id) == category]

    add "gui/overlay/confirm.png"

    fixed:
        align (0.5, 0.5)
        xysize (panel_width, panel_height)
        add Frame(inventory_art + "inventory_panel.png", 85, 85)

        text shop_title xalign 0.5 ypos 44 size (64 if touch else 56) color "#FFF1C1"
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
    $ amount = inventory_count(item_id)
    $ maximum = item_database[item_id].get("uses")
    $ sale_offer = academy_shop_sale_offer(item_id) if not buying else None
    $ sale_stack = inventory["slots"][inventory_category(item_id)][sale_offer[0]] if sale_offer else None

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
                hbox:
                    spacing 24
                    text _("В сумке: [amount]") id ("academy_shop_owned_" + item_id) size (32 if touch else 27) color "#E9B2FF"
                    if maximum:
                        $ uses = inventory_tool_uses(sale_stack) if sale_stack else maximum
                        text _("Использований: [uses]/[maximum]") id ("academy_shop_uses_" + item_id) size (32 if touch else 27) color "#FFD992"
                    elif equipment_is_unit(sale_stack):
                        $ condition_text = renpy.translate_string(_("Прочность · {now}/{maximum}")).format(now=equipment_durability(sale_stack), maximum=equipment_max_durability(sale_stack))
                        text condition_text size (32 if touch else 27) color "#FFD992"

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
                sensitive (buying or sale_offer is not None)

                if buying and renpy.loadable(academy_shop_buy_icon):
                    $ symbol_size = button_size * 2 // 3
                    add Transform(academy_shop_buy_icon, xysize=(symbol_size, symbol_size), fit="contain") align (0.5, 0.5)
                else:
                    text ("+" if buying else "−"):
                        style "inventory_action_button_text"
                        size (68 if touch else 56)
