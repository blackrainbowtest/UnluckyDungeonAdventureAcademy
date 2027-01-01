default protected_items = set()

init python:
    def card_token(stack):
        return (stack[0],stack[2] if equipment_is_unit(stack) else None)

    def item_protected(stack):
        return bool(stack and card_token(stack) in protected_items)

    def card_toggle(stack):
        token = card_token(stack)
        if token in protected_items:
            protected_items.remove(token)
            renpy.notify(_("Защита снята"))
        else:
            protected_items.add(token)
            renpy.notify(_("Вещь защищена") if equipment_is_unit(stack) else _("Защищены все стопки этого предмета"))

    def card_set_parts(owner, name):
        parts = {}
        for serial in equipment_loadout(owner).values():
            piece = equipment_stack(serial)
            if piece and equipment_durability(piece) and gear_data(piece).get("set_id")==name:
                parts[item_database[piece[0]]["slot"]] = gear_data(piece)["reserved_set_pp"]
        return sorted(parts.values())

    def card_stats(data, stack):
        if equipment_is_unit(stack):
            return equipment_modifiers(stack)
        stats = dict(data["stats"], **data["negative_stats"])
        for effect in data["effects"]:
            if effect["trigger"]=="passive":
                key = effect["effect_id"]
                stats[key] = stats.get(key,0)+effect["magnitude"]
        return stats

transform card_enter:
    on show:
        alpha 0.0 yoffset 18
        easeout .16 alpha 1.0 yoffset 0

