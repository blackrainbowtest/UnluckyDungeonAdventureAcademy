default master_study = {}
default alchemy_owned_tools = {}
define alchemy_tools = {
    "mortar": (_("Ступка с пестиком"), 5),
    "cauldron": (_("Медный котелок"), 9),
    "retort": (_("Стеклянная реторта"), 24),
    "condenser": (_("Лунный конденсатор"), 48),
}

init python:
    def alchemy_required_tools(key):
        tier = power_ranks.index(alchemy_grade(key))
        return tuple(alchemy_tools)[:2 + int(tier >= 2) + int(tier >= 3)]

    def alchemy_missing_tools(key):
        return [t for t in alchemy_required_tools(key) if t not in alchemy_owned_tools]

    def morvel_trade(key, price):
        renpy.notify(market_buy("morvel",key,price))
        renpy.retain_after_load()

    def alchemy_buy_tool(tool):
        cost = alchemy_tools[tool][1]
        if tool not in alchemy_owned_tools and inventory["gold"] >= cost:
            inventory_spend_gold(cost)
            alchemy_owned_tools[tool] = True
            renpy.retain_after_load()

    def master_lessons_today(magic):
        day, used = master_study.get(magic, (-1,0))
        return used if day == calendar_elapsed_days() else 0

    def master_remaining(magic):
        return 2 - master_lessons_today(magic)

    def recipe_access(key, magic):
        grade = alchemy_grade(key) if magic else item_database[key].get("rarity","common")
        tier = power_ranks.index(grade)
        price = (6,12,24,48,96,192)[tier]
        if (alchemy_known(key) if magic else key in forge_known):
            return 0, _("Изучено")
        if magic and "alchemy" not in academy_completed_subjects:
            return price, _("Пройди урок алхимии")
        level = max((1,1,3,5,7,10)[tier],item_database.get(key,{}).get("availability",{}).get("min_player_level",1))
        if player["level"] < level:
            return price, _("Уровень героини") + " " + str(level)
        skill = "alchemy" if magic else craft_skill(key)
        required = max(1,tier)
        if craft_mastery_level(skill) < required:
            return price, renpy.translate_string(dict(craft_mastery_labels)[skill]) + " " + str(required)
        if not magic:
            base = forge_recipes[key][0]
            if base and base not in forge_known:
                return price, _("Сначала изучи") + " · " + forge_item_name(base)
        if not master_remaining(magic):
            return price, _("Приходи завтра")
        if inventory["gold"] < price:
            return price, _("Не хватает золота")
        return price, None

    def study_recipe(key, magic):
        if key not in (alchemy_recipes if magic else forge_recipes):
            return
        price, problem = recipe_access(key, magic)
        if problem:
            return
        inventory_spend_gold(price)
        master_study[magic] = (calendar_elapsed_days(), master_lessons_today(magic)+1)
        if magic:
            alchemy_learn(key)
        else:
            forge_known[key] = True
            renpy.notify(_("Изучен рецепт") + " · " + forge_item_name(key))
        renpy.retain_after_load()

screen master_lessons(magic):
    modal True
    zorder 152
    default expanded = "common"
    $ remaining = master_remaining(magic)
    $ balance = inventory["gold"]
    use nyra_player_panel(_("Рецепты Морвель") if magic else _("Рецепты Айронклад"), _("Закрыть"), Return(True), (2080,1260)):
        text _("Золото [balance]    ·    Сегодня можно изучить ещё [remaining] из 2") pos (96,153) size 36 color "#FFD992"
        viewport:
            pos (96,230)
            xysize (1888,935)
            mousewheel True
            draggable True
            scrollbars "vertical"
            vbox:
                spacing 12
                for grade,heading in forge_group_titles.items():
                    $ rows = [k for k in (alchemy_recipes if magic else forge_recipes) if (alchemy_grade(k) if magic else item_database[k].get("rarity","common"))==grade]
                    if rows:
                        textbutton "{}  {}  ·  {}".format("−" if expanded==grade else "+",renpy.translate_string(heading),len(rows)):
                            id ("master_group_"+grade)
                            style "modal_action_button"
                            text_color equipment_rarity_labels[grade][1]
                            xsize 1820
                            selected (expanded==grade)
                            action SetScreenVariable("expanded",None if expanded==grade else grade)
                        if expanded==grade:
                            for key in rows:
                                $ price, reason = recipe_access(key,magic)
                                $ title = alchemy_name(key) if magic else forge_item_name(key)
                                $ parts = alchemy_recipes[key] if magic else forge_recipes[key][1]
                                button:
                                    id ("master_recipe_"+key)
                                    style "modal_action_button"
                                    xsize 1820
                                    sensitive (reason is None)
                                    action Function(study_recipe,key,magic)
                                    hbox:
                                        spacing 24
                                        use kitchen_item_picture(alchemy_variants[key][0] if key in alchemy_variants else key,104)
                                        vbox:
                                            xsize 1060
                                            yalign .5
                                            text title size 35 color "#FFF1D3"
                                            text forge_ingredient_text(parts) size 28 color "#D5C0DF"
                                        vbox:
                                            xsize 530
                                            yalign .5
                                            if price:
                                                text _("[price] зол.") size 32 color "#FFE299"
                                            text (renpy.translate_string(reason) if reason else _("Изучить")) size 29 color ("#DEB5C1" if reason else "#92F3CE")

screen morvel_store():
    modal True
    zorder 152
    default tools = True
    $ balance = inventory["gold"]
    use nyra_player_panel(_("Лавка Морвель"), _("Закрыть"), Return(True), (1850,1220)):
        hbox:
            pos (95,150)
            spacing 24
            textbutton _("Инструменты") style "modal_action_button" selected tools action SetScreenVariable("tools",True)
            textbutton _("Зелья") style "modal_action_button" selected (not tools) action SetScreenVariable("tools",False)
            text _("Золото [balance]") yalign .5 size 36 color "#FFD992"
        viewport:
            pos (95,325)
            xysize (1660,820)
            mousewheel True
            draggable True
            scrollbars "vertical"
            vbox:
                spacing 14
                if tools:
                    for key,(title,price) in alchemy_tools.items():
                        $ owned = key in alchemy_owned_tools
                        textbutton "{} · {}".format(renpy.translate_string(title), _("Куплено") if owned else str(price)+" "+_("зол.")):
                            id ("morvel_tool_"+key)
                            style "modal_action_button"
                            xsize 1580
                            sensitive (not owned and balance>=price)
                            action Function(alchemy_buy_tool,key)
                else:
                    if "alchemy" not in academy_completed_subjects:
                        text _("Боевые зелья появятся после урока алхимии.") size 32 color "#FFD992"
                    for key,row in market_stock["morvel"]["rows"].items():
                        $ price = row["price"]
                        button:
                            id ("morvel_buy_"+key)
                            style "modal_action_button"
                            xsize 1580
                            sensitive (row["left"]>0 and balance>=price)
                            action Function(morvel_trade,key,price)
                            hbox:
                                spacing 24
                                use alchemy_icon(key)
                                vbox:
                                    xsize 1060
                                    text forge_item_name(key) size 35 color "#FFF1D3"
                                    text item_database[key].get("effect","") size 29 color "#CADCBD"
                                text _("Осталось {} · {} зол.").format(row["left"],price) size 34 color "#FFD992"
