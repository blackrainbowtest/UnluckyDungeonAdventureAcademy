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
    default expanded = (item_database["gear_iron_sword"].get("rarity","common") if not default_repair and practice_pending("gear_iron_sword") else None)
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
        textbutton _("Перековка и разбор") pos (80,1170) xsize 740 style "modal_action_button" action Return("manage")
        viewport:
            pos (80, 330 if touch else 280)
            xysize (760, 820 if touch else 870)
            mousewheel True
            draggable True
            scrollbars "vertical"
            vbox:
                spacing 10
                if not selection:
                    text (_("В сумке нет повреждённой экипировки.") if repair else _("Спроси Айронклад о рецепте.")) size 34 color "#E9DCEF"
                for rank, heading in tuple(forge_group_titles.items()) + (("unique",_("Уникальные")),):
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
            if serial is None:
                textbutton (_("Снять отметку") if pinned_blueprint == (item_id,craft_level) else _("Отслеживать материалы")) style "modal_action_button" action ToggleVariable("pinned_blueprint",true_value=(item_id,craft_level),false_value=None)
                for mat, total in plan["ingredients"]:
                    if inventory_count(mat)<total:
                        textbutton ("⌕ "+forge_item_name(mat)+" ×"+str(total-inventory_count(mat))) style "inventory_action_button" action Show("material_routes",material=mat)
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
            if forge_effect_slots(item_id,90) and not power_rank(item_id):
                text _("Качество от 90% открывает выбор одного особого свойства.") size 28 color "#FFCB80"
            $ fee = item_database[item_id].get("forge_fee",0)
            if fee:
                $ stat_max = min(stat_max, len(item_database[item_id]["allowed_stats"]))
                text _("Цена попытки · [fee] зол.") size 30 color "#FFE299"
            text _("Энергия [cost_energy] · [cost_hours] ч · сложность [difficulty] · до [stat_max] свойств") size 30
            if item_id == "gear_iron_sword" and craft_level == 1 and practice_pending(item_id) and not quest_current("practice_blade").get("salvaged"):
                text _("Айронклад подстрахует при первой неудаче. Расходов не будет.") size 28 color "#A8F8CF"
            else:
                text _("Отмена без затрат. При качестве до 30% материалы сгорают, основа остаётся.") size 28 color "#FFC1CF"
            if craft_auto(item_id):
                $ predict = craft_predict(item_id)
                textbutton _("Авто · [predict]% · +[craft_auto_fee] зол."):
                    style "modal_action_button"
                    xsize 760
                    sensitive (not problem and craft_auto_ready(item_id))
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
        return equipment_icon(item_id)

    def forge_tap(job):
        if renpy.get_screen_variable("finishing"):
            return
        finished = job.hit()
        forge_fx("ring" if job.mark == 12 else "dull" if job.mark < 0 else "blow")
        if finished:
            job.age = 0
            renpy.set_screen_variable("finishing",True)

transform forge_rebound:
    transform_anchor True
    anchor (.69,.25)
    rotate -125. yoffset -32
    easeout .12 rotate -101. yoffset -100
    ease .19 rotate -80. yoffset -145 alpha 0.

