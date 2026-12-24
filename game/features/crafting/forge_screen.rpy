init python:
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
    default expanded = None
    default bench = {"item": None, "serial": None, "materials": [], "picker": None, "fuel": 0}
    $ touch = renpy.variant("touch")
    $ item_id = bench["item"]
    $ serial = bench["serial"]
    $ selection = forge_work_list(repair)
    use nyra_player_panel(_("Кузня академии"), _("Выйти"), Return(False), (2300, 1340)):
        hbox:
            pos (80, 160)
            spacing 18
            textbutton _("Ковка") style "modal_action_button" xsize 362 selected (not repair) action [SetScreenVariable("repair", False), SetScreenVariable("expanded", None), Function(forge_select_work, bench, None)]
            textbutton _("Ремонт") style "modal_action_button" xsize 362 selected repair action [SetScreenVariable("repair", True), SetScreenVariable("expanded", None), Function(forge_select_work, bench, None)] id "forge_repair_tab"
        viewport:
            pos (80, 330 if touch else 280)
            xysize (760, 930 if touch else 980)
            mousewheel True
            draggable True
            scrollbars "vertical"
            vbox:
                spacing 10
                if not selection:
                    text (_("В сумке нет повреждённой экипировки.") if repair else _("Спроси Айронклад о рецепте.")) size 34 color "#E9DCEF"
                for rank, heading in tuple(forge_group_titles.items()) + (("unique",_("Уникальные")),("mythical",_("Мифические"))):
                    $ rows = [(key, unit) for key, unit in selection if item_database[key].get("rarity", "common") == rank]
                    if rows:
                        $ opened = expanded == rank
                        $ tint = equipment_rarity_labels[rank][1]
                        button:
                            id ("forge_group_" + rank)
                            style "modal_action_button"
                            xfill True
                            selected opened
                            action SetScreenVariable("expanded", None if opened else rank)
                            hbox:
                                yalign 0.5
                                spacing 16
                                text ("−" if opened else "+") size 54 color tint xsize 56 yalign 0.5
                                text renpy.translate_string(heading) size 44 color tint xsize 474 yalign 0.5
                                text str(len(rows)) size 40 color "#FFE8BC" yalign 0.5
                        if opened:
                            for row_item, row_serial in rows:
                                $ entry_name = forge_item_name(row_item)
                                if row_serial is not None:
                                    $ work_stack = equipment_stack(row_serial)
                                    $ entry_name += " · {}/{}".format(equipment_durability(work_stack), equipment_max_durability(work_stack))
                                button:
                                    id ("forge_work_" + (str(row_serial) if row_serial is not None else row_item))
                                    style "modal_action_button"
                                    xalign 1.0
                                    xsize 690
                                    selected (item_id == row_item and serial == row_serial)
                                    action Function(forge_select_work, bench, row_item, row_serial)
                                    hbox:
                                        spacing 20
                                        yalign 0.5
                                        use kitchen_item_picture(row_item, 118)
                                        text entry_name size (38 if touch else 34) xsize 500 yalign 0.5 color "#FFF1DA"
        if item_id:
            if serial is not None:
                $ repair_stack = equipment_stack(serial)
                $ quote = repair_price(repair_stack)
                vbox:
                    pos (910,190)
                    spacing 22
                    text forge_item_name(item_id) size 44 color "#FFF1C1"
                    use equipment_item_attributes(repair_stack)
                    text _("Восстановить до максимума за [quote] зол.?") size 36
                    textbutton _("Подтвердить ремонт"):
                        style "modal_primary_button"
                        xsize 780
                        sensitive (quote>0 and inventory["gold"]>=quote)
                        action Return((item_id,serial,quote))
            elif bench["picker"] is None:
                use forge_work_details(bench)
            elif bench["picker"] == "fuel":
                use forge_fuel_select(bench)
            else:
                use forge_ingredient_select(bench)

