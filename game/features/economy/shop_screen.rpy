init offset = 5

define academy_shop_buy_icon = inventory_art + "shop_buy.webp"

screen shop_purchase_summary(items, prices, total, confirm_id, buy_action, back_action):
    vbox:
        align (0.5, 0.5)
        xsize 980
        spacing 16
        text _("Подтвердить покупку") size 48 color "#FFF1C1"
        add Solid("#BC8C55") xysize (980, 3)
        $ list_height = min(620, max(128, len(items) * 128))
        hbox:
            spacing 16
            viewport:
                id "purchase_rows"
                xysize (930, list_height)
                mousewheel True
                draggable True
                vbox:
                    spacing 10
                    for item_id, quantity in items.items():
                        $ price = prices[item_id]
                        frame:
                            xsize 918
                            padding (14, 6)
                            background Solid("#211228")
                            hbox:
                                spacing 18
                                fixed:
                                    yalign 0.5
                                    xysize (80, 80)
                                    use inventory_slot((item_id, 1), show_drag_handle=False, show_amount=False, slot_size=80, rarity_tint=True)
                                vbox:
                                    yalign 0.5
                                    xsize 474
                                    text renpy.translate_string(item_database[item_id]["name"]) size 31 color "#FFF1C1"
                                    $ rank, color = item_rarity(item_id)
                                    text rank size 24 color color
                                text _("[quantity] × [price] зол.") yalign 0.5 xsize 275 text_align 1.0 size 31 color "#FFD381"
            vbar:
                style "nyra_inventory_scrollbar"
                xysize (32, list_height)
                value YScrollValue("purchase_rows")
                unscrollable "hide"
        frame:
            xfill True
            padding (22, 12)
            background modal_surface("#261638", "#946D46", "#F1D496")
            hbox:
                spacing 16
                add Transform("images/ui/treasure/coin.svg", xysize=(58,58), fit="contain") yalign .5
                text _("Итого: [total] зол. · В сумке: [inventory['gold']]"):
                    id "purchase_total"
                    size 36
                    bold True
                    yalign .5
                    xmaximum 850
                    color ("#FFD381" if inventory["gold"] >= total else "#FF949C")
        hbox:
            spacing 18
            textbutton _("Купить"):
                id confirm_id
                style "modal_primary_button"
                xsize 475
                sensitive (inventory["gold"] >= total)
                action buy_action
            textbutton _("Назад"):
                id "shop_quote_back"
                style "modal_action_button"
                xsize 475
                action back_action

screen shop_purchase_dialog(items, prices, total, confirm_id, purchase):
    modal True
    zorder 185
    $ back = Hide("shop_purchase_dialog")
    key "game_menu" action back
    add "gui/overlay/confirm.png"
    fixed:
        align (0.5, 0.5)
        xysize (1140, min(1140, max(630, 502 + 128 * len(items))))
        add opaque_panel
        use shop_purchase_summary(items, prices, total, confirm_id, [purchase, back], back)

