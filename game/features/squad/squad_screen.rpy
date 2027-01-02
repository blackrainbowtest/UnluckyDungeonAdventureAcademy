init python:
    def squad_panel_art():
        def panel(name, fill, edge, border=2, dashed=False):
            dash = ' stroke-dasharray="10 8"' if dashed else ''
            svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="80" height="80">'
                   '<rect x="3" y="3" width="74" height="74" rx="14" fill="{}" stroke="{}" stroke-width="{}"{}/></svg>').format(fill, edge, border, dash)
            return Frame(im.Data(svg.encode("ascii"), "party_"+name+".svg"), 20, 20, tile=dashed)
        return {
            "empty": panel("empty","#211a2b","#5c4e69",2,True),
            "member": panel("member","#302539","#776281"),
            "focus": panel("focus","#453043","#f3c672",4),
            "hover": panel("hover","#43344e","#b399c5"),
            "action": panel("action","#362941","#90729f"),
            "growth": panel("growth","#25403f","#699e90"),
            "remove": panel("remove","#412431","#985562"),
        }

define party_panels = squad_panel_art()

style party_control_button is button:
    background party_panels["action"]
    hover_background party_panels["hover"]
    insensitive_background party_panels["empty"]
    padding (12, 5)
    ysize 74

style party_control_button_text is modal_button_text:
    size 28

screen nyra_squad_contents(panel_width, panel_height):
    default squad_view = {"selected": 0, "picker": None, "gear": None,
                          "equipment_slot": None, "equipment_selected": None}
    $ roster = ("nyra",) + squad_display_roster()
    $ active_index = squad_view["selected"]
    $ active_id = roster[active_index]
    $ locked = not squad_editable()
    if squad_view["gear"]:
        textbutton _("К отряду"):
            id "squad_gear_back"
            pos (66, 224)
            style "party_control_button"
            text_size 29
            action SetDict(squad_view, "gear", None)
        use nyra_equipment_contents(squad_view, panel_width, panel_height, squad_view["gear"])
    else:
        hbox:
            xalign 0.5
            ypos 241
            spacing 19
            for index, npc_id in enumerate(roster):
                button:
                    id ("squad_roster_" + str(index))
                    background party_panels["member" if npc_id else "empty"]
                    hover_background party_panels["hover"]
                    selected_background party_panels["focus"]
                    xysize (339, 232)
                    padding (12, 10)
                    selected (index == active_index)
                    sensitive (npc_id is not None or not locked)
                    alt (squad_display_name(npc_id) if npc_id else _("Добавить друга"))
                    action [SetDict(squad_view, "selected", index), SetDict(squad_view, "picker", index if npc_id is None else None)]
                    fixed:
                        if npc_id:
                            text "Lv. {}".format(member_level(npc_id)) size 26 color "#FFD992" pos (12,9)
                            add ("images/ui/combat/"+magic_type(npc_id)+".svg") pos (12,56) xysize (56,56)
                            if growth_pending(npc_id):
                                use tutorial_marker(287,22)
                            $ portrait = character_portrait(npc_id)
                            if portrait and renpy.loadable(portrait):
                                add Transform(portrait, xysize=(153, 140 if squad_story_guest(npc_id) else 158), fit="contain") align (0.5, 0.0)
                            else:
                                add Transform(squad_sprite(npc_id), xysize=(153, 140 if squad_story_guest(npc_id) else 158), fit="contain") align (0.5, 0.0)
                            if squad_story_guest(npc_id):
                                text _("Сюжетный союзник") id ("story_guest_"+npc_id) xalign .5 ypos 180 size 22 color "#FFD992"
                            text character_short_name(npc_id) align (0.5, 0.82 if squad_story_guest(npc_id) else 0.93) size 30 color "#FFF1DA" substitute False
                        else:
                            text "+" align (0.5, 0.36) size 78 color "#b09aba"
                            text _("Добавить друга") align (0.5, 0.9) size 28 color "#c5b4cf"

        if not locked and "lirissa" in squad_members and academy_current_lesson() and academy_current_lesson()[2] == "magic":
            text _("Лирисса ведёт урок магии. После звонка она вернётся в бой.") xalign 0.5 ypos 490 size 30 color "#FFD992"
        if locked:
            $ restriction = renpy.translate_string(squad_lock_hint())
            text (renpy.translate_string(_("Состав, позиции и прокачка спутников заблокированы.")) + " " + restriction) xalign 0.5 ypos 490 size 30 color "#FFD992"
        if squad_view["picker"] is not None:
            use squad_picker(squad_view, panel_width, panel_height)
        else:
            use squad_formation_editor(squad_view, roster, locked)

