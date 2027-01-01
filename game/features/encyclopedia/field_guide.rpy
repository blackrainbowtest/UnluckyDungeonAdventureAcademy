define bus_habitats = {
    "cave_moth":_("Поляна обряда"),"beetle":_("Шахта гильдии"),"crystal_crab":_("Шахта гильдии"),
    "rootling":_("Оранжерея"),"mana_wisp":_("Обсерватория"),"cave_bat":_("Погоня в лесу"),
    "blade_stalker":_("Погоня в лесу"),"shade_hound":_("Приют"),"basalt_construct":_("Депо"),"vishap":_("Свод шахты"),
}
define field_sites = {
    "slime":(_("Лес новичков · ручей и окраина"),_("Стоки академии")),
    "beetle":(_("Лес новичков · сторожка"),),
    "venom_spider":(_("Лес новичков · паучья ложбина"),),
    "cave_rat":(_("Стоки академии"),),"sewer_weaver":(_("Стоки · гнездо Ткачихи"),),
}

init python:
    def guide_records(key):
        # Each record represents one context, never a sum across different encounters.
        rows = []
        for site in field_sites.get(key,()):
            rows.append((site,1,"field"))
        if key in training_enemies:
            rows.append((_("Учебное подземелье"),1,"training"))
        if key in deep_cave_enemies or key in starter_cave_enemies or key=="beetle":
            minimum = 2 if key=="beetle" else deep_cave_enemies.get(key,{}).get("depth",1)
            if key=="cave_mimic":
                title = _("Начальная пещера · ловушка в сундуке")
            elif key=="beetle":
                title = _("Начальная пещера · подкрепление")
            else:
                title = _("Начальная пещера")
            for d in starter_cave_difficulties:
                if d>=minimum:
                    rows.append((title,d,"boss" if key=="stone_guardian" else "cave"))
                if key=="basalt_construct" and d>1:
                    rows.append((_("Начальная пещера · второй босс"),d,"boss"))
        waves = [str(i+1) for i,pack in enumerate(web_waves) if key in pack]
        if waves:
            rows.append((renpy.translate_string(_("Логово пауков · залы "))+", ".join(waves),1,"web"))
        if waves or key in web_reinforcements:
            rows.append((_("Логово пауков · повторно"),2,"web"))
        for npc,route in field_routes.items():
            if key==route[1] or key in route[2]:
                rows.append((renpy.translate_string(_("Патруль · "))+renpy.translate_string(route[0]),2,npc))
        for title in dict.fromkeys(bus_habitats[k] for k,pack in bus_packs.items() if key in pack):
            rows.append((renpy.translate_string(_("Сюжет · "))+renpy.translate_string(title),2,"story"))
        return rows

    def field_search_text(key):
        words = [encyclopedia_name(key)]+[renpy.translate_string(row[0]) for row in guide_records(key)]
        items = list(dungeon_material_groups[key])+list(dungeon_enemies[key].get("loot",{}))
        if key in essence_sources:
            items.append("essence_"+key)
        items.extend(route[3] for route in field_routes.values() if route[1]==key)
        return " ".join(words+[forge_item_name(k) for k in items]).casefold()

    def guide_odds(key,d,mode):
        notes = []
        if key in essence_sources:
            notes.append("{} · {}%".format(forge_item_name("essence_"+key),loot_percent(essence_sources[key][1])))
        budget = None
        if mode in ("cave","boss"):
            data = dungeon_enemy_stats(key,d)
            boss = mode=="boss"
            profile = "boss" if boss else data.get("loot_rank","normal")
            budget = max(power_resource_base[2],loot_budget(profile,data["level"],d))
            for item,n in data.get("loot",{}).items():
                notes.append("{} ×{} · 100%".format(forge_item_name(item),n))
            notes.append(renpy.translate_string(_("Бросок экипировки {:.1%} · рецепт {}%")).format(loot_equipment_chance(profile,d),loot_percent(25+5*d if boss else 10+4*d)))
            if boss:
                notes.append(renpy.translate_string(_("Ключ от сундука · {}%")).format(loot_percent(starter_cave_boss_key_drop_chance)))
        elif mode=="training":
            notes.append(renpy.translate_string(_("Рецепт · {}%")).format(loot_percent(8)))
            if training_enemies[key]["slime"]:
                notes.append(_("Слизь ×1 · 100%"))
        elif mode=="story":
            notes.append(_("За бой · зелье здоровья ×1 · 100%"))
            if key=="vishap":
                notes.append(_("Дополнительно · 5 медной руды, 2 зелья здоровья и Кольцо тлеющей искры · 100%"))
        elif mode=="web":
            if key=="forest_queen":
                notes.append(_("Задание · паучий щит и глаз · 100%") if d==1 else _("За зал · одна из трёх частей комплекта · по 33,33%"))
            else:
                notes.append(renpy.translate_string(_("Залы 1–3 · панцирь или сапоги · по {}% за зал")).format(loot_percent(25)/2))
            if d==2 and key in web_reinforcements:
                notes.append(_("Подкрепление · шанс появления 1 из 3 за зал"))
        elif mode in field_routes:
            route = field_routes[mode]
            if route[1]==key:
                notes.append(renpy.translate_string(_("Каждый выход · {} {}% отдельно · ещё 1 за третью победу")).format(forge_item_name(route[3]),loot_percent(patrol_chance)))
            else:
                notes.append(renpy.translate_string(_("Спутник · каждый третий выход, начиная с №{}")).format(1+route[2].index(key)))
        pool,chance,limit = material_table(key,d,budget)
        if pool:
            notes.insert(0,renpy.translate_string(_("По {:.2%} · ")).format(chance/len(pool))+", ".join(forge_item_name(k) for k in pool))
        return notes

    def guide_locations(key):
        groups = {}
        for site, depth, mode in guide_records(key):
            groups.setdefault(site, []).append((depth, mode))
        return groups.items()

    def guide_highlight_odds(note):
        import re
        return re.sub(r"\d+(?:[.,]\d+)?%|1 (?:из|in) 3",
            r"{color=#FFDB85}{b}\g<0>{/b}{/color}", renpy.translate_string(note))

screen field_guide(key, width=1790):
    vbox:
        xsize width
        spacing 14
        text _("Места встреч и добыча") id "field_guide_title" size 43 color "#F6E6B9" bold True
        text _("Шансы за победу. Выпадает один вид материалов. Еда может удвоить количество. Для экипировки нужен остаток бюджета, для рецепта — неизученное блюдо.") size 30 color "#D4C8DF" xmaximum width
        for site, encounters in guide_locations(key):
            frame:
                background Solid("#25263D")
                padding (26, 18)
                xsize width
                vbox:
                    spacing 10
                    hbox:
                        spacing 16
                        add Transform("images/ui/hud/hud_icon_world_map.webp", xysize=(58,58), fit="contain")
                        text renpy.translate_string(site) size 38 color "#FFD27F" bold True yalign 0.5 xmaximum (width-130)
                    for depth, mode in encounters:
                        add Solid("#57476A") xysize (width-52, 2)
                        hbox:
                            spacing 16
                            add Transform("images/ui/actions/bus_loot.webp", xysize=(50,50), fit="contain")
                            text renpy.translate_string(_("   ·   Сложность {}")).strip(" ·").format(depth) size 33 color "#C9BCFF" yalign 0.5
                        for note in guide_odds(key, depth, mode):
                            text guide_highlight_odds(note) size 31 color "#F1EBFF" xpos 66 xmaximum (width-124) substitute False