screen forge_minigame(job):
    on "show" action SetField(config, "skipping", None)
    key "skip" action NullAction()
    key "toggle_skip" action NullAction()
    key "fast_skip" action NullAction()
    modal True
    zorder 180
    default finishing = False
    key "game_menu" action (NullAction() if finishing else Return("cancel"))
    if finishing:
        timer .32 action Return(True)
    else:
        key "K_SPACE" action Function(forge_tap,job)
        timer 0.05 repeat True action Function(job.tick)
    add "gui/overlay/confirm.png"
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
        add Transform(game_art(forge_art + "forge_timing_background.webp"), xysize=(2250, 1140))
        add Solid("#160D18A0", xysize=(2250, 262))
        add Solid("#160D18AD", xysize=(2250, 170)) yalign 1.0
        if blank:
            add Transform(blank, xysize=(forge_blank_size, forge_blank_size)) pos forge_blank_center anchor (0.5, 0.5)
        $ tools = forge_tiers[item_database[job.item_id].get("rarity","common")][2]
        $ hammer_art = forge_art + ("steel_hammer.webp" if "steel_hammer" in tools else "basic_hammer.webp")
        $ strike = getattr(job, "last_strike", None)
        if not strike or job.age>=7 or job.mark is None:
            add Transform(hammer_art,xysize=(446,446)) pos (1530,348)
        if strike and job.mark is not None and job.age < 7:
            for beat index beat in (job.round,):
                add Transform(hammer_art,xysize=(430,430)) pos strike at forge_rebound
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
        if not finishing:
            button:
                id "forge_strike"
                pos (job.x, job.y)
                anchor (0.5, 0.5)
                xysize (diameter, diameter)
                padding (0, 0)
                background None
                alt _("Ударить по отметке")
                activate_sound None
                action Function(forge_tap,job)
                if ring:
                    add Transform(forge_art + "ring_" + ring + ".webp", xysize=(diameter, diameter)) align (0.5, 0.5)
                else:
                    add ForgeCircle(diameter, active_color) align (0.5, 0.5)
        text _("Зелёный даёт больше очков, оранжевый — меньше. Красный и чёрный отнимают очки."):
            align (0.5, 0.90 if job.repair_serial is None else 0.94)
            size 34
            color "#FFF1C1"
        if job.repair_serial is None:
            text _("До 30% — провал. Выше 30% качество увеличивает бюджет свойств и прочность."):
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
                    use item_card(craft_result["template_id"],1260,instance=craft_result)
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
    default recipe = "health_potion"
    default expanded = "common"
    default filled = ()
    default mixture = ()
    default portions = 1
    $ touch = renpy.variant("touch")
    use nyra_player_panel(_("Алхимический стол"), _("Выйти"), Return(False), (2300,1340)):
        hbox:
            pos (80,160)
            spacing 18
            textbutton _("Варка") style "modal_action_button" xsize 362 selected (recipe is not None) action [SetScreenVariable("recipe","health_potion"),SetScreenVariable("filled",())]
            textbutton _("Эксперимент") style "modal_action_button" xsize 362 selected (recipe is None) action [SetScreenVariable("recipe",None),SetScreenVariable("mixture",())]
        viewport:
            pos (80,330 if touch else 280)
            xysize (760,930 if touch else 980)
            mousewheel True
            draggable True
            scrollbars "vertical"
            vbox:
                spacing 10
                for grade, heading in forge_group_titles.items():
                    $ group = [k for k in alchemy_recipes if alchemy_known(k) and alchemy_grade(k)==grade]
                    if group:
                        $ opened = expanded==grade
                        $ tint = equipment_rarity_labels[grade][1]
                        button:
                            id ("alchemy_group_"+grade)
                            style "modal_action_button"
                            xfill True
                            selected opened
                            action SetScreenVariable("expanded", None if opened else grade)
                            hbox:
                                yalign 0.5
                                spacing 16
                                text ("−" if opened else "+") size 54 color tint xsize 56 yalign 0.5
                                text renpy.translate_string(heading) size 44 color tint xsize 474 yalign 0.5
                                text str(len(group)) size 40 color "#FFE8BC" yalign 0.5
                        if opened:
                            for key in group:
                                button:
                                    id ("alchemy_recipe_"+key)
                                    style "modal_action_button"
                                    xsize 690
                                    xalign 1.
                                    selected (key==recipe)
                                    action [Function(forge_fx, "vial"),SetScreenVariable("recipe",key),SetScreenVariable("filled",())]
                                    hbox:
                                        spacing 20
                                        use kitchen_item_picture(alchemy_variants[key][0] if key in alchemy_variants else key,118)
                                        text alchemy_name(key) yalign .5 xsize 490 size 33 color "#FFF1DA"
        viewport:
            pos (900,165)
            xysize (1320,1090)
            mousewheel True
            draggable True
            scrollbars "vertical"
            vbox:
                spacing 18
                xsize 1250
                if recipe:
                    $ output = alchemy_variants[recipe][0] if recipe in alchemy_variants else recipe
                    $ stars = craft_stars(recipe)
                    $ tier = craft_mastery_level("alchemy")
                    $ needed = alchemy_required_tools(recipe)
                    $ missing = alchemy_missing_tools(recipe)
                    $ available = tuple(k for k,n in alchemy_recipes[recipe] if inventory_ingredient_portions(k)>=n)
                    $ ready = not missing and len(available)==len(alchemy_recipes[recipe]) and set(available)==set(filled)
                    text alchemy_name(recipe) size 46 color "#FFF1C1"
                    text _("Алхимия · ур. [tier] · [stars]/5 ★") size 34 color "#FFD992"
                    text item_database[output].get("effect","") size 32 color "#91F5DE"
                    text "   ".join(("○ " if t in missing else "✓ ")+renpy.translate_string(alchemy_tools[t][0]) for t in needed) size 31 color ("#FFBBBD" if missing else "#A8F8CF")
                    if missing:
                        text _("Недостающие инструменты продаёт Морвель.") size 30 color "#FFD992"
                    hbox:
                        spacing 12
                        for k,n in alchemy_recipes[recipe]:
                            $ toggle = [Function(forge_fx, "vial" if k in filled else "pour"), SetScreenVariable("filled",tuple(i for i in filled if i!=k) if k in filled else filled+(k,))]
                            use forge_input_slot("alchemy_slot_"+k, forge_item_name(k), k, n if k in filled and k in available else 0, n, inventory_ingredient_portions(k), toggle if k in available else None)
                    hbox:
                        spacing 18
                        textbutton _("Автозаполнение") id "alchemy_fill" style "modal_action_button" action [Function(forge_fx, "pour") if available and set(filled) != set(available) else NullAction(), SetScreenVariable("filled",available)]
                        textbutton _("Докупить · +5%") style "modal_action_button" sensitive bool(market_alchemy_quote(recipe)) action Show("alchemy_order",recipe=recipe)
                    hbox:
                        spacing 18
                        textbutton _("Начертить знак") id ("alchemy_brew_"+recipe) style "modal_primary_button" sensitive ready action Show("alchemy_drawing",potion=recipe)
                        if craft_auto(recipe):
                            textbutton _("Авто · [craft_auto_fee] зол.") style "modal_action_button" sensitive (ready and craft_auto_ready(recipe)) action Function(alchemy_auto_brew,recipe)
                else:
                    $ experiment = next((k for k,v in alchemy_recipes.items() if sorted(v)==sorted((i,portions) for i in mixture)),None)
                    text _("Подбери состав и число порций каждого ингредиента.") size 35 color "#FFF1DA"
                    hbox:
                        spacing 20
                        for qty in (1,2,3):
                            textbutton "×[qty]" style "modal_action_button" selected (qty==portions) action [SetScreenVariable("portions",qty),SetScreenVariable("mixture",())]
                    grid 2 3:
                        spacing 12
                        for k in sorted(set(i for v in alchemy_recipes.values() for i,n in v)):
                            textbutton forge_item_name(k):
                                style "modal_action_button"
                                xsize 565
                                selected (k in mixture)
                                sensitive (inventory_ingredient_portions(k)>=portions)
                                action [Function(forge_fx, "vial" if k in mixture else "pour"), SetScreenVariable("mixture",tuple(i for i in mixture if i!=k) if k in mixture else mixture+(k,))]
                    if experiment:
                        $ known = alchemy_known(experiment)
                        $ fee, block = recipe_access(experiment,True)
                        $ open_mix = [SetScreenVariable("recipe",experiment),SetScreenVariable("filled",mixture),SetScreenVariable("expanded",alchemy_grade(experiment))]
                        text alchemy_name(experiment) size 38 color "#FFD992"
                        if known:
                            textbutton _("К рецепту") style "modal_primary_button" action open_mix
                        elif block:
                            text block size 32 color "#FFBBBD"
                        else:
                            textbutton _("Изучить у Морвель · [fee] зол.") style "modal_primary_button" action [Function(study_recipe,experiment,True)] + open_mix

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