screen squad_picker(squad_view, panel_width, panel_height):
    $ friends = squad_recruits()
    vbox:
        pos (145, 553)
        xsize (panel_width - 290)
        spacing 20
        hbox:
            spacing 35
            text _("Друзья") size 42 color "#FFF1DA"
            if companion_busy("embertail"):
                text _("Эмбертейл на поединке до завтра") size 30 color "#FFD992"
            textbutton _("К построению") style "party_control_button" text_size 30 action SetDict(squad_view, "picker", None)
        if not friends:
            text _("Пригласить можно знакомых со статусом «Друзья» или выше (от 60% отношений).") size 34 color "#E9DCEF"
        else:
            viewport:
                id "squad_friend_list"
                xysize (panel_width - 290, panel_height - 715)
                mousewheel True
                draggable True
                scrollbars "vertical"
                vbox:
                    spacing 12
                    for npc_id in friends:
                        $ bond = character_friendship(npc_id)
                        button:
                            id ("squad_invite_" + npc_id)
                            background modal_surface("#2a1b38","#956ab4","#624472")
                            hover_background modal_surface("#493060","#ffda91","#a67451")
                            xsize (panel_width - 360)
                            padding (24,16)
                            hbox:
                                spacing 32
                                add character_portrait(npc_id) xysize (146,146) yalign .5
                                vbox:
                                    spacing 8
                                    xsize 650
                                    text squad_display_name(npc_id) size 38 color "#fff1da"
                                    hbox:
                                        spacing 14
                                        text renpy.translate_string(_("Ур. {}")).format(member_level(npc_id)) size 30 color "#ffd990"
                                        add game_art(character_heart) xysize (36,36)
                                        text "[bond]%" size 30 color "#ff9eca"
                                    bar value StaticValue(bond,100) xysize (590,12) left_bar Solid("#ec87b4") right_bar Solid("#523557") thumb None
                                use school_badge(magic_type(npc_id))
                                vbox:
                                    yalign .5
                                    text class_caption(npc_id) size 27 color "#dec3ff"
                                    if npc_id in squad_members:
                                        text _("В отряде") size 28 color "#9ae9cb"
                            action [SetDict(squad_view,"arrival",npc_id), Function(squad_assign, squad_view["picker"] - 1, npc_id), SetDict(squad_view, "picker", None)]

init python:
    def squad_passive_art(effect):
        if effect == "burn":
            return combat_symbol("effects","burn")
        if effect == "pickpocket":
            return "images/ui/treasure/coin.svg"
        return combat_symbol("stats", {"critical":"atk","rally":"spd","blind":"eva","armor_break":"def","sister_cover":"atk","freeze":"stun","slow":"spd","ice_wall":"mdef"}.get(effect,effect))

    def squad_orbit(dx,dy,delay,ghost,trans,st,at):
        t = max(0.,min(1.,(st-delay)/.38))
        angle = math.pi*t
        a,b = (1+math.cos(angle))*.5, math.sin(angle)*.5
        trans.xoffset = int(dx*a-dy*b)
        trans.yoffset = int(dy*a+dx*b)
        if ghost:
            trans.alpha = ghost*min(1.,t*7,(1.-t)*6)
        elif t>=1:
            trans.xoffset = (5,-4,2,0)[min(3,int((st-.38)/.035))]
        return 0 if st < .53 else None

transform squad_orbit_at(dx,dy,delay=0.,ghost=0.):
    subpixel True
    function renpy.curry(squad_orbit)(dx,dy,delay,ghost)

transform squad_arrival:
    alpha 0. zoom .55 yoffset -78
    easeout .24 alpha 1. zoom 1.15 yoffset 0
    easein .06 zoom .94 xoffset 6
    ease .06 zoom 1.04 xoffset -4
    ease .08 zoom 1. xoffset 0