screen forge_work_details(bench):
    $ touch = renpy.variant("touch")
    $ item_id = bench["item"]
    $ serial = bench["serial"]
    $ base, ingredients, fuel, minimum, tools, points = forge_required(item_id, serial is not None)
    $ rank_name, rank_color = equipment_rarity_labels[item_database[item_id].get("rarity", "common")]
    $ fuel_stock = forge_fuel_stock(fuel, bench["materials"])
    $ problem = forge_start_problem(item_id, serial, bench["materials"], bench["fuel"])
    $ purchasable, unavailable, purchase_cost = forge_missing_purchase(item_id, serial is not None, bench["fuel"])
    viewport:
        pos (900, 165)
        xysize (1320, 900)
        mousewheel True
        draggable True
        scrollbars "vertical"
        vbox:
            xsize 1240
            spacing 13
            text forge_item_name(item_id) size 46 color "#FFF1C1"
            text rank_name size 31 color rank_color
            $ skill = craft_skill(item_id)
            $ tier = craft_mastery_level(skill)
            $ title = renpy.translate_string(craft_titles[tier-1])
            $ stars = craft_stars(item_id)
            $ lo, hi = craft_limits(item_id)
            $ plan = craft_plan(item_id,craft_level)
            $ cost_energy, cost_hours = plan["energy"],plan["hours"]
            $ difficulty = round(plan["difficulty"],2)
            $ points = min((3+3*max(minimum,bench["fuel"]))*12,round(points*min(1.35,difficulty)))
            $ profession = renpy.translate_string(dict(craft_mastery_labels)[skill])
            text "[profession] · [title] · [stars]/5 ★" size 34 color "#FFD992"
            hbox:
                spacing 20
                textbutton "−" style "modal_action_button" xsize 165 sensitive (craft_level>lo) action Function(craft_adjust,bench,-1)
                text _("Уровень [craft_level] · [lo]–[hi]") size 38 yalign .5
                textbutton "+" style "modal_action_button" xsize 165 sensitive (craft_level<hi) action Function(craft_adjust,bench,1)
            if craft_level>=hi:
                $ reason = _("Мастерство") if hi==craft_level_caps[tier-1] else _("Мастерская") if hi==craft_station_cap else _("Материалы") if hi==craft_material_cap else _("Рецепт")
                text _("Предел · [reason]") size 30
            $ stat_min,stat_max = power_counts[power_rank(item_id)][:2]
            text _("Энергия [cost_energy] · [cost_hours] ч · сложность [difficulty] · до [stat_max] свойств") size 30
            text _("Отмена без затрат. При качестве до 30% материалы сгорают, основа остаётся.") size 28 color "#FFC1CF"
            if craft_auto(item_id):
                $ predict = craft_predict(item_id)
                textbutton _("Автоматически · [predict]%"):
                    style "modal_action_button"
                    xsize 760
                    sensitive (not problem)
                    action Return((item_id,None,tuple(bench["materials"]),bench["fuel"],True))
            if base:
                $ base_serial = forge_available_base(base)
                $ base_status = _("в сумке") if base_serial is not None else _("нет в сумке")
                $ base_line = renpy.translate_string(_("Основа · {item} · {status}")).format(item=forge_item_name(base), status=renpy.translate_string(base_status))
                text base_line id "forge_base_status" size (36 if touch else 32) color ("#C3EFC6" if base_serial is not None else "#FFC1CF")
            hbox:
                spacing 14
                for index, (needed_item, amount) in enumerate(ingredients):
                    $ selected_item, selected_amount = bench["materials"][index]
                    use forge_input_slot("forge_slot_" + str(index), forge_item_name(needed_item), selected_item,
                        selected_amount, amount, inventory_count(needed_item), SetDict(bench, "picker", index))
                if minimum:
                    use forge_input_slot("forge_fuel_slot", _("Топливо"), fuel if bench["fuel"] else None,
                        bench["fuel"], minimum, fuel_stock, SetDict(bench, "picker", "fuel"))
            if minimum:
                $ tool_line = ", ".join("{} {}".format("✓" if tool in forge_owned_tools else "○", renpy.translate_string(forge_tools[tool][0])) for tool in tools)
                text renpy.translate_string(_("Инструменты · {tools}")).format(tools=tool_line) size (36 if touch else 30) color "#E9DCEF"
                $ fuel_line = renpy.translate_string(_("Топливо · {fuel} · в сумке {stock} · нужно от {minimum}")).format(fuel=forge_item_name(fuel), stock=fuel_stock, minimum=minimum)
                text fuel_line size (36 if touch else 30) color "#FFD992"
                $ points_line = renpy.translate_string(_("До 100% · {points} очков")).format(points=points)
                text points_line size (36 if touch else 30) color "#E9DCEF"
            if problem:
                text problem size (36 if touch else 30) color "#FFC1CF"
            if unavailable:
                $ missing_line = renpy.translate_string(_("Нет в продаже · {items}")).format(items=forge_ingredient_text(unavailable.items()))
                text missing_line id "forge_unavailable_materials" size (34 if touch else 28) color "#FFC1CF" xmaximum 1130

    hbox:
        pos (900, 1090)
        spacing 18
        textbutton (_("Начать шитьё") if skill=="sewing" else _("Начать ковку")):
            id "forge_start"
            style "modal_primary_button"
            xsize 418
            sensitive (not problem)
            action Return((item_id, serial, tuple(bench["materials"]), bench["fuel"]))
        if item_id in forge_known or serial is not None:
            textbutton _("Автозаполнение"):
                id "forge_quick_fill"
                style "modal_action_button"
                xsize 418
                text_size (40 if touch else 35)
                action Function(forge_quick_fill, bench)
        if purchasable:
            $ stock = forge_purchase_stock()
            $ prices = {material: stock[material] for material in purchasable}
            $ buy = Function(forge_purchase_missing, bench, (purchasable, purchase_cost))
            textbutton _("Купить недостающее"):
                id "forge_purchase_missing"
                style "modal_action_button"
                xsize 418
                action Show("shop_purchase_dialog", items=purchasable, prices=prices, total=purchase_cost,
                            confirm_id="forge_confirm_purchase", purchase=buy)

