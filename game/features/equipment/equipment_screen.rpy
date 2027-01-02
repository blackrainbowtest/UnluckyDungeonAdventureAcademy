define equipment_stat_labels = (
    ("slots", _("Места в сумке")),
    ("main_actions", _("Основные действия")),
    ("bonus_actions", _("Дополнительные действия")),
    ("accuracy", _("Точность")),
    ("combat_hp_regen", _("HP за ход")),
    ("control_percent", _("Контроль, %")),
    ("web_ward", _("Защита от паутины")),
)

init python:
    def gear_indicator(delta):
        return ("▲", "#83F2AE") if delta > 0 else ("▼", "#FF929D") if delta < 0 else ("−", "#FFD660")

    def gear_comparison(owner, bonuses):
        return dict(bonuses, **squad_allied_stats(owner, gear=bonuses))

    def gear_score_delta(before, after):
        return sum((after.get(k,0)-before.get(k,0))*power_cost(k,1) for k in power_keys)

    def equipment_slot_center(index):
        left = (0,1,9,11,12,10,8)
        right = (2,5,6,3,4,7)
        return (236,69+left.index(index)*127) if index in left else (924,92+right.index(index)*144)

    def equipment_zone(slot):
        return {"head":(0,86,180),"shoulders":(0,161,220),"amulet":(0,185,90),
                "cloak":(0,226,268),"body":(0,256,154),"bag":(-78,401,90),
                "legs":(0,560,210),"feet":(0,813,228),"hands":(0,394,292),
                "main_hand":(-112,430,80),"off_hand":(112,430,80),
                "ring_left":(-113,424,56),"ring_right":(113,424,56)}[slot]

    def equipment_icon(item_id):
        return next((path for path in item_database[item_id].get("icons", {}).values() if renpy.loadable(path)), missing_art)

    def equipment_slot_graphics():
        def svg(key, w, h, body):
            data = '<svg xmlns="http://www.w3.org/2000/svg" width="{}" height="{}">{}</svg>'.format(w,h,body)
            return im.Data(data.encode("ascii"), "gear_cell_"+key+".svg")

        paths = {
            "head": "M10 34V26A22 22 0 0 1 54 26V34L36 37V51L32 59L28 51V37Z M10 38L23 42V58L10 50Z M54 38L41 42V58L54 50Z M32 9L35 18L32 27L29 18Z",
            "shoulders": "M2 38Q4 11 24 15L27 27L18 39Z M62 38Q60 11 40 15L37 27L46 39Z M7 42L20 43L25 33L32 39L39 33L44 43L57 42L54 49L40 50L32 44L24 50L10 49Z",
            "amulet": "M6 7H11Q32 55 53 7H58Q49 30 36 34L47 45L32 61L17 45L28 34Q15 30 6 7Z M32 38L25 45L32 53L39 45Z",
            "off_hand": "M7 13L32 4L57 13Q57 48 32 61Q7 48 7 13Z M32 12L15 18Q16 40 32 52Z",
            "ring": "M16 14L23 5H41L48 14L32 29Z M20 23L25 28A14 14 0 1 0 39 28L44 23A21 21 0 1 1 20 23Z",
            "cloak": "M20 23Q18 4 32 4Q46 4 44 23L32 29Z M24 20L32 24L40 20Q32 4 24 20Z M18 27L29 33L23 57L4 52Z M46 27L35 33L41 57L60 52Z M32 39L37 60H27Z",
            "bag": "M21 13V6H43V13H51L56 29L38 33V29H26V33L8 29L13 13Z M26 13H38V10H26Z M9 33L26 37V42H38V37L55 33V57H9Z M29 33H35V39H29Z",
            "feet": "M14 6H46V15H14Z M17 19H43L39 38L56 46V52H13L16 37Z M13 55H56V60H33L26 57V60H13Z M24 25L37 28V32L24 29Z",
            "legs": "M14 6H50V14H14Z M14 18H50L57 56L39 59L32 29L25 59L7 56Z",
            "body": "M20 5L25 8Q32 26 39 8L44 5L52 10Q46 26 56 28L47 40L32 45L17 40L8 28Q18 26 12 10Z M17 44L32 50L47 44L51 54L32 60L13 54Z",
            "hands": "M18 46L6 29Q5 21 13 25L20 32V10Q24 4 27 10V26H30V6Q34 0 37 6V26H40V10Q44 5 47 10V28H50V17Q53 12 56 17V34L48 46Z M18 50H48V59H18Z",
            "main_hand": "M19 36L48 7L60 4L57 16L28 45Z M8 33L12 29L35 52L31 56L22 47L11 59L5 53L17 42Z",
        }
        graphics = {key: svg(key,64,64,'<path fill="#aaa1bb" fill-rule="evenodd" d="'+path+'"/>') for key,path in paths.items()}
        for key, fill, edge in (("idle","#241e31","#574c67"), ("hover","#352c46","#9582aa"), ("focus","#3b2e49","#e3bb77")):
            graphics[key] = svg(key,184,116,'<rect x="2" y="2" width="180" height="112" rx="17" fill="{}" stroke="{}" stroke-width="3"/>'.format(fill,edge))
        graphics["available"] = svg("available",36,36,
            '<circle cx="18" cy="18" r="16" fill="#ffcf20" stroke="#160e21" stroke-width="4"/>'
            '<circle cx="14" cy="13" r="5" fill="#fff4a6"/>')
        return graphics

    def equipment_can_fill(slot, owner):
        for item in equipment_choices(slot):
            if equipment_is_worn(item) or not equipment_durability(item) or not gear_level_ok(item, owner):
                continue
            if slot == "bag" and owner == "nyra" and inventory_occupied("resources") > inventory_capacity_with_bag(item):
                continue
            return True
        return False