transform squad_dust(angle,delay):
    alpha 0.
    pause delay
    alpha 1.
    easeout .22 xoffset int(90*math.cos(angle)) yoffset int(74*math.sin(angle)) alpha 0. zoom .35

screen squad_token(npc,dx,dy,entering):
    $ face = game_art(character_portrait(npc))
    $ moving = dx != 0 or dy != 0
    fixed:
        xysize (136,136)
        if moving:
            for shift in (-16,16):
                add Solid("#ffda94",xysize=(54,4)) pos (68,68+shift) anchor (.5,.5) at squad_orbit_at(dx,dy,.09,.66)
            for n in (3,2,1):
                add face xysize (98,98) fit "contain" pos (68,54) anchor (.5,.5) at squad_orbit_at(dx,dy,.036*n,.50-.11*n)
        fixed:
            xysize (136,136)
            align (.5,.5)
            if moving:
                at squad_orbit_at(dx,dy)
            elif entering:
                at squad_arrival
            add face xysize (98,98) fit "contain" pos (68,54) anchor (.5,.5)
            text character_short_name(npc) size 22 color "#ffe4b1" align (.5,.98) outlines [(2,"#180c22",0,0)]
        if moving or entering:
            for n in range(12):
                add "images/ui/treasure/star.svg" xysize (20,20) pos (68,68) anchor (.5,.5) at squad_dust(n*math.pi/6,.36 if moving else .22)