screen forge_input_slot(button_id, title, item_id, quantity, required, available, slot_action):
    $ icon = equipment_icon(item_id) if item_id else None
    $ label = forge_item_name(item_id) if item_id else title
    button:
        id button_id
        style "modal_action_button"
        xysize (292, 304)
        padding (10, 10)
        alt label
        action slot_action
        fixed:
            if item_id:
                $ rank_label, rank_color = item_rarity(item_id)
                add Solid(rank_color + "35", xysize=(272, 284))
            if icon:
                add Transform(icon, xysize=(116, 108), fit="contain") align (0.5, 0.08)
            elif not item_id:
                text "+" align (0.5, 0.14) size 52 color "#FFD992"
            text label xalign 0.5 ypos 120 xmaximum 270 text_align 0.5 size 29 color "#FFF1C1"
            text "{}/{}".format(quantity, required):
                xalign 0.5
                ypos 202
                size 35
                color ("#B9E6AC" if quantity >= required else "#FFC3AE")
            text _("В сумке: [available]") align (0.5, 0.99) size 28 color "#E0C9EB"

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
                style "modal_action_button"
                xfill True
                sensitive (quantity >= needed)
                action Function(forge_set_ingredient, bench, index, intended, needed)
        if quantity < needed:
            $ missing = renpy.translate_string(_("Нужно: {item} ×{needed}. В сумке: {quantity}.")).format(item=forge_item_name(intended), needed=needed, quantity=quantity)
            text missing size 30 color "#FFC1CF"
        textbutton _("Назад") style "modal_action_button" xsize 480 action SetDict(bench, "picker", None)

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
                style "modal_action_button"
                xfill True
                action SetDict(bench, "fuel", max(selected, min(minimum, stock)))
            hbox:
                spacing 18
                textbutton "−" style "modal_action_button" xsize 176 text_size 56 sensitive (selected > 0) action SetDict(bench, "fuel", selected - 1)
                text str(selected) size 38 color "#FFF1C1" yalign 0.5
                textbutton "+" style "modal_action_button" xsize 176 text_size 56 sensitive (selected < maximum) action SetDict(bench, "fuel", selected + 1) id "forge_fuel_add"
        else:
            text renpy.translate_string(_("В сумке нет топлива: {fuel}.")).format(fuel=forge_item_name(fuel)) size 31 color "#FFC1CF"
        textbutton _("Готово"):
            id "forge_fuel_done"
            style "modal_action_button"
            xsize 480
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
                        style "modal_action_button"
                        xfill True
                        text_color color
                        action Return(item_id)

screen forge_supply_shop():
    modal True
    zorder 152
    use academy_shop(forge_vendor=True)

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
                        style "modal_action_button"
                        xfill True
                        action Return(key)