define gear_cells = equipment_slot_graphics()

transform equipment_connection_glow:
    alpha 0.75
    ease 0.8 alpha 1.0
    ease 0.8 alpha 0.75
    repeat

screen nyra_equipment_contents(sheet, panel_width, panel_height, owner="nyra"):
    $ loadout = equipment_loadout(owner)
    $ gear_lock = equipment_lock_hint()
    fixed:
        pos (42, 218)
        xysize (1140, 924)

        fixed:
            pos (585, 450)
            anchor (0.5, 0.5)
            xysize (486,864)
            add Frame(inventory_art + "slot_idle.webp", 22, 22)
            $ portrait = game_art(character_sprite_path("nyra", "equipment"))
            if owner != "nyra":
                $ portrait = squad_sprite(owner)
            add Transform(portrait, xysize=(486,864), fit="contain") align (0.5, 0.5)
            if sheet["equipment_slot"] and owner=="nyra":
                $ dx,cy,span = equipment_zone(sheet["equipment_slot"])
                add Transform("images/ui/inventory/zone.svg",xysize=(span,70)) xcenter (243+dx) ycenter cy at equipment_connection_glow

        for index, (slot_id, slot_name) in enumerate(nyra_equipment_slots):
            $ x, y = equipment_slot_center(index)
            $ stack = equipment_stack(loadout.get(slot_id))
            $ icon = equipment_icon(stack[0]) if stack else None
            button:
                id ("equipment_slot_" + slot_id)
                background gear_cells["idle"]
                hover_background gear_cells["hover"]
                selected_idle_background gear_cells["focus"]
                selected_hover_background gear_cells["focus"]
                pos (x, y)
                anchor (0.5, 0.5)
                xysize (184, 116)
                padding (0, 0)
                selected (sheet["equipment_slot"] == slot_id)
                alt slot_name
                action [SetDict(sheet, "equipment_slot", slot_id), SetDict(sheet, "equipment_selected", None)]
                fixed:
                    if stack:
                        if icon:
                            add Transform(icon, xysize=(74, 62), fit="contain") align (0.5, 0.0)
                        else:
                            $ item_name = renpy.translate_string(item_database[stack[0]]["name"])
                            text item_name align (0.5, 0.0) xmaximum 118 text_align 0.5 size 18 color "#FFF1D3"
                        bar:
                            value StaticValue(equipment_durability(stack), equipment_max_durability(stack))
                            xysize (104, 7)
                            xalign 0.5
                            ypos 63
                            left_bar Solid("#FFE4A3")
                            right_bar Solid("#60493D")
                            thumb None
                    else:
                        add gear_cells[equipment_slot_type(slot_id)] xalign .5 ypos 9
                    text slot_name:
                        xalign .5
                        ycenter 91
                        xmaximum 175
                        text_align .5
                        size (17 if len(renpy.translate_string(slot_name)) > 14 else 21)
                        color ("#ffe1a8" if stack else "#d0c6df")
                    if not gear_lock and equipment_can_fill(slot_id, owner):
                        add gear_cells["available"] pos (145, 2)

    $ width, height = panel_width - 1258, panel_height - 282
    frame:
        pos (1196, 229)
        xysize (width, height)
        padding (25, 22)
        background modal_surface("#21152B","#876390","#523562")
        vbox:
            xysize (width-50, height-44)
            if gear_lock:
                text _("Снаряжение спутника · только просмотр") size 32 color "#FFD992"
                text gear_lock size 28 color "#FFF1DA"
            if sheet["equipment_slot"]:
                use equipment_slot_choice(sheet, width - 50, height - 44, owner, gear_lock)
            else:
                null height 105
                vbox:
                    spacing 26
                    add inventory_art + "tab_equipment.webp" xysize (144,144) xalign .5
                    text _("Выбери слот, чтобы сравнить вещи из инвентаря.") xmaximum (width - 130) text_align .5 xalign .5 size 38 color "#FFF1D3"
                    add Solid("#ba8a58") xysize (210,3) xalign .5