screen squad_formation_editor(squad_view, roster, locked):
    $ active_index = squad_view["selected"]
    $ active_id = roster[active_index]
    $ previous = squad_view.get("previous")
    if squad_view.get("arrival"):
        timer .5 action SetDict(squad_view,"arrival",None)
    if previous:
        timer .58 action SetDict(squad_view,"previous",None)
    vbox:
        pos (160, 535)
        spacing 8
        hbox:
            spacing 18
            $ presets = list(squad_formations)
            $ current = next((k for k in presets if squad_formations[k][1]==squad_formation),None)
            $ idx = presets.index(current) if current else 0
            for arrow in (-1,0,1):
                $ target_preset = presets[(idx+arrow)%len(presets)]
                textbutton (("◀" if arrow<0 else "▶") if arrow else squad_formations[current][0] if current else _("Своя расстановка")):
                    style "party_control_button"
                    text_size 27
                    xysize ((92 if arrow else 550),76)
                    sensitive (not locked and not previous)
                    action ([SetDict(squad_view,"previous",squad_formation),Function(squad_set_formation,target_preset)] if arrow else Show("formation_list",view=squad_view))
        fixed:
            xysize (810,566)
            for depth in (2,1,0):
                $ cx = (2-depth)*256
                text squad_lines[depth] pos (cx,0) xsize 244 text_align .5 size 28 color "#FFD992"
                text squad_line_tips[depth] pos (cx,37) xsize 244 text_align .5 size 19 color "#c5b4cf"
                for lane in range(3):
                    $ cell = (depth,lane)
                    $ occupant = squad_formation.index(cell) if cell in squad_formation else None
                    $ member = roster[occupant] if occupant is not None else None
                    button:
                        id ("squad_cell_{}_{}".format(depth,lane))
                        background party_panels["member" if member else "empty"]
                        hover_background party_panels["hover"]
                        selected_background party_panels["focus"]
                        pos (cx+20,120+lane*148)
                        xysize (204,138)
                        padding (0,0)
                        selected (occupant == active_index and active_id is not None)
                        sensitive (active_id is not None and not locked and not previous)
                        alt (squad_display_name(member) if member else squad_lines[depth])
                        action [SetDict(squad_view,"previous",squad_formation), Function(squad_move_member,active_index,cell)]
                        if not member:
                            text "+" size 38 color "#977da9" align (.5,.5)
            for index,npc in enumerate(roster):
                if npc:
                    $ depth,lane = squad_formation[index]
                    $ start = previous[index] if previous else (depth,lane)
                    fixed:
                        pos ((2-depth)*256+54,121+lane*148)
                        xysize (136,136)
                        use squad_token(npc,(depth-start[0])*256,(start[1]-lane)*148,squad_view.get("arrival")==npc)
    if active_id:
        $ stats = squad_allied_stats(active_id, squad_formation[active_index])
        vbox:
            pos (1100, 535)
            xsize 820
            spacing 6
            $ points = (player if active_id=="nyra" else companion_progress[active_id])["free_points"]
            $ skills = character_skill_points[active_id]
            textbutton _("Развитие  |  Характеристики [points]  |  Навыки [skills]"):
                id "squad_growth"
                style "party_control_button"
                background party_panels["growth"]
                xysize (820,76)
                text_size 27
                action Show("member_growth",owner=active_id)
            hbox:
                spacing 18
                $ neutral = squad_allied_stats(active_id,squad_formation[active_index],fed=False)
                $ baseline = sum(neutral[k] for k in satiety_stats[active_id])
                $ bonus = sum(stats[k]-neutral[k] for k in satiety_stats[active_id])
                $ percent = 100.0*bonus/max(1,baseline)
                text renpy.translate_string(_("Общая сытость {}% · {:+.1f}%")).format(satiety_value(active_id),percent) size 26 xsize 490 color "#FFD992" yalign 0.5
                if active_id == "nyra":
                    textbutton (nyra_styles[nyra_style][0] if nyra_style else _("Выбрать стиль")) style "party_control_button" xysize (312,66) text_size 25 action Show("nyra_style_picker")
                if active_id != "nyra":
                    textbutton _("Дать блюдо"):
                        id "squad_feed_member"
                        style "party_control_button"
                        xysize (312,66)
                        text_size 26
                        sensitive (squad_battle is None)
                        action Show("squad_feed_picker", npc_id=active_id)
            $ depth = squad_formation[active_index][0]
            text renpy.translate_string(_("В скобках — бонус позиции · {}")).format(renpy.translate_string(squad_lines[depth])) size 24 color "#e6c3ff"
            grid 2 5:
                allow_underfull True
                spacing 4
                for key, label in nyra_stat_labels:
                    $ extra = squad_line_bonuses[depth].get(key,0)
                    $ short = {"matk":_("Маг. атака"),"mdef":_("Маг. защита"),"mana":_("Запас маны")}.get(key,label)
                    frame:
                        background Solid("#3b3049" if not extra else "#244744")
                        padding (6,2)
                        xysize (408,38)
                        hbox:
                            spacing 8
                            add combat_symbol("stats",key) xysize (34,34)
                            text renpy.translate_string(short) size 23 xsize 191 color "#fff0da"
                            text str(stats[key]) xsize 58 text_align 1.0 size 24 color "#ffe59d"
                            if extra:
                                text "(+[extra])" size 23 color "#8df8bd"
            if active_id in combat_passives:
                $ passive_id = combat_passive_selected(active_id)
                $ passive_title = renpy.translate_string(combat_passives[active_id][passive_id][0])
                $ options = tuple(combat_passives[active_id])
                $ cursor = options.index(passive_id)
                text _("Пассивные способности") size 29 color "#FFD992" xalign .5
                hbox:
                    spacing 8
                    textbutton "◀" style "party_control_button" xysize (94,74) sensitive (not locked) action Function(combat_passive_select,active_id,options[cursor-1])
                    textbutton passive_title:
                        id "squad_passive_settings"
                        style "party_control_button"
                        text_size 28
                        xysize (616,74)
                        action Show("squad_passive_picker", npc_id=active_id)
                    textbutton "▶" style "party_control_button" xysize (94,74) sensitive (not locked) action Function(combat_passive_select,active_id,options[(cursor+1)%len(options)])
            if active_id != "nyra":
                hbox:
                    spacing 10
                    textbutton _("Экипировка"):
                        id "squad_member_gear"
                        style "party_control_button"
                        text_size 30
                        xysize (340 if not locked else 820,78)
                        action [SetDict(squad_view, "gear", active_id), SetDict(squad_view, "equipment_slot", None),
                                SetDict(squad_view, "equipment_selected", None)]
                    if not locked:
                        textbutton _("Заменить") style "party_control_button" xysize (240,78) action SetDict(squad_view, "picker", active_index)
                        textbutton _("Убрать") style "party_control_button" background party_panels["remove"] text_color "#ffc2be" xysize (220,78) action Function(squad_assign, active_index - 1, None)