screen academy_shop(expedition=False, cafeteria=False, initial_feedback=None, guided_lunch=False, forge_vendor=False, morvel=False):
    if not (cafeteria or forge_vendor or morvel):
        on "show" action Function(shop_audio, True, _update_screens=False)
        on "hide" action Function(shop_audio, False, _update_screens=False)
        on "replaced" action Function(shop_audio, False, _update_screens=False)
    modal True
    zorder 150
    key "game_menu" action (Function(tutorial_focus_miss, "academy_shop", "academy_buy_student_lunch") if guided_lunch else Return())

    default buying = True
    default opening_category = shop_initial_category(forge_vendor, morvel)
    default category = opening_category
    default feedback = initial_feedback
    default scroll = ui.adjustment()

    $ touch = renpy.variant("touch")
    $ panel_width, panel_height = (2100, 1280) if touch else (1640, 1200)
    $ inset = 74 if touch else 64
    $ list_y = 342 if touch else 304
    $ list_width = panel_width - 2 * inset - 53
    $ list_height = panel_height - list_y - 152
    $ shop_title = _("Припасы Морвель") if morvel else _("Припасы Айронклад") if forge_vendor else _("Столовая академии") if cafeteria else _("Лавка экспедиций") if expedition else _("Магазин академии")
    $ market = None if cafeteria or forge_vendor else "expedition" if expedition else "academy"
    if forge_vendor:
        $ tools_tab = category != "materials"
        if morvel:
            $ visible_stock = [(key, data[1]) for key,data in alchemy_tools.items()] if tools_tab else [(key,row["price"]) for key,row in market_stock["morvel"]["rows"].items() if row["left"]]
        else:
            $ visible_stock = [(tool, shop_retail_price(value)) for tool, (_, value) in forge_tools.items()] if tools_tab else [(material, forge_material_buy_price(material)) for material in forge_supply_ids if market_supply(material,("forge",))]
    else:
        $ buy_stock = academy_lunch_menu.items() if cafeteria else expedition_shop_buy_stock if expedition else academy_shop_buy_stock
        $ stock = [(item_id, shop_retail_price(value)) for item_id, value in buy_stock] if buying else academy_shop_owned_stock()
        if market and buying:
            $ stock = [(k,v["price"]) for k,v in market_stock.get(market,{}).get("rows",{}).items() if v["left"] and power_available(k,"shop",dict(shop=market))]
        $ visible_stock = [(item_id, price) for item_id, price in stock if category == "all" or academy_shop_category(item_id) == category]

    if not cafeteria and not guided_lunch:
        $ shop_owner = "morvel_store" if morvel else "forge_supply_shop" if forge_vendor else "academy_shop"
        $ list_left = (config.screen_width-panel_width)//2 + inset
        $ list_top = (config.screen_height-panel_height)//2 + list_y
        timer .08 action (Function(shop_spotlight, shop_owner, visible_stock, scroll, list_left, list_top, list_height, touch) if buying and category == opening_category else NullAction())

    add "gui/overlay/confirm.png"

    fixed:
        align (0.5, 0.5)
        xysize (panel_width, panel_height)
        add opaque_panel

        text shop_title xalign 0.5 ypos 44 size (64 if touch else 56) color "#FFF1C1"
        textbutton "×":
            id ("player_panel_close" if forge_vendor else "academy_shop_close")
            style "modal_close_button"
            xalign 1.0
            xoffset -inset
            ypos 36
            alt _("Закрыть магазин")
            action (Function(tutorial_focus_miss, "academy_shop", "academy_buy_student_lunch") if guided_lunch else Return())

        if not cafeteria and not forge_vendor:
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

        hbox:
            xalign 1.0
            xoffset -inset
            ycenter (180 if touch else 160)
            spacing 10
            $ coin_size = 58 if touch else 48
            add "images/ui/treasure/coin.svg" xysize (coin_size, coin_size) yalign .5
            text _("Золото: [inventory['gold']]"):
                id "academy_shop_balance"
                yalign .5
                size (42 if touch else 36)
                color "#FFF1C1"

        if forge_vendor:
            hbox:
                pos (inset, 240 if touch else 210)
                spacing 16
                for tab_id, title in (("all", _("Инструменты")), ("materials", _("Материалы") if morvel else _("Материалы и топливо"))):
                    textbutton title:
                        id ("morvel_materials" if morvel and tab_id=="materials" else "forge_supply_tools" if tab_id == "all" else "forge_supply_materials")
                        style "inventory_tab_button"
                        ysize (80 if touch else 68)
                        text_size (36 if touch else 31)
                        selected (category == tab_id)
                        action [SetLocalVariable("category", tab_id), Function(scroll.change, 0)]
        elif cafeteria:
            text _("Бесплатный обед в большую перемену · 12:00–14:00"):
                pos (inset, 240 if touch else 210)
                size 36
                color "#E9B2FF"
        else:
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
                id "shop_rows"
                spacing 14
                if cafeteria:
                    use academy_shop_row("student_lunch", 0, True, list_width, touch, cafeteria=True, guided_lunch=guided_lunch)
                for item_id, price in visible_stock:
                    use academy_shop_row(item_id, price, buying, list_width, touch, cafeteria=cafeteria, guided_lunch=guided_lunch, forge_vendor=forge_vendor, market=market, morvel=morvel)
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

        if not feedback and not cafeteria and buying and (not forge_vendor or category == "materials"):
            text market_notice("morvel" if morvel else "forge" if forge_vendor else market) pos (inset, list_y + list_height + 24) size 32 color "#FFD992"
        if feedback:
            text renpy.translate_string(feedback):
                id "academy_shop_feedback"
                pos (inset, list_y + list_height + 24)
                xmaximum list_width
                size (36 if touch else 30)
                color "#E9B2FF"

    if guided_lunch:
        use tutorial_focus("academy_shop", "academy_buy_student_lunch")