screen equipment_slot_choice(sheet, width, height, owner="nyra", gear_lock=None):
    $ slot = sheet["equipment_slot"]
    $ equipped = equipment_stack(equipment_loadout(owner).get(slot))
    $ selected = equipment_stack(sheet["equipment_selected"])
    $ choices = equipment_choices(slot)
    $ reason = None
    if selected and not gear_lock:
        $ wearer = equipment_wearer(selected)
        if selected == equipped:
            $ reason = _("Эта вещь уже надета.")
        elif wearer not in (None, owner):
            $ reason = renpy.translate_string(_("Сначала снимите вещь с персонажа «{}».")).format(squad_display_name(wearer))
        elif equipment_durability(selected) <= 0:
            $ reason = _("Вещь сломана. Сначала почините её.")
        elif not gear_level_ok(selected, owner):
            $ reason = renpy.translate_string(_("Уровень вещи — {}. Сейчас можно надеть до {} уровня.")).format(gear_data(selected)["item_level"], gear_owner_limit(owner))
    $ reserved = 88 if gear_lock else 0
    $ worn_name = renpy.translate_string(item_database[equipped[0]]["name"]) if equipped else renpy.translate_string(_("Пусто"))
    vbox:
        xysize (width, height - reserved)
        spacing 13
        $ current_stats = gear_comparison(owner, gear_totals(equipment_loadout(owner)))
        hbox:
            spacing 18
            fixed:
                xysize (112,112)
                add Frame(inventory_art+"slot_idle.webp",22,22)
                if equipped:
                    use inventory_slot(equipped,show_drag_handle=False,show_amount=False,slot_size=112,rarity_tint=True)
                else:
                    add gear_cells[equipment_slot_type(slot)] align (.5,.5)
            vbox:
                xsize (width-135)
                text dict(nyra_equipment_slots)[slot] size 40 color "#FFD992"
                text worn_name size 30 color "#FFF1D3"
                if equipped:
                    text renpy.translate_string(_("Прочность · {}/{}")).format(equipment_durability(equipped),equipment_max_durability(equipped)) size 24 color "#a2edce"
                elif choices:
                    text _("Выберите вещь ниже") size 24 color "#d7b4fb"
        if choices:
            $ columns = max(1, width // 214)
            vpgrid:
                id "equipment_eligible_items"
                cols columns
                spacing 6
                xysize (width, 214)
                mousewheel True
                draggable True
                for stack in choices:
                    $ serial = stack[2]
                    $ preview = gear_comparison(owner, gear_preview(owner,slot,stack))
                    $ mark, tint = gear_indicator(gear_score_delta(current_stats,preview))
                    $ icon = equipment_icon(stack[0])
                    button:
                        id ("equipment_candidate_" + str(serial))
                        xysize (208,208)
                        padding (4,4)
                        background Solid("#755437" if selected == stack else "#392846")
                        hover_background Solid("#5E426E")
                        action SetDict(sheet, "equipment_selected", serial)
                        fixed:
                            if icon:
                                add Transform(icon, xysize=(196,196), fit="contain") align (.5,.5)
                                $ wearer = equipment_wearer(stack)
                                if wearer:
                                    $ face = character_portrait(wearer) or squad_sprite(wearer)
                                    frame:
                                        align (1.,1.)
                                        xysize (68,68)
                                        padding (3,3)
                                        background Solid("#271735ED")
                                        add Transform(face,xysize=(62,62),fit="contain")
                            else:
                                text forge_item_name(stack[0]) size 16
                            text mark align (1.,0.) size 32 color tint outlines [(2,"#160F20",0,0)]
                            text str(equipment_durability(stack)) yalign 1. size 20 color "#FFFFFF" outlines [(2,"#160F20",0,0)]
        else:
            frame:
                background Solid("#372341")
                xysize (width,150)
                text _("В инвентаре нет вещей для этого слота.") align (.5,.5) text_align .5 size 32 color "#E0C9EB"

        if selected:
            viewport:
                xysize (width, (246 if renpy.variant("touch") else 315) - reserved - (76 if reason else 0))
                mousewheel True
                draggable True
                vbox:
                    spacing 9
                    use item_card(selected[0],width-20,selected,baseline=equipped,hero=owner,protect=True)
                    if equipment_wearer(selected):
                        text squad_display_name(equipment_wearer(selected)) size 26 color "#FFD992"
                    if not gear_level_ok(selected,owner):
                        text _("Недостаточный уровень персонажа.") color "#FF929D" size 30
        if reason:
            text reason size 28 xmaximum width color "#FFD992"
        hbox:
            spacing 14
            if selected:
                textbutton _("Экипировать"):
                    id "equipment_apply"
                    style "modal_action_button" xpadding 36
                    text_size 31
                    sensitive (not gear_lock and not reason)
                    action Function(equipment_set, slot, selected[2], owner)
                textbutton (_("Сравнить") if equipped and equipped!=selected else _("Подробнее")) style "modal_action_button" xpadding 36 text_size 30 action Show("item_inspection",key=selected[0],piece=selected,other=equipped if equipped!=selected else None,hero=owner)
            if equipped:
                textbutton _("Снять"):
                    id "equipment_remove"
                    style "modal_action_button" xpadding 36
                    text_size 31
                    sensitive (not gear_lock)
                    action Function(equipment_set, slot, None, owner)

screen equipment_item_attributes(stack, show_stats=True):
    $ stats = equipment_item_stats(stack)
    $ data = gear_data(stack)
    $ quality = equipment_craft_quality(stack)
    $ condition = equipment_durability(stack)
    vbox:
        spacing 5
        text renpy.translate_string(_("Прочность · {now}/{maximum}")).format(now=condition, maximum=equipment_max_durability(stack)):
            size 30
            color ("#FFD992" if condition else "#FF929D")
        bar value StaticValue(condition,equipment_max_durability(stack)) xsize 400 ysize 16
        use gear_description(data)
        if quality is not None:
            text _("Качество: [quality]%") size 28 color "#FFD992"
        if not condition:
            text _("Сломано") size 28 color "#FF929D"
        if equipment_is_worn(stack):
            text _("Экипировано") size 28 color "#FFE4A3"
        if show_stats:
            for key, label in tuple(nyra_stat_labels) + equipment_stat_labels:
                if key in stats:
                    $ value = stats[key]
                    text "{} {:+d}".format(renpy.translate_string(label), value) size 29 color ("#83F2AE" if value > 0 else "#FF929D" if value < 0 else "#E0C9EB")

screen gear_description(data):
    if data:
        $ lv = data["item_level"]
        $ req = max(1,lv-max(5,min(15,gear_gap)))
        $ vp = data["reference_vp"]
        text _("Ур. [lv] · нужен ур. [req] · [vp] VP") size 28 color "#FFD992"
        if data.get("set_id"):
            $ title = gear_set_names[data["set_id"]]
            text _("Комплект · [title]") size 28 color "#99EBA8"
            if data["set_id"] in outfits:
                text ("9/9 · "+outfits[data["set_id"]]["description"]) size 24 color "#99EBA8"
            if data["set_id"]=="arachnid":
                text _("3 предмета · 55% опутать цель на 2 хода") size 25 color "#99EBA8"
            $ labels = dict(tuple(nyra_stat_labels)+equipment_stat_labels)
            for threshold, bonuses in sorted(power_sets[data["set_id"]].items()):
                $ line = ", ".join("{} +{}".format(renpy.translate_string(labels[k]),v) for k,v in bonuses.items())
                text _("Предметов [threshold] · [line]") size 24 color "#C5B4DB"
        use card_procs(data)

screen card_procs(data):
    vbox:
        spacing 5
        for effect in [e for e in data["effects"] if e["trigger"]!="passive"]:
            $ gauge = "HP" if effect["effect_id"]=="heal" else "MP"
            $ probability = round(effect["chance"]*100)
            $ gain = effect["magnitude"]
            if effect.get("awakened"):
                text aw_description(effect) size 26 color aw_colors[effect["tier"]]
            elif effect["effect_id"] in special_proc_names:
                $ proc = special_proc_names[effect["effect_id"]]
                text _("[proc] · [probability]% · [gain]") size 28 color "#99EBA8"
            elif effect["effect_id"] in dungeon_effect_specs:
                $ effect_name = renpy.translate_string(dungeon_effect_specs[effect["effect_id"]][0])
                $ duration = effect["duration_turns"]
                text _("[effect_name] · [probability]% · [duration] ход.") size 28 color "#99EBA8"
            else:
                text _("При атаке [probability]% · +[gain] [gauge]") size 28 color "#99EBA8"

screen gear_offer(data):
    use gear_description(data)
    $ q = data["quality_pct"]
    $ cur = data["durability_current"]
    $ mx = data["durability_max"]
    text _("Качество [q]% · [cur]/[mx]") size 28 color "#FFF1C1"
    $ values = dict(data["stats"],**data["negative_stats"])
    for stat, label in tuple(nyra_stat_labels)+equipment_stat_labels:
        if stat in values:
            text "{} {:+d}".format(renpy.translate_string(label),values[stat]) size 27 color ("#99EBA8" if values[stat]>0 else "#FF929D")