screen squad_feed_picker(npc_id):
    modal True
    zorder 155
    $ title = renpy.translate_string(_("Дать блюдо · {name}")).format(name=squad_display_name(npc_id))
    $ portions = [(item_id, inventory_ingredient_portions(item_id)) for item_id, item in item_database.items() if item.get("edible") and inventory_has(item_id)]
    use nyra_player_panel(title, _("Закрыть"), Hide("squad_feed_picker"), (1160, 950), close_id="squad_feed_close"):
        vbox:
            pos (78, 150)
            xsize 1004
            spacing 16
            text renpy.translate_string(_("Общая сытость: {value}%")).format(value=satiety_value(npc_id)) size 36 color "#FFD992"
            text _("Сытость общая для отряда. Бонусы блюда получит выбранный герой.") size 27 color "#FFD992"
            $ active_food = ", ".join("{} +{}".format(renpy.translate_string(label), meal_effects(npc_id)[key]) for key, label in food_bonus_labels if key in meal_effects(npc_id))
            viewport:
                xysize (1004, 375)
                mousewheel True
                draggable True
                scrollbars "vertical"
                vbox:
                    spacing 8
                    if active_food:
                        text renpy.translate_string(_("До конца дня: {bonuses}")).format(bonuses=active_food) size 28 xmaximum 940 color "#9AE9CB"
                    if portions:
                        for item_id, amount in portions:
                            $ food_name = renpy.translate_string(item_database[item_id]["name"])
                            $ caption = renpy.translate_string(_("{food} ×{amount} · +{points} сытости")).format(food=food_name, amount=amount, points=food_satiety_points(item_id))
                            button:
                                id ("squad_feed_" + item_id)
                                style "inventory_tab_button"
                                xsize 940
                                yminimum 76
                                action Function(inventory_eat_food, item_id, eater=npc_id)
                                text caption size 31 substitute False yalign 0.5
                    else:
                        text _("В сумке нет еды.") size 34 color "#E9DCEF"

screen squad_passive_picker(npc_id):
    modal True
    zorder 155
    $ title_template = renpy.translate_string(_("Пассивные способности · {name}"))
    $ title = title_template.format(name=character_short_name(npc_id))
    if not squad_editable():
        $ title = _("Пассивные способности · только просмотр")
    $ chosen = combat_passive_selected(npc_id)
    $ touch = renpy.variant("touch")
    key "game_menu" action Hide("squad_passive_picker")
    use nyra_player_panel(title, _("Закрыть"), Hide("squad_passive_picker"), (1460, 950), close_id="squad_passive_close"):
        vbox:
            pos (64, 155)
            xsize 1332
            spacing 12
            for passive, (name, description, _base, _effect) in combat_passives[npc_id].items():
                $ rank = combat_passive_rank(passive)
                $ chance = combat_passive_chance(npc_id, passive)
                $ summary = renpy.translate_string(_("Уровень {rank} · шанс {chance}%")).format(rank=rank, chance=chance)
                button:
                    id ("squad_passive_" + passive)
                    style "inventory_tab_button"
                    xfill True
                    yminimum (162 if touch else 145)
                    selected (passive == chosen)
                    sensitive squad_editable()
                    action Function(combat_passive_select, npc_id, passive)
                    hbox:
                        spacing 24
                        add squad_passive_art(_effect) xysize (96,96) yalign .5
                        vbox:
                            xsize 1140
                            spacing 6
                            text renpy.translate_string(name) size 36 color ("#FFE2A3" if passive == chosen else "#FFF1DA")
                            text summary size 29 color "#DDBBFA" substitute False
                            text renpy.translate_string(description) size 29 color "#E9DCEF"
            if npc_id != "nyra":
                $ available_skills = character_skill_points[npc_id]
                textbutton _("Вложить очки навыков · [available_skills]"):
                    style "modal_action_button"
                    xsize 1250
                    ysize 112
                    action Show("member_growth",owner=npc_id,open_skills=True)

