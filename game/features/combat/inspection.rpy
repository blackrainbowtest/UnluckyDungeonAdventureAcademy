init python:
    def inspection_focus(battle, side=None):
        side = side or battle.inspection_side
        current = battle.inspected_unit(side)
        return current if current["hp"] else next(iter(battle.living(side)),current)

define inspection_stats = (
    ("atk", _("Атака")), ("def", _("Защита")),
    ("matk", _("Маг. атака")), ("mdef", _("Маг. защита")),
    ("spd", _("Скорость")), ("eva", _("Уклонение")),
    ("control", _("Контроль")), ("vit", _("Выносливость")), ("mana", _("Магический запас")),
)

screen squad_inspection(battle, close_panel):
    $ side = battle.inspection_side
    $ display = inspection_focus(battle)
    $ roster = battle.living(side)
    $ index_now = roster.index(display) if display in roster else 0
    $ friendly = side=="ally"
    $ role_title = hero_classes[display["key"]][0] if friendly else enemy_growth[display["data"]["role"]][0]
    $ subtitle = renpy.translate_string(role_title)
    if friendly and squad_story_guest(display["key"]):
        $ subtitle += "  ·  " + renpy.translate_string(_("Сюжетный союзник"))
    if not friendly:
        $ subtitle += "  ·  "+renpy.translate_string(_("Клеток: {}")).format(len(squad_cells(display)))
    fixed:
        id "inspection_panel"
        pos ((1392 if friendly else 48),134)
        xysize (1120,980)
        button:
            xfill True
            ysize 940
            background None
            action NullAction()
        add (radial_dir+"inspection.svg")
        add (radial_dir+"inspect.webp") pos (60,50) xysize (88,88)
        text _("Осмотр") pos (157,94) yanchor .5 size 40 color "#fff3e2"
        hbox:
            pos (384,53)
            spacing 14
            for team,title in (("ally",_("Союзники")),("enemy",_("Противники"))):
                textbutton title:
                    id ("inspect_tab_"+team)
                    style "combat_command"
                    xysize (262,84)
                    padding (10,4)
                    text_size 32
                    background modal_surface("#261b35","#746780","#3c2b47")
                    selected_background modal_surface("#55395e","#f0e9ff","#ad93be")
                    selected side==team
                    action Function(squad_select_on_field,battle,inspection_focus(battle,team)["key"],False)
        textbutton "×":
            id "inspect_close"
            style "combat_command"
            pos (964,51)
            xysize (92,86)
            padding (0,0)
            text_size 54
            alt _("Закрыть")
            background None
            hover_background None
            action close_panel
        for direction, symbol in ((-1,"◀"),(1,"▶")):
            button:
                alt symbol
                id ("inspect_prev" if direction<0 else "inspect_next")
                style "combat_command"
                pos ((47 if direction<0 else 983),194)
                xysize (90,120)
                padding (0,0)
                add (radial_dir+"inspect_arrow.svg") align (.5,.5) xzoom (-1 if direction>0 else 1) alpha (1. if len(roster)>1 else .28)
                background None
                insensitive_background None
                hover_background None
                sensitive len(roster)>1
                action Function(squad_select_on_field,battle,roster[(index_now+direction)%len(roster)]["key"],False)
        # Recenter on selection. Horizontal dragging only scrolls the strip.
        for focus_id index focus_id in (display["key"],):
            viewport:
                id "inspect_portraits"
                pos (140,161)
                xysize (840,198)
                draggable True
                mousewheel "horizontal"
                xinitial max(0,168*index_now-336)
                hbox:
                    null width max(0,(840-len(roster)*168)//2)
                    for n,unit in enumerate(roster):
                        $ picked = unit is display
                        button:
                            id ("inspect_portrait_"+unit["key"])
                            xysize (168,196)
                            padding (0,0)
                            background None
                            hover_background None
                            alt unit["name"]
                            action Function(squad_select_on_field,battle,unit["key"],False)
                            fixed:
                                if picked:
                                    add (radial_dir+"halo.svg") xysize (166,166) xalign .5
                                add (radial_dir+"inspect_ring.svg") xalign .5 ypos 11
                                $ portrait = Transform(combat_portrait(side,unit["entity"]), xysize=(116,116), fit="cover")
                                add AlphaMask(portrait,radial_dir+"inspect_mask.svg") pos (84,82) anchor (.5,.5) alpha (1. if picked else .74)
                                text ("№ {}".format(n+1) if not friendly else unit["name"]) xcenter 84 ypos 154 size 25 color (combat_gold if picked else combat_muted) substitute False
        $ heading = "{}  ·  Lv. {}".format(display["name"],display["level"])
        add Transform(Text(heading,size=34,color=combat_gold,layout="nobreak",substitute=False),xysize=(555,47),fit="contain") xpos 66 ycenter 398
        add Transform(Text(subtitle,size=27,color="#d9cfe5",layout="nobreak",substitute=False),xysize=(412,38),fit="contain") xpos 1054 xanchor 1.0 ycenter 398
        hbox:
            pos (66,435)
            spacing 30
            for resource,tint in (("hp","#6eddaf"),("mp","#86bdff")):
                $ current,cap = display[resource],display["max_"+resource]
                fixed:
                    xysize (479,61)
                    add combat_symbol("effects",resource) xysize (49,49)
                    text resource.upper() pos (62,0) size 27 color tint
                    text "{} / {}".format(current,cap) xpos 479 xanchor 1.0 size 28 color combat_ink
                    bar value current range max(1,cap) pos (62,40) xysize (417,13) left_bar Solid(tint) right_bar Solid("#51405f")
        grid 2 5:
            pos (66,511)
            xspacing 30
            yspacing 3
            for stat,title in inspection_stats:
                $ value = battle.effective_speed(display) if stat=="spd" else battle.stat(display,stat)
                $ delta = value-display["stats"].get(stat,5)
                fixed:
                    xysize (479,46)
                    add Solid("#ab89df13")
                    add combat_symbol("stats",stat) xysize (38,38) pos (8,4)
                    text title xpos 62 yalign .5 size 26 color "#e8ddeb"
                    text (str(value)+(" ({:+})".format(delta) if delta else "")) xpos 466 xanchor 1.0 yalign .5 size 26 color ("#96efba" if delta>0 else "#ff928b" if delta<0 else combat_gold)
            textbutton _("Памятка боя"):
                id "battle_guide"
                style "modal_action_button"
                xysize (479,46)
                padding (4,2)
                text_size 27
                action Show("stream_training",stream=False,review=True)
        for info_key index info_key in (display["key"],):
            viewport:
                id "inspect_notes"
                pos (66,764)
                xysize (988,119)
                draggable True
                mousewheel True
                scrollbars "vertical"
                vscrollbar_xsize 9
                vscrollbar_base_bar Solid("#4c3a5d")
                vscrollbar_thumb Solid("#d6c7e7")
                vscrollbar_unscrollable "hide"
                vbox:
                    spacing 8
                    xsize 950
                    if friendly:
                        $ hp_gain,mp_gain = battle.turn_recovery(display)
                        text renpy.translate_string(_("От характеристик за ход · +{} HP · +{} MP · Контратака {}%")).format(hp_gain,mp_gain,battle.counter_chance(display)) size 26 color combat_gold
                    elif display["data"].get("arm_hp"):
                        text "{} · {}/{} HP".format(renpy.translate_string(dungeon_part_name(display["data"])),display["arm"],display["data"]["arm_hp"]) size 26 color combat_gold
                    $ statuses = combat_statuses(display)
                    text renpy.translate_string(_("Эффекты · {}")).format(len(statuses)) size 26 color "#cfc2e3"
                    for symbol,caption,duration,positive in statuses:
                        button:
                            padding (8,4)
                            background Solid("#372447")
                            hover_background Solid("#563762")
                            action Show("combat_status_info",symbol=symbol,caption=caption,duration=duration)
                            hbox:
                                spacing 14
                                add combat_symbol("effects",symbol) xysize (48,48)
                                text caption size 25 xsize 740 yalign .5 color ("#a7f0c4" if positive else "#ffb5ab") substitute False
                                text ("×{}".format(duration) if duration else "—") yalign .5 size 26 color combat_gold
                    if statuses:
                        text _("× — осталось ходов носителя") size 23 color combat_muted
                    if not friendly:
                        use combat_known_monster_facts(display["entity"])

translate english strings:
    old "Противники"
    new "Enemies"
