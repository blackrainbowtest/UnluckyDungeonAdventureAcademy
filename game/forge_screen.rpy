init python:
    def forge_select_work(bench, item_id, serial=None):
        bench.update(item=item_id, serial=serial, picker=None, fuel=0, materials=[(None, 0)] * 3)
        if serial is not None:
            forge_quick_fill(bench)

    def forge_quick_fill(bench):
        item_id, serial = bench["item"], bench["serial"]
        _base, ingredients, fuel, minimum, _tools, _points = forge_required(item_id, serial is not None)
        supplied = [(key, amount) if inventory_has(key, amount) else (None, 0) for key, amount in ingredients]
        bench["materials"] = supplied + [(None, 0)] * (3 - len(supplied))
        bench["fuel"] = min(max(minimum, bench["fuel"]), forge_fuel_stock(fuel, supplied))
        bench["picker"] = None

    def forge_fuel_stock(fuel, materials):
        reserved = sum(amount for item_id, amount in materials if item_id == fuel)
        return max(0, inventory_count(fuel) - reserved)

    def forge_set_ingredient(bench, index, item_id, amount):
        bench["materials"][index] = (item_id, amount)
        fuel = forge_required(bench["item"], bench["serial"] is not None)[2]
        bench["fuel"] = min(bench["fuel"], forge_fuel_stock(fuel, bench["materials"]))
        bench["picker"] = None

    def forge_work_list(repair):
        if not repair:
            return [(item_id, None) for item_id in forge_recipes if item_id in forge_known]
        return [(stack[0], stack[2]) for stack in inventory["slots"]["equipment"]
                if equipment_is_unit(stack) and stack[0] in forge_recipes
                and equipment_durability(stack) < equipment_max_durability(stack)]

    class ForgeCircle(renpy.Displayable):
        def __init__(self, diameter, color, **properties):
            super(ForgeCircle, self).__init__(**properties)
            self.diameter = diameter
            self.color = color

        def render(self, width, height, st, at):
            size = self.diameter
            render = renpy.Render(size, size)
            canvas = render.canvas()
            canvas.circle(self.color, (size // 2, size // 2), size // 2 - 3)
            canvas.circle("#F8EFCBCC", (size // 2, size // 2), size // 2 - 3, 3)
            return render

screen forge_workshop(default_repair=False):
    modal True
    zorder 152
    key "game_menu" action Return(False)
    default repair = default_repair
    default bench = {"item": None, "serial": None, "materials": [], "picker": None, "fuel": 0}
    $ item_id = bench["item"]
    $ serial = bench["serial"]
    $ selection = forge_work_list(repair)
    use nyra_player_panel(_("Кузня академии"), _("Выйти"), Return(False), (2180, 1260)):
        hbox:
            pos (80, 140)
            spacing 18
            textbutton _("Ковка") style "inventory_tab_button" text_size 34 selected (not repair) action [SetScreenVariable("repair", False), Function(forge_select_work, bench, None)]
            textbutton _("Ремонт") style "inventory_tab_button" text_size 34 selected repair action [SetScreenVariable("repair", True), Function(forge_select_work, bench, None)] id "forge_repair_tab"
        viewport:
            pos (80, 240)
            xysize (760, 940)
            mousewheel True
            draggable True
            scrollbars "vertical"
            vbox:
                spacing 10
                if not selection:
                    text (_("В сумке нет повреждённой экипировки.") if repair else _("Спроси Айронклад о рецепте.")) size 34 color "#E9DCEF"
                for row_item, row_serial in selection:
                    $ entry_name = forge_item_name(row_item)
                    if row_serial is not None:
                        $ work_stack = equipment_stack(row_serial)
                        $ entry_name += " · {}/{}".format(equipment_durability(work_stack), equipment_max_durability(work_stack))
                    textbutton entry_name:
                        id ("forge_work_" + (str(row_serial) if row_serial is not None else row_item))
                        style "inventory_tab_button"
                        xfill True
                        yminimum 67
                        text_size 33
                        selected (item_id == row_item and serial == row_serial)
                        action Function(forge_select_work, bench, row_item, row_serial)
        if item_id:
            if bench["picker"] is None:
                use forge_work_details(bench)
            elif bench["picker"] == "fuel":
                use forge_fuel_select(bench)
            else:
                use forge_ingredient_select(bench)

screen forge_work_details(bench):
    $ item_id = bench["item"]
    $ serial = bench["serial"]
    $ base, ingredients, fuel, minimum, tools, points = forge_required(item_id, serial is not None)
    $ rank_name, rank_color = equipment_rarity_labels[item_database[item_id].get("rarity", "common")]
    $ fuel_stock = forge_fuel_stock(fuel, bench["materials"])
    $ problem = forge_start_problem(item_id, serial, bench["materials"], bench["fuel"])
    $ purchasable, unavailable, purchase_cost = forge_missing_purchase(item_id, serial is not None, bench["fuel"])
    vbox:
        pos (900, 240)
        xsize 1180
        spacing 18
        text forge_item_name(item_id) size 46 color "#FFF1C1"
        text rank_name size 31 color rank_color
        if base:
            $ base_serial = forge_available_base(base)
            $ base_status = _("в сумке") if base_serial is not None else _("нет в сумке")
            $ base_line = renpy.translate_string(_("Основа · {item} · {status}")).format(item=forge_item_name(base), status=renpy.translate_string(base_status))
            text base_line id "forge_base_status" size 32 color ("#C3EFC6" if base_serial is not None else "#FFC1CF")
        $ needed = forge_ingredient_text(ingredients)
        text needed size 33 color "#E9DCEF"
        hbox:
            spacing 14
            for index, (needed_item, amount) in enumerate(ingredients):
                $ selected_item, selected_amount = bench["materials"][index]
                use forge_input_slot("forge_slot_" + str(index), forge_item_name(needed_item), selected_item,
                    selected_amount, SetDict(bench, "picker", index))
            use forge_input_slot("forge_fuel_slot", _("Топливо"), fuel if bench["fuel"] else None,
                bench["fuel"], SetDict(bench, "picker", "fuel"))
        $ tool_line = ", ".join("{} {}".format("✓" if tool in forge_owned_tools else "○", renpy.translate_string(forge_tools[tool][0])) for tool in tools)
        text renpy.translate_string(_("Инструменты · {tools}")).format(tools=tool_line) size 30 color "#E9DCEF"
        $ fuel_line = renpy.translate_string(_("Топливо · {fuel} · в сумке {stock} · нужно от {minimum}")).format(fuel=forge_item_name(fuel), stock=fuel_stock, minimum=minimum)
        text fuel_line size 30 color "#FFD992"
        $ points_line = renpy.translate_string(_("До 100% · {points} очков")).format(points=points)
        text points_line size 30 color "#E9DCEF"
        if problem:
            text problem size 30 color "#FFC1CF"
        if unavailable:
            $ missing_line = renpy.translate_string(_("Нет в продаже · {items}")).format(items=forge_ingredient_text(unavailable.items()))
            text missing_line id "forge_unavailable_materials" size 25 color "#FFC1CF" xmaximum 1130
        hbox:
            spacing 24
            textbutton (_("Начать ремонт") if serial is not None else _("Начать ковку")):
                id "forge_start"
                style "inventory_action_button"
                text_size 36
                sensitive (not problem)
                action Return((item_id, serial, tuple(bench["materials"]), bench["fuel"]))
            if item_id in forge_known or serial is not None:
                textbutton _("Автозаполнение"):
                    id "forge_quick_fill"
                    style "inventory_action_button"
                    text_size 36
                    action Function(forge_quick_fill, bench)
            if purchasable:
                $ purchase_button = renpy.translate_string(_("Докупить за {cost} зол.")).format(cost=purchase_cost)
                textbutton purchase_button:
                    id "forge_purchase_missing"
                    style "inventory_action_button"
                    text_size 30
                    sensitive (inventory["gold"] >= purchase_cost)
                    action Function(forge_purchase_missing, bench)

screen forge_input_slot(button_id, title, item_id, quantity, slot_action):
    $ icon = equipment_icon(item_id) if item_id else None
    $ label = forge_item_name(item_id) if item_id else title
    button:
        id button_id
        style "inventory_action_button"
        xysize (208, 208)
        padding (10, 10)
        alt label
        action slot_action
        fixed:
            if icon:
                add Transform(icon, xysize=(106, 103), fit="contain") align (0.5, 0.30)
            elif not item_id:
                text "+" align (0.5, 0.31) size 58 color "#FFD992"
            text label xalign 0.5 ypos 124 xmaximum 184 text_align 0.5 size 21 color "#FFF1C1"
            if quantity:
                text "×{}".format(quantity) align (0.92, 0.98) size 23 color "#FFD992"

screen forge_ingredient_select(bench):
    $ _base, ingredients, _fuel, _minimum, _tools, _points = forge_required(bench["item"], bench["serial"] is not None)
    $ index = bench["picker"]
    $ intended, needed = ingredients[index]
    $ quantity = inventory_count(intended)
    vbox:
        pos (900, 240)
        xsize 1160
        spacing 20
        text _("Выбрать материал") size 40 color "#FFF1C1"
        if quantity:
            textbutton "{} · {}/{}".format(forge_item_name(intended), quantity, needed):
                id ("forge_material_" + intended)
                style "inventory_tab_button"
                xfill True
                yminimum 70
                text_size 31
                sensitive (quantity >= needed)
                action Function(forge_set_ingredient, bench, index, intended, needed)
        if quantity < needed:
            $ missing = renpy.translate_string(_("Нужно: {item} ×{needed}. В сумке: {quantity}.")).format(item=forge_item_name(intended), needed=needed, quantity=quantity)
            text missing size 30 color "#FFC1CF"
        textbutton _("Назад") style "inventory_action_button" text_size 34 action SetDict(bench, "picker", None)

screen forge_fuel_select(bench):
    $ _base, _ingredients, fuel, minimum, _tools, _points = forge_required(bench["item"], bench["serial"] is not None)
    $ stock = forge_fuel_stock(fuel, bench["materials"])
    $ maximum = min(stock, minimum + 3)
    $ selected = bench["fuel"]
    vbox:
        pos (900, 240)
        xsize 1160
        spacing 22
        text _("Выбрать топливо") size 40 color "#FFF1C1"
        if stock:
            textbutton "{} · ×{}".format(forge_item_name(fuel), stock):
                id ("forge_fuel_" + fuel)
                style "inventory_tab_button"
                xfill True
                yminimum 70
                text_size 31
                action SetDict(bench, "fuel", max(selected, min(minimum, stock)))
            hbox:
                spacing 18
                textbutton "−" style "inventory_action_button" text_size 38 sensitive (selected > 0) action SetDict(bench, "fuel", selected - 1)
                text str(selected) size 38 color "#FFF1C1" yalign 0.5
                textbutton "+" style "inventory_action_button" text_size 38 sensitive (selected < maximum) action SetDict(bench, "fuel", selected + 1) id "forge_fuel_add"
        else:
            text renpy.translate_string(_("В сумке нет топлива: {fuel}.")).format(fuel=forge_item_name(fuel)) size 31 color "#FFC1CF"
        textbutton _("Готово"):
            id "forge_fuel_done"
            style "inventory_action_button"
            text_size 34
            action SetDict(bench, "picker", None)

screen forge_recipe_tips():
    modal True
    zorder 152
    use nyra_player_panel(_("Рецепт от Айронклад"), _("Закрыть"), Return(False), (1740, 1180)):
        viewport:
            pos (80, 145)
            xysize (1580, 940)
            mousewheel True
            draggable True
            scrollbars "vertical"
            vbox:
                spacing 12
                for item_id in forge_recipes:
                    $ rank, color = equipment_rarity_labels[item_database[item_id].get("rarity", "common")]
                    $ suffix = _(" · Рецепт известен") if item_id in forge_known else ""
                    textbutton "{} · {}{}".format(forge_item_name(item_id), renpy.translate_string(rank), renpy.translate_string(suffix)):
                        id ("forge_tip_" + item_id)
                        style "inventory_tab_button"
                        xfill True
                        yminimum 60
                        text_size 32
                        text_color color
                        action Return(item_id)

screen forge_supply_shop():
    modal True
    zorder 152
    default materials = False
    use nyra_player_panel(_("Припасы Айронклад"), _("Закрыть"), Return(False), (1720, 1180)):
        hbox:
            pos (85, 146)
            spacing 25
            textbutton _("Инструменты") style "inventory_tab_button" text_size 34 selected (not materials) action SetScreenVariable("materials", False)
            textbutton _("Материалы и топливо") style "inventory_tab_button" text_size 34 selected materials action SetScreenVariable("materials", True) id "forge_supply_materials"
        text _("Золото: [inventory['gold']]") pos (1120, 150) size 38 color "#FFD992"
        viewport:
            pos (85, 244)
            xysize (1550, 856)
            draggable True
            mousewheel True
            scrollbars "vertical"
            vbox:
                spacing 12
                if materials:
                    for item_id in forge_supply_ids:
                        $ price = forge_material_buy_price(item_id)
                        $ quantity = inventory_count(item_id)
                        $ title = renpy.translate_string(_("{item} · в сумке {quantity} · {price} зол.")).format(item=forge_item_name(item_id), quantity=quantity, price=price)
                        textbutton title:
                            style "inventory_tab_button"
                            xfill True
                            yminimum 65
                            text_size 32
                            sensitive (inventory["gold"] >= price)
                            action Function(forge_buy_material, item_id)
                else:
                    for tool_id, (name, value) in forge_tools.items():
                        $ price = shop_retail_price(value)
                        $ status = renpy.translate_string(_("Куплено")) if tool_id in forge_owned_tools else renpy.translate_string(_("{price} зол.")).format(price=price)
                        $ label = "{} · {}".format(renpy.translate_string(name), status)
                        $ icon = forge_art + tool_id + ".png"
                        button:
                            id ("forge_buy_" + tool_id)
                            style "inventory_tab_button"
                            xfill True
                            yminimum 80
                            alt label
                            sensitive (tool_id not in forge_owned_tools and inventory["gold"] >= price)
                            action Function(forge_buy_tool, tool_id)
                            hbox:
                                spacing 18
                                if renpy.loadable(icon):
                                    add Transform(icon, xysize=(64, 64), fit="contain")
                                text label style "inventory_tab_button_text" size 34 yalign 0.5

screen ironclad_material_picker():
    modal True
    zorder 152
    use nyra_player_panel(_("Подарок Айронклад"), _("Закрыть"), Return(False), (1600, 1120)):
        viewport:
            pos (80, 140)
            xysize (1440, 906)
            draggable True
            mousewheel True
            scrollbars "vertical"
            vbox:
                spacing 10
                $ gifts = [key for key, item in item_database.items() if item.get("craft_material") and inventory_has(key)]
                if not gifts:
                    text _("В сумке нет материалов для подарка.") size 38 color "#E9DCEF"
                for key in gifts:
                    textbutton "{} · ×{}".format(forge_item_name(key), inventory_count(key)):
                        id ("ironclad_gift_" + key)
                        style "inventory_tab_button"
                        xfill True
                        yminimum 65
                        text_size 34
                        action Return(key)

screen forge_minigame(job):
    modal True
    zorder 180
    key "game_menu" action NullAction()
    add "gui/overlay/confirm.png"
    timer 0.05 repeat True action Function(job.tick)
    $ chance = job.chance()
    $ remaining = job.rounds - job.round
    $ active_color = job.phase()[1]
    $ diameter = 248 - 5 * job.age
    fixed:
        align (0.5, 0.5)
        xysize (2250, 1140)
        if renpy.loadable(forge_art + "forge_timing_background.png"):
            add Transform(forge_art + "forge_timing_background.png", xysize=(2250, 1140), fit="cover")
        else:
            add Frame(inventory_art + "inventory_panel.png", 85, 85)
        text forge_item_name(job.item_id) align (0.5, 0.053) size 54 color "#FFF1C1"
        text (_("Шанс успеха: [chance]% · Осталось отметок: [remaining]") if job.repair_serial is not None
              else _("Качество ковки: [chance]% · Осталось отметок: [remaining]")):
            id "forge_success_chance"
            align (0.5, 0.13)
            size 40
            color "#FFF1C1"
        bar value StaticValue(chance, 100) pos (720, 190) xysize (810, 22) left_bar Solid("#F1BD64") right_bar Solid("#36243D") thumb None
        if job.mark is not None:
            text "{:+d}".format(job.mark) align (0.5, 0.22) size 43 color ("#A5F6BC" if job.mark > 0 else "#FF8EA4")
        button:
            id "forge_strike"
            pos (job.x, job.y)
            anchor (0.5, 0.5)
            xysize (diameter, diameter)
            padding (0, 0)
            background None
            alt _("Ударить по отметке")
            action Function(job.hit)
            add ForgeCircle(diameter, active_color) align (0.5, 0.5)
        text _("Зелёный даёт больше очков, жёлтый — меньше. Красный и чёрный отнимают очки."):
            align (0.5, 0.90 if job.repair_serial is None else 0.94)
            size 34
            color "#FFF1C1"
        if job.repair_serial is None:
            text _("До 30% — провал · 31–74% — слабые бонусы · 75–79% — обычные · 80–100% — повышенные"):
                align (0.5, 0.95)
                size 29
                color "#FFD992"

screen forge_result(message, chance, repair=False):
    modal True
    zorder 152
    use nyra_player_panel(_("Результат работы"), _("Закрыть"), Return(False), (1440, 650)):
        text message align (0.5, 0.43) size 44 color "#FFF1C1"
        text (_("Шанс успеха: [chance]%") if repair else _("Качество ковки: [chance]%")) align (0.5, 0.58) size 34 color "#FFD992"
        textbutton _("Продолжить") align (0.5, 0.79) style "inventory_action_button" text_size 36 action Return(False) id "forge_result_close"

screen academy_alchemy_bench():
    modal True
    zorder 152
    use nyra_player_panel(_("Алхимический стол"), _("Закрыть"), Return(False), (1660, 1050)):
        vbox:
            pos (90, 170)
            xsize 1470
            spacing 30
            for item_id, ingredients in alchemy_recipes.items():
                text forge_ingredient_text(ingredients) size 34 color "#E9DCEF"
                textbutton forge_item_name(item_id):
                    id ("alchemy_brew_" + item_id)
                    style "inventory_action_button"
                    text_size 37
                    sensitive all(inventory_ingredient_portions(key) >= amount for key, amount in ingredients)
                    action Function(alchemy_brew, item_id)