screen nyra_role_picker(owner="nyra", creating=True):
    modal True
    zorder 210
    key "game_menu" action Hide("nyra_role_picker")
    use nyra_player_panel(_("Подкласс"), _("Закрыть"), Hide("nyra_role_picker"), (1800,1050)):
        vbox:
            pos (95,175)
            spacing 26
            text (class_caption(owner)+" · "+class_growth(owner)) size 38 color combat_gold
            text _("Класс закреплён. Подкласс даёт ещё +1 за уровень. Вложенные очки сохраняются.") size 30 xmaximum 1560
            grid 2 3:
                spacing 18
                for role in growth_roles:
                    button:
                        id ("subclass_"+role)
                        style "modal_action_button"
                        xysize (770,180)
                        selected (hero_subclass(owner)==role)
                        action [Function(creation_role,role) if creating else Function(choose_subclass,owner,role),Hide("nyra_role_picker")]
                        vbox:
                            align (.5,.5)
                            spacing 10
                            text renpy.translate_string(growth_roles[role][0]) size 40 color "#FFE2A3" xalign .5
                            text role_summary(role) size 32 color "#FFF1DA" xalign .5

screen member_growth(owner,open_skills=False,lesson=False):
    $ close_growth = Return() if lesson else Hide("member_growth")
    modal True
    zorder 165
    key "game_menu" action close_growth
    $ title = "{} · {} · Ур. {}".format(squad_display_name(owner),class_caption(owner),member_level(owner))
    use nyra_player_panel(title,_("Закрыть"),close_growth,(2040,1310)):
        fixed:
            pos (110,160)
            xysize (1820,1090)
            use growth_body(owner,open_skills)