screen item_card(key, wide, piece=None, instance=None, baseline=None, hero="nyra", protect=False, quote=None, framed=True):
    $ row = item_database[key]
    $ rarity_name, rim = item_rarity(key)
    $ info = gear_data(piece) if equipment_is_unit(piece) else instance
    $ inner = wide-64
    $ font_px = 33 if renpy.variant("touch") else 29
    $ worth = quote if quote is not None else (card_sale_value(key,piece) if piece else None)
    frame:
        at card_enter
        xsize wide
        background Solid(rim if framed else "#151320")
        padding ((4,4) if framed else (0,0))
        frame:
            background Solid("#151320")
            padding (28,23)
            vbox:
                xsize inner
                spacing 13
                $ picture = equipment_icon(key)
                hbox:
                    spacing 16
                    if picture:
                        fixed:
                            xysize (96,96)
                            add CardWash(rim,96,96)
                            if row.get("rarity") in ("legendary","mythical","unique"):
                                for sx,sy,delay in ((4,40,.1),(70,76,.85),(28,80,1.7)):
                                    text "✦" size 24 color rim pos (sx,sy) at card_glint(delay)
                            add Transform(picture,xysize=(90,90),fit="contain") align (.5,.5)
                    vbox:
                        xsize (inner-(106 if protect else 0)-(112 if picture else 0))
                        spacing 5
                        text renpy.translate_string(row["name"]) size (font_px+13) bold True color rim substitute False
                        text (renpy.translate_string(rarity_name) + (renpy.translate_string(_("  •  Ур. {}")).format(info["item_level"]) if info else "")) size (font_px-2) color "#C6BFD2"
                    if protect:
                        button:
                            xysize (90,86)
                            padding (0,0)
                            background Solid("#352D41")
                            hover_background Solid("#584569")
                            action Function(card_toggle,piece)
                            alt (_("Снять защиту") if item_protected(piece) else _("Защитить от продажи и удаления"))
                            add Transform("images/ui/treasure/lock.svg",xysize=(49,62),alpha=1.0 if item_protected(piece) else .35) align (.5,.5)
                add Solid("#494354") xysize (inner,2)
                if info:
                    $ stats = card_stats(info,piece)
                    $ old = equipment_modifiers(baseline) if baseline else {}
                    $ labels = dict(tuple(nyra_stat_labels)+equipment_stat_labels)
                    $ labels.update({"mdef":_("Маг. защита"),"critical_chance":_("Крит. шанс"),"matk":_("Маг. атака")})
                    $ keys = [k for k in labels if k in stats or k in old]
                    for idx in range(0,len(keys),2):
                        hbox:
                            spacing 26
                            for stat in keys[idx:idx+2]:
                                $ val = stats.get(stat,0)
                                $ delta = val-old.get(stat,0) if baseline else 0
                                $ suffix = " ({:+d})".format(delta) if delta else ""
                                $ unit = "%" if stat=="critical_chance" or labels[stat].endswith(", %") else ""
                                vbox:
                                    xsize ((inner-26)//2)
                                    text "{} {:+d}{}{}".format(renpy.translate_string(labels[stat]).removesuffix(", %"),val,unit,suffix) id ("equipment_delta_"+stat if baseline else "card_"+key+"_"+stat) bold True size (font_px-1) color ("#91EFAC" if delta>0 else "#FF909D" if delta<0 or val<0 else "#FAF7FF")
                    $ condition = info["durability_current"]
                    $ maximum = info["durability_max"]
                    $ grade = info["quality_pct"]
                    hbox:
                        spacing 30
                        use card_meter(_("Прочность"),condition,maximum,"#FF786C" if 4*condition<=maximum else "#FFCA69",(inner-30)//2)
                        use card_meter(_("Качество"),grade,None,"#66DCCA",(inner-30)//2)
                    $ req = max(1,info["item_level"]-max(5,min(15,gear_gap)))
                    if req>1:
                        text _("Требуется уровень [req]") size (font_px-3) color "#FFDB98"
                    for proc in info["effects"]:
                        use card_effect_block(proc,equipment_wearer(piece) or hero,inner)
                    $ group = info.get("set_id")
                    if group:
                        add Solid("#494354") xysize (inner,2)
                        $ parts = card_set_parts(hero,group)
                        $ cost = 0
                        $ active = True
                        text renpy.translate_string(gear_set_names[group]) size (font_px+4) bold True color "#FFCA7D"
                        for n,bonus in sorted(power_sets[group].items()):
                            $ cost += sum(power_cost(k,v) for k,v in bonus.items())
                            $ active = active and len(parts)>=n and cost<=sum(parts[:n])
                            $ caption = ", ".join("{} +{}".format(renpy.translate_string(labels[k]),v) for k,v in bonus.items())
                            text "{}/{}   {}".format(min(len(parts),n),n,caption) size font_px color ("#99F4AD" if active else "#AEA7BD")
                        if group=="arachnid":
                            text _("При полном наборе • 55% опутать цель на 2 хода") size font_px color ("#99F4AD" if len(parts)>=3 else "#AEA7BD")
                        if group in outfits:
                            text ("9/9  •  "+renpy.translate_string(outfits[group]["description"])) size font_px color ("#99F4AD" if len(parts)>=9 else "#AEA7BD")
                if row.get("description"):
                    text renpy.translate_string(row["description"]) size (font_px-2) color "#CDC6D8"
                $ quality = inventory_food_quality(piece) if piece else 100
                if quality < 100:
                    text _("Качество блюда: [quality]%") size font_px color "#FFD992"
                if row.get("food_bonus") or quality<100:
                    text food_bonus_text(key,quality) size font_px color "#A3EDAF"
                elif row.get("effect"):
                    text renpy.translate_string(row["effect"]) size font_px color "#A3EDAF"
                if row.get("edible"):
                    text renpy.translate_string(_("Сытость: +{points}")).format(points=food_satiety_points(key)) size font_px color "#FFDC9D"
                if piece and len(piece)>2 and (key in tonic_items or key in ("health_potion","mana_potion","energy_drink")):
                    text alchemy_caption(piece[2],key) size font_px color "#91F5DE"
                if piece and not worth:
                    add Solid("#494354") xysize (inner,2)
                    text _("Не продаётся") color "#B6AAC6" size font_px
                if worth:
                    add Solid("#494354") xysize (inner,2)
                    hbox:
                        spacing 14
                        text (_("Цена") if quote is not None else _("При продаже")) size font_px color "#DAD4E4" yalign .5
                        add "images/ui/treasure/coin.svg" xysize (39,39) yalign .5
                        text str(worth) size (font_px+2) bold True color "#FFE3A0" yalign .5

screen comparison_column(piece, hero, heading, baseline=None):
    vbox:
        xsize 1000
        spacing 16
        text heading size 39 color "#F1D098"
        frame:
            xysize (1000,980)
            padding (4,4)
            background Solid(item_rarity(piece[0])[1])
            fixed:
                add Solid("#151320")
                viewport:
                    draggable True
                    mousewheel True
                    use item_card(piece[0],992,piece,hero=hero,baseline=baseline,protect=True,framed=False)

screen item_inspection(key, piece=None, other=None, hero="nyra"):
    modal True
    zorder 299
    key "game_menu" action Hide("item_inspection")
    button:
        xfill True
        yfill True
        background Solid("#0C0916")
        action Hide("item_inspection")
    if other:
        hbox:
            align (.5,.5)
            spacing 30
            use comparison_column(other,hero,_("Экипировано"))
            use comparison_column(piece,hero,_("Выбрано  •  разница в скобках"),other)
    else:
        viewport:
            align (.5,.55)
            xysize (1000,1100)
            draggable True
            mousewheel True
            use item_card(key,1000,piece,hero=hero,protect=bool(piece))
    textbutton "×" style "modal_close_button" align (.96,.06) action Hide("item_inspection")