init python:
    def forge_blank_art(item_id):
        kind = forge_blank_kind(item_id)
        if kind:
            return forge_art + kind + "_blank.webp"
        return next((path for path in item_database[item_id].get("icons", {}).values() if renpy.loadable(path)), None)

screen forge_minigame(job):
    modal True
    zorder 180
    key "game_menu" action Return("cancel")
    key "K_SPACE" action Function(job.hit)
    add "gui/overlay/confirm.png"
    timer 0.05 repeat True action Function(job.tick)
    $ chance = job.chance()
    $ remaining = job.rounds - job.round
    $ active_color = job.phase()[1]
    $ phase_score = job.phase()[2]
    $ ring = {-3: "red", 5: "orange", 12: "green"}.get(phase_score)
    $ blank = forge_blank_art(job.item_id)
    $ diameter = 248 - 5 * job.age
    fixed:
        align (0.5, 0.5)
        xysize (2250, 1140)
        if renpy.loadable(forge_art + "forge_timing_background.webp"):
            add Transform(forge_art + "forge_timing_background.webp", xysize=(2250, 1140), fit="cover")
        else:
            add Frame(inventory_art + "inventory_panel.webp", 85, 85)
        add Solid("#160D18A0", xysize=(2250, 262))
        add Solid("#160D18AD", xysize=(2250, 170)) yalign 1.0
        if blank:
            add Transform(blank, xysize=(forge_blank_size, forge_blank_size)) pos forge_blank_center anchor (0.5, 0.5)
        $ strike = getattr(job, "last_strike", None)
        if strike and job.mark is not None and job.age < 7:
            add Transform(forge_art + "hit_mark.webp", xysize=(150, 150)) pos strike anchor (0.5, 0.5)
            add Transform(forge_art + "hit_sparks.webp", xysize=(235, 235), alpha=1.0 - job.age / 7.0) pos strike anchor (0.5, 0.5)
            if job.age < 3:
                add Transform(forge_art + "hit_flash.webp", xysize=(220, 220), alpha=1.0 - job.age / 3.0) pos strike anchor (0.5, 0.5)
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
            if ring:
                add Transform(forge_art + "ring_" + ring + ".webp", xysize=(diameter, diameter)) align (0.5, 0.5)
            else:
                add ForgeCircle(diameter, active_color) align (0.5, 0.5)
        text _("Зелёный даёт больше очков, оранжевый — меньше. Красный и чёрный отнимают очки."):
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
    use nyra_player_panel(_("Результат работы"), _("Закрыть"), Return(False), (1600, 1160)):
        viewport:
            pos (110,175)
            xysize (1360,735)
            mousewheel True
            draggable True
            vbox:
                spacing 15
                text message size 40 color "#FFF1C1"
                if craft_result:
                    use kitchen_item_picture(craft_result["template_id"],130)
                    $ rarity = equipment_rarity_labels[craft_result["rarity"]]
                    text renpy.translate_string(rarity[0]) color rarity[1] size 33
                    use gear_offer(craft_result)
                else:
                    text _("Качество [chance]%") size 34
        textbutton _("Продолжить") align (0.5, 0.91) style "modal_primary_button" xsize 640 action Return(False) id "forge_result_close"

screen alchemy_icon(key):
    $ art = equipment_icon(key)
    if art:
        add art xysize (76,76)
    else:
        text "◆" size 48 color "#FFD992" xsize 76