screen growth_body(owner,open_skills=False):
    default school = magic_type(owner)
    default draft = {}
    default skills_tab = open_skills
    $ record = player if owner=="nyra" else companion_progress[owner]
    $ level = member_level(owner)
    $ role = hero_subclass(owner)
    $ stats_left = record["free_points"]-sum(draft.get(k,0) for k,label in nyra_stat_labels)
    $ skill_left = character_skill_points[owner]-sum(draft.get(k,0) for k in growth_skills(owner))
    $ stats = squad_allied_stats(owner)
    $ projected = squad_allied_stats(owner,pending=draft) if draft else stats
    $ xp = record["exp"]-player_exp_for_level(level)
    $ needed = player_exp_for_level(level+1)-player_exp_for_level(level)
    $ can_edit = growth_can_edit(owner)
    $ lock_hint = squad_lock_hint() if not can_edit else None
    $ point_hint = _("Нет свободных очков навыков") if skills_tab else _("Нет свободных очков характеристик")
    $ no_points = not (skill_left if skills_tab else stats_left) and not sum(draft.values())
    vbox:
        xsize 1810
        spacing 16
        $ example = dungeon_enemy_stats(last_studied_stats) if last_studied_stats and not skills_tab and can_edit and (stats_left or any(draft.values())) else None
        hbox:
            spacing 32
            text class_growth(owner) size 26 color "#FFD992"
            textbutton (renpy.translate_string(growth_roles[role][0])+" · "+role_summary(role)):
                id "subclass_open"
                style "inventory_tab_button"
                text_size 24
                sensitive (can_edit and not any(draft.values()))
                action Show("nyra_role_picker",owner=owner,creating=False)
            if owner != "nyra":
                $ rate_now = catchup_rate(level, player["level"])
                $ last_bonus = record.get("last_catchup", (0,0,0))
                text renpy.translate_string(_("Опыт +{}% · последняя награда {} (+{} за разницу ур. {})")).format(rate_now, last_bonus[0]+last_bonus[1],last_bonus[1],last_bonus[2]) size 25 color "#A9EDC2" substitute False
            if example:
                text renpy.translate_string(_("Физ. удар · {}")).format(encyclopedia_name(last_studied_stats)) size 28 color "#A9EDC2" substitute False
        hbox:
            spacing 30
            use xp_meter(xp,needed)
            use school_badge(magic_type(owner))
            text (arcana[magic_type(owner)][0]+(_(" · Резонанс +20%") if resonance(squad_display_roster(),magic_type(owner)) else "")) size 30 color "#ffd891" yalign .5
        hbox:
            spacing 20
            textbutton _("Характеристики · [stats_left]") style "modal_action_button" xysize (570,100) selected (not skills_tab) action SetLocalVariable("skills_tab",False)
            textbutton _("Навыки · [skill_left]") style "modal_action_button" xysize (570,100) selected (skills_tab==True) action SetLocalVariable("skills_tab",True)
            textbutton _("Магия · [skill_left]") style "modal_action_button" xysize (570,100) selected (skills_tab=="magic") action SetLocalVariable("skills_tab","magic")
        hbox:
            viewport:
                id "growth_scroll"
                xysize (1766,615)
                draggable True
                mousewheel True
                vbox:
                    spacing 14
                    if skills_tab=="magic":
                        hbox:
                            spacing 10
                            for element in arcana:
                                button:
                                    style "inventory_tab_button"
                                    xysize (196,88)
                                    padding (6,4)
                                    selected (element==school)
                                    action SetLocalVariable("school",element)
                                    hbox:
                                        spacing 5
                                        use school_badge(element,46)
                                        text arcana[element][0] size 25 yalign .5
                        hbox:
                            spacing 24
                            textbutton _("Сделать основной") style "modal_button" sensitive (can_edit and school!=magic_type(owner)) action Function(change_focus,owner,school)
                            text renpy.translate_string(_("Основная школа — {}   |   3 героя одной школы дают +20% силы её заклинаниям")).format(arcana[magic_type(owner)][0]) size 26 yalign .5 color "#ffe8ae"
                        text _("Общие очки с навыками · +8 п.п. базовой силы за ранг до бонуса класса.") size 26
                        for i,name in enumerate(arcana[school][2]):
                            $ key = spell_key(owner,school,i)
                            $ rank = spell_rank(owner,school,i)+draft.get(key,0)
                            hbox:
                                spacing 18
                                use school_badge(school)
                                text name size 32 xsize 410 yalign .5
                                $ mana_cost, strength = spell_details(dict(side="ally",key=owner),school,i,draft.get(key,0))
                                text "{} MP · {}".format(mana_cost,spell_summary(school,i,strength,owner)) size 25 xsize 798 yalign .5
                                use growth_controls(owner,draft,key,can_edit,skill_left>0 and rank<=growth_skill_cap,rank)
                    elif skills_tab:
                        text _("Очко даёт +2 п.п. к шансу. Практика тоже повышает шанс. Действует выбранный талант.") size 29 color "#DDBBFA" xmaximum 1680
                        text _("Приёмы можно применять вручную раз за бой. Выбранный талант также срабатывает автоматически.") size 27 color "#A9EDC2"
                        for key,(name,description,base,effect) in combat_passives[owner].items():
                            $ equipped = combat_passive_selected(owner)==key
                            $ invested = character_skill_ranks.get(key,0)+draft.get(key,0)
                            $ chance = combat_passive_chance(owner,key)+2*draft.get(key,0)
                            frame:
                                background Solid("#563950" if equipped else "#271D38")
                                padding (18,14)
                                hbox:
                                    spacing 20
                                    add squad_passive_art(effect) xysize (90,90) yalign .5
                                    vbox:
                                        xsize 965
                                        text "{}{} · {}/{} · {}%".format("✓ " if equipped else "",renpy.translate_string(name),invested,growth_skill_cap,chance) size 36 color "#FFE2A3"
                                        bar value StaticValue(invested, growth_skill_cap) xsize 930 ysize 8 left_bar Solid("#EDBF73") right_bar Solid("#594868")
                                        text renpy.translate_string(description) size 29 color "#E9DCEF"
                                    use growth_controls(owner,draft,key,can_edit,skill_left>0 and invested<growth_skill_cap)
                        if innate_actions.get(owner):
                            text _("Встроенные навыки") size 32 color combat_gold
                            for entry in innate_actions[owner]:
                                $ key = innate_key(owner,entry)
                                $ rank = active_rank(owner,entry)+draft.get(key,0)
                                hbox:
                                    spacing 22
                                    add active_art(owner,entry) xysize (80,80) fit "contain"
                                    text active_caption(owner,entry) size 30 xsize 610 yalign .5
                                    text innate_upgrade(entry) size 26 xsize 500 yalign .5 color "#A9EDC2"
                                    use growth_controls(owner,draft,key,can_edit,skill_left>0 and rank<=growth_skill_cap,rank)
                    else:
                        grid 2 5:
                            spacing 16
                            allow_underfull True
                            for key,label in nyra_stat_labels:
                                $ amount = draft.get(key,0)
                                $ value = projected[key]
                                fixed:
                                    xysize (845,106)
                                    add Transform(nyra_creation_art+"stats/stat_row_bg.webp",xysize=(845,106))
                                    vbox:
                                        xpos 26
                                        yalign .5
                                        xsize 458
                                        text renpy.translate_string(label) size 32 color "#FFF1DA"
                                        if can_edit and (amount or stats_left>0):
                                            text growth_projection(owner,stats,draft,key,example,projected) size 21 color "#A9EDC2" substitute False
                                    use growth_controls(owner,draft,key,can_edit,stats_left>0,value,490)
                            fixed:
                                xysize (845,106)
                                $ hp_rate,mp_rate = attribute_recovery(projected["vit"],projected["atk"],projected["def"],projected["mana"],projected["matk"])
                                $ safe = safe_spell_mp(projected["control"],projected["matk"],projected["mana"],1,True,owner)
                                vbox:
                                    align (.5,.5)
                                    text renpy.translate_string(_("За ход от характеристик · +{} HP · +{} MP")).format(hp_rate,mp_rate) size 26 color "#A9EDC2"
                                    text renpy.translate_string(_("Безопасно · основная школа, ур. 1 · {} MP")).format(safe) size 26 color "#FFD992"
            vbar value YScrollValue("growth_scroll") style "nyra_inventory_scrollbar" xysize (34,615) unscrollable "hide"


        if not can_edit:
            frame:
                background modal_surface("#39243A", "#CE995A", "#755437")
                xysize (1810,122)
                vbox:
                    align (.5,.5)
                    text _("Характеристики, навыки и магия · только просмотр") size 36 color "#FFD992" xalign .5
                    text (lock_hint or _("Познакомьтесь с персонажем и повысьте дружбу до 60.")) size 32 color "#FFF1DA" xalign .5
        else:
            hbox:
                spacing 22
                textbutton (point_hint if no_points else _("Сохранить")) text_size (30 if no_points else 36) style "modal_primary_button" xysize (750,122) sensitive (can_edit and sum(draft.values())>0) action Function(growth_save,owner,draft)
                textbutton _("Сбросить изменения") style "modal_action_button" xysize (850,122) action Function(draft.clear)