default pinned_blueprint = None

init python:
    def blueprint_shortage():
        if not pinned_blueprint:
            return ""
        key, level = pinned_blueprint
        missing = ["{} ×{}".format(forge_item_name(k),n-inventory_count(k)) for k,n in craft_plan(key,level)["ingredients"] if inventory_count(k)<n]
        return forge_item_name(key)+" · "+(", ".join(missing) or _("Материалы собраны"))

screen material_routes(material):
    modal True
    zorder 310
    key "game_menu" action Hide("material_routes")
    add Solid("#140e21fa")
    use nyra_player_panel(forge_item_name(material), _("Закрыть"), Hide("material_routes"), (1840,1120)):
        viewport:
            pos (90,155)
            xysize (1650,850)
            draggable True
            mousewheel True
            scrollbars "vertical"
            vscrollbar_unscrollable "hide"
            vbox:
                spacing 20
                if any(material in pool for pool in forge_chest_materials.values()):
                    text _("Начальная пещера · сундуки. Содержимое зависит от сложности и ценности находок.") size 31
                for enemy, pool in dungeon_material_groups.items():
                    if material in pool and enemy in dungeon_enemies:
                        text encyclopedia_name(enemy) size 39 color "#ffdb86"
                        use field_guide(enemy, width=1580)
                text _("Если нужного материала нет в добыче, проверь закупку в кузне.") size 30