screen academy_alchemy_bench():
    modal True
    zorder 152
    default recipe = None
    default filled = ()
    default mixture = ()
    $ experiment = next((k for k,v in alchemy_recipes.items() if sorted(mixture)==sorted(i for i,n in v)),None)
    use nyra_player_panel(_("Алхимический стол"), _("Закрыть"), Return(False), (2100,1260)):
        hbox:
            pos (90,178)
            spacing 60
            vbox:
                spacing 12
                textbutton _("Эксперимент") style "modal_action_button" action [SetScreenVariable("recipe",None),SetScreenVariable("mixture",())]
                viewport:
                    xysize (790,855)
                    mousewheel True
                    draggable True
                    scrollbars "vertical"
                    vbox:
                        spacing 10
                        for grade in ("common","uncommon","rare"):
                            $ group = [k for k in alchemy_recipes if alchemy_known(k) and alchemy_grade(k)==grade]
                            if group:
                                text forge_group_titles[grade] size 40 color "#FFD992"
                                for key in group:
                                    button:
                                        xysize (740,102)
                                        background Solid("#603D63" if key==recipe else "#34213F")
                                        action [SetScreenVariable("recipe",key),SetScreenVariable("filled",())]
                                        hbox:
                                            spacing 20
                                            use alchemy_icon(alchemy_variants[key][0] if key in alchemy_variants else key)
                                            text alchemy_name(key) yalign .5 size 34 color "#FFF1DA"
            vbox:
                spacing 16
                xsize 1040
                if recipe:
                    text alchemy_name(recipe) size 52 color "#FFE0A7"
                    if recipe in tonic_items:
                        text item_database[recipe]["effect"] size 30 color "#91F5DE"
                    $ available = tuple(k for k,n in alchemy_recipes[recipe] if inventory_ingredient_portions(k)>=n)
                    $ ready = len(available)==len(alchemy_recipes[recipe]) and set(available)==set(filled)
                    for k,n in alchemy_recipes[recipe]:
                        button:
                            xysize (960,100)
                            background Solid("#284940" if k in filled and k in available else "#392842")
                            sensitive (k in available)
                            action SetScreenVariable("filled",tuple(i for i in filled if i!=k) if k in filled else filled+(k,))
                            hbox:
                                spacing 25
                                use alchemy_icon(k)
                                text "{}  {}/{}".format(forge_item_name(k),inventory_ingredient_portions(k),n) size 34 yalign .5 color "#FFF1DA"
                    hbox:
                        spacing 15
                        textbutton _("Автозаполнение") style "modal_action_button" action SetScreenVariable("filled",available)
                        textbutton _("Докупить") style "modal_action_button" sensitive bool(market_alchemy_quote(recipe)) action Show("alchemy_order",recipe=recipe)
                    textbutton _("Начертить знак") style "modal_primary_button" sensitive ready action Show("alchemy_drawing",potion=recipe)
                    if craft_auto(recipe):
                        textbutton _("Автоматически") style "modal_action_button" sensitive ready action Function(alchemy_auto_brew,recipe)
                else:
                    if "alchemy" not in academy_completed_subjects:
                        text _("Пройди урок алхимии в академии для базовых рецептов.") size 32 color "#FFD992"
                    else:
                        text _("Выбери сочетание материалов. Повторное нажатие убирает ингредиент.") size 34 color "#FFF1DA"
                        for k in sorted(set(i for v in alchemy_recipes.values() for i,n in v)):
                            textbutton forge_item_name(k):
                                style "modal_action_button"
                                selected (k in mixture)
                                sensitive (inventory_ingredient_portions(k)>0)
                                action SetScreenVariable("mixture",tuple(i for i in mixture if i!=k) if k in mixture else mixture+(k,))
                        if experiment:
                            textbutton alchemy_name(experiment) style "modal_primary_button" action [Function(alchemy_learn,experiment),SetScreenVariable("recipe",experiment),SetScreenVariable("filled",mixture)]

screen alchemy_order(recipe):
    modal True
    zorder 155
    $ quote = market_alchemy_quote(recipe)
    $ total = sum(p*n for k,left,p,n in quote)
    use nyra_player_panel(_("Закупка · комиссия 5%"), _("Закрыть"), Hide("alchemy_order"), (1900,1100)):
        vbox:
            pos (90,180)
            spacing 30
            text _("Золото: [inventory['gold']]") size 38 color "#FFD992"
            for k,left,p,n in quote:
                hbox:
                    spacing 24
                    use alchemy_icon(k)
                    text forge_item_name(k) size 34 xsize 460 color "#FFF1DA"
                    text _("Остаток [left] · цена [p]") size 32 xsize 470 color "#FFD992"
                    textbutton _("Купить ×[n]") style "modal_action_button" sensitive bool(n) action Function(market_alchemy_buy,recipe,((k,left,p,n),),k)
            textbutton _("Купить всё доступное · [total]") style "modal_primary_button" sensitive bool(total) action Function(market_alchemy_buy,recipe,quote)