screen growth_controls(owner,draft,key,can_edit,available,value=None,left=0):
    $ invested = draft.get(key,0)
    $ title = dict(nyra_stat_labels).get(key) or next((active_caption(owner,a) for a in innate_actions.get(owner,()) if innate_key(owner,a)==key), None) or combat_passives[owner].get(key,(_("Заклинание"),))[0]
    fixed:
        xpos left
        yalign .5
        xysize (330,100)
        use nyra_creation_stat_button(key,title,False,0,Function(growth_adjust,owner,draft,key,-1),can_edit and invested>0)
        add Transform(nyra_creation_art+"stats/stat_value.webp",xysize=(134,68)) align (.5,.5)
        text (str(value) if value is not None else "+{}".format(invested)) align (.5,.5) size 37 color ("#A9EDC2" if invested else "#FFF1C1")
        use nyra_creation_stat_button(key,title,True,258,Function(growth_adjust,owner,draft,key,1),can_edit and available)

screen formation_list(view):
    modal True
    zorder 178
    key "game_menu" action Hide("formation_list")
    use nyra_player_panel(_("Построение"),_("Закрыть"),Hide("formation_list"),(1050,620)):
        vbox:
            pos (100,176)
            spacing 18
            for key,(title,positions) in squad_formations.items():
                textbutton title style "modal_button" xysize (850,106) action [SetDict(view,"previous",squad_formation),Function(squad_set_formation,key),Hide("formation_list")]


translate english strings:
    old "Общие очки с навыками · +8 п.п. базовой силы за ранг до бонуса класса."
    new "Shared skill points · +8 base power points per rank before class bonuses."