screen academy_shop_row(item_id, price, buying, row_width, touch, cafeteria=False, guided_lunch=False, forge_vendor=False, market=None, morvel=False):
    $ guided_item = guided_lunch and item_id == "student_lunch"
    $ icon_size, price_width, button_size = (156, 236, 152) if touch else (124, 185, 94)
    $ details_width = row_width - icon_size - price_width - button_size - 108
    $ trade_label = _("Купить: {item}") if buying else _("Продать: {item}")
    $ tools = alchemy_tools if morvel else forge_tools
    $ tool = forge_vendor and item_id in tools
    $ owned_tool = tool and item_id in (alchemy_owned_tools if morvel else forge_owned_tools)
    $ item_name = renpy.translate_string(tools[item_id][0] if tool else item_database[item_id]["name"])
    $ amount = 0 if tool else inventory_count(item_id)
    $ maximum = None if tool else item_database[item_id].get("uses")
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
                add Transform(inventory_art + "slot_idle.webp", xysize=(icon_size, icon_size))
                if tool:
                    $ tool_rank = "rare" if item_id == "heat_anvil" else "uncommon" if item_id.startswith("steel_") else "common"
                    $ tool_rank_name, tool_color = equipment_rarity_labels[tool_rank]
                    add Solid(tool_color + "40", xysize=(icon_size - 16, icon_size - 16)) align (0.5, 0.5)
                    add Transform(game_art(("images/ui/alchemy/" if morvel else forge_art) + item_id + ".webp"), xysize=(icon_size - 22, icon_size - 22), fit="contain") align (0.5, 0.5)
                else:
                    use inventory_slot((item_id, 1), show_drag_handle=False, show_amount=False, slot_size=icon_size, rarity_tint=True)

            vbox:
                yalign 0.5
                xsize details_width
                spacing 8
                if tool:
                    text item_name size (46 if touch else 38) color "#FFF1C1"
                    text tool_rank_name size (34 if touch else 29) color tool_color
                else:
                    $ sale_data = market_stock[market]["rows"][item_id]["instance"] if market and buying else None
                    use item_card(item_id,details_width,sale_stack,sale_data,quote=price)
                if forge_vendor and not tool:
                    $ available = market_stock["morvel" if morvel else "forge"]["rows"][item_id]["left"]
                    text _("Осталось ×[available]") size 28 color "#FFD992"
                if market and buying:
                    $ entry = market_stock[market]["rows"][item_id]
                    $ available = entry["left"]
                    text _("Осталось ×[available]") size 28 color "#FFD992"
                if not tool:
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
                text (_("Куплено") if owned_tool else (_("Бесплатно") if academy_can_take_free_lunch() else _("Получено")) if item_id == "student_lunch" else _("[price] зол.")):
                    align (0.5, 0.5)
                    size (40 if touch else 34)
                    color "#FFF1C1"

            button:
                id (("morvel_tool_" if morvel and tool else "morvel_buy_" if morvel else "forge_buy_" if forge_vendor else "academy_buy_" if cafeteria else "academy_shop_buy_" if buying else "academy_shop_sell_") + item_id)
                style "inventory_action_button"
                xysize (button_size, button_size)
                yalign 0.5
                padding (0, 0)
                alt renpy.translate_string(trade_label).format(item=item_name)
                if guided_item:
                    action [Function(academy_take_free_lunch, tutorial=True), Return(True)]
                elif guided_lunch:
                    action Function(tutorial_focus_miss, "academy_shop", "academy_buy_student_lunch")
                elif cafeteria:
                    action Function(shop_pay, academy_cafeteria_shop_trade, item_id)
                elif morvel:
                    action (Function(shop_pay, alchemy_buy_tool,item_id) if tool else Function(shop_pay, morvel_trade,item_id,price))
                elif forge_vendor:
                    action Function(shop_pay, forge_buy_tool if tool else forge_buy_material, item_id)
                else:
                    action Function(shop_pay, academy_shop_trade, buying, item_id, price, market)
                sensitive (academy_can_take_free_lunch() if item_id == "student_lunch" else not owned_tool and inventory["gold"] >= price if forge_vendor else buying or sale_offer is not None)

                if guided_item:
                    use tutorial_marker(button_size // 2, button_size // 2)
                elif buying:
                    $ symbol_size = button_size * 2 // 3
                    add Transform(academy_shop_buy_icon, xysize=(symbol_size, symbol_size), fit="contain") align (0.5, 0.5)
                else:
                    text ("+" if buying else "−"):
                        style "inventory_action_button_text"
                        size (68 if touch else 56)
