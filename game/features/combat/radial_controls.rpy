define radial_dir = "images/ui/combat/radial/"
define radial_commands = (
    ("physical", 1160, _("Физические действия"), "main", ("attack", "defense")),
    ("arcane", 1430, _("Магия"), "main", ("spells",)),
    ("extra", 1700, _("Навыки и инвентарь"), "bonus", ("skills", "items")),
    ("inspect", 1970, _("Осмотр"), None, ("inspect",)),
    ("end_turn", 2320, _("Закончить ход"), None, ()),
)
define radial_options = {
    "physical": (("attack", _("Атака"), "attack"), ("defense", _("Защита"), "defense")),
    "arcane": (("offense", _("Атакующая магия"), "fire"), ("support", _("Магия поддержки"), "light")),
    "extra": (("skills", _("Навыки"), "magic"), ("items", _("Инвентарь"), "items")),
}

transform radial_open:
    alpha 0.0 yoffset 28
    easeout .16 alpha 1.0 yoffset 0

screen radial_commands_bar(battle, actor, reset_action, close_panel):
    $ group = battle.menu_group
    if group in radial_options:
        dismiss action close_panel
    $ radial_touch = renpy.variant("touch")
    $ radial_size = (282,282) if radial_touch else (252,252)
    for name, base_x, caption, pool, children in radial_commands:
        $ cx = int(2320 + (base_x - 2320) * 1.10) if radial_touch else base_x
        $ active = group == name or group in children
        $ enabled = (pool is None or battle.actions_left(pool) > 0) and not (name == "arcane" and "shock" in actor["effects"])
        $ choose = Return(("end_turn", None, False)) if name == "end_turn" else close_panel if active else reset_action + [SetField(battle,"menu_group",name)]
        $ art = radial_dir + name + ".webp"
        add (radial_dir + "shadow.svg") pos (cx, 1264) anchor (.5,.5) alpha .74
        if active:
            add (radial_dir + "halo.svg") pos (cx, 1248) anchor (.5,.5)
        imagebutton:
            id ("squad_end_turn" if name=="end_turn" else "squad_menu_"+name)
            pos (cx, 1252) anchor (.5,.5)
            idle Transform(art, xysize=radial_size)
            hover Transform(art, xysize=radial_size, matrixcolor=BrightnessMatrix(.14))
            insensitive Transform(art, xysize=radial_size, matrixcolor=SaturationMatrix(.12), alpha=.52)
            focus_mask True
            alt caption
            tooltip caption
            action choose
            sensitive enabled
        if group == name and name in radial_options:
            fixed:
                at radial_open
                pos (cx-238, 892 if radial_touch else 920)
                xysize (476,206)
                for side, option in enumerate(radial_options[name]):
                    $ destination, label_text, icon = option
                    $ icon_path = combat_action_icons.get(icon, "images/ui/combat/"+icon+".svg")
                    $ sector = Transform(radial_dir + ("sector_right.svg" if side else "sector.svg"), xzoom=-1 if side else 1)
                    $ commands = reset_action + [SetField(battle,"menu_group",destination)]
                    if name == "arcane":
                        $ commands = reset_action + [Function(open_spell_branch,battle,bool(side))]
                    button:
                        id ("squad_sector_"+destination)
                        xpos (238*side)
                        xysize (238,206)
                        padding (0,0)
                        background sector
                        hover_background Transform(sector, matrixcolor=BrightnessMatrix(.16))
                        focus_mask True
                        alt label_text
                        tooltip label_text
                        action commands
                        add icon_path xysize (100,100) fit "contain" pos ((93 if side else 145),100) anchor (.5,.5)
    $ hint = GetTooltip()
    if hint and not renpy.variant("touch"):
        text hint xalign .68 ypos (856 if group in radial_options else 1050) size 31 color combat_ink outlines [(3,"#190d24",0,0)]

translate english strings:
    old "Физические действия"
    new "Physical actions"
    old "Атакующая магия"
    new "Offensive magic"
    old "Магия поддержки"
    new "Support magic"
    old "Нет доступных навыков"
    new "No skills available"
    old "Закончить ход"
    new "End turn"

define attack_offsets = {"quick": (300,100), "normal": (100,300), "heavy": (500,300), "part": (300,500)}

define defense_slots = {"guard":"quick", "evade":"normal", "taunt":"heavy", "retreat":"part"}
define defense_icons = {
    "guard":"images/ui/combat/guard.webp",
    "evade":"images/ui/combat/effects/evade.webp",
    "taunt":"images/ui/combat/radial/taunt.svg",
    "retreat":"images/ui/combat/radial/retreat.svg",
}

screen physical_wheel(battle, actor, target, close_panel):
    $ defending = battle.menu_group == "defense"
    $ move = battle.target_mode
    $ legal = battle.targets(move) if move and not defending else []
    $ ready = move and (defending or target in legal) and battle.available(move)
    $ forecast = squad_battle_forecast(battle, move, target) if ready and not defending else None
    $ splash = squad_secondary_targets(battle, actor, target, move) if ready and not defending else []
    $ part_hit = ready and not defending and (move=="part" or (battle.aim_part and battle.can_aim_part(move,target)))
    button:
        xfill True
        yfill True
        background Solid("#100a221c")
        hover_background Solid("#100a221c")
        action close_panel
        alt _("Назад")
    fixed at wheel_slide(None if defending else "enemy"):
        if move and legal:
            use wheel_targets(battle,legal,target,splash)
        fixed:
            pos (980,400)
            xysize (600,600)
            for strike, title in squad_control_groups[battle.menu_group]:
                $ slot = defense_slots[strike] if defending else strike
                $ tile = radial_dir+"wheel_"+slot+".svg"
                $ allowed = battle.available(strike)
                $ interval = battle.interval_percent(actor,strike)
                use wheel_sector(battle,strike,title,tile,move,allowed)
                vbox:
                    pos attack_offsets[slot]
                    anchor (.5,.5)
                    spacing 3
                    add (defense_icons[strike] if defending else "images/ui/combat/"+strike+".svg") xysize (74,74) fit "contain" xalign .5 alpha (1. if allowed else .45)
                    text title size (24 if defending else 28) color (combat_gold if allowed else combat_muted) xalign .5
                    if defending and not allowed:
                        text (_("Двери заперты") if strike=="retreat" else _("Нет союзников") if len(battle.living("ally"))<2 else _("Уже действует")) size 19 color combat_muted xalign .5
                    elif allowed and not defending and not getattr(battle,"bonus_active",False):
                        text ("%d%%" % interval) size 24 color ("#ff9088" if interval>125 else combat_ink) xalign .5
            use wheel_confirm(ready,(Return((move, None, False) if defending else (move,target["key"],bool(battle.aim_part and move!="part"))) if ready else None))
        frame:
            xcenter 1280
            xmaximum 1350
            ypos 1010
            padding (22,10)
            background Solid("#160d29ed")
            vbox:
                xalign .5
                if defending:
                    if move == "guard":
                        text (charge_forecast(battle,actor) or _("Блок снижает урон следующего удара. Эффект зависит от защиты и выносливости.")) size 28 color combat_ink
                    elif move == "evade":
                        text combat_effect_help["evade"] size 28 color combat_ink
                    elif move == "taunt":
                        text combat_effect_help["taunt"] size 28 color combat_gold
                        text ("  ·  ".join("№{} · {}%".format(int(e["key"].split("_")[-1])+1,control_chance(battle,actor,e,"taunt",75)) for e in battle.living("enemy"))) size 26 xalign .5 color combat_ink
                    elif move == "retreat":
                        text _("Отступить из боя? Нажми галочку для подтверждения.") size 28 color "#ffb297"
                    else:
                        text _("Выбери защитное действие") size 28 color combat_gold
                elif forecast:
                    text (target["name"]+" · "+combat_forecast_text(forecast)) size 26 color combat_ink xalign .5 substitute False
                    if part_hit:
                        text (dungeon_part_name(target["data"])+" · "+str(target["arm"])+" HP") size 26 color combat_gold xalign .5
                        if target.get("charging") and forecast[0]>=target["arm"]:
                            text _("Попадание сорвёт замах") size 25 color combat_gold xalign .5
                    elif move=="heavy":
                        $ shape, percent = heavy_patterns[heavy_pattern(actor)]
                        text renpy.translate_string(_("{} · Урон соседям: {}%")).format(renpy.translate_string(shape), percent) size 25 color combat_gold xalign .5
                else:
                    text _("Тяжёлая подряд задержит следующий ход на 75%. Смените основной приём, чтобы снять усталость.") size 23 color combat_gold
        if ready and not defending and battle.can_aim_part(move,target):
            textbutton (dungeon_part_name(target["data"]) if not part_hit else _("Корпус")):
                style "combat_command"
                pos (1610,740)
                action ToggleField(battle,"aim_part")

translate english strings:
    old "Провокация"
    new "Taunt"
    old "До следующего хода бойца враги выбирают его целью. Уже начатые замахи и массовые атаки сохраняются."
    new "Enemies target this fighter until their next turn. Committed strikes and area attacks are unaffected."
    old "{actor} вызывает врагов на себя."
    new "{actor} taunts the enemies."
    old "Отступить из боя? Нажми галочку для подтверждения."
    new "Retreat from battle? Tap the check mark to confirm."
    old "Выбери защитное действие"
    new "Choose a defensive action"
    old "Нет союзников"
    new "No allies"
    old "Уже действует"
    new "Already active"

screen wheel_sector(battle,command,title,tile,move,allowed,explain=False):
    imagebutton:
        id ("squad_action_"+command)
        idle (tile if allowed else Transform(tile,matrixcolor=SaturationMatrix(0.),alpha=.55))
        hover Transform(tile,matrixcolor=BrightnessMatrix(.13))
        selected_idle Transform(tile,matrixcolor=BrightnessMatrix(.18))
        selected_hover Transform(tile,matrixcolor=BrightnessMatrix(.22))
        insensitive Transform(tile,matrixcolor=SaturationMatrix(0.),alpha=.55)
        focus_mask True
        alt title
        sensitive allowed or explain
        selected move==command
        action [SetField(battle,"spell_page",0),SetField(battle,"target_mode",command),SetField(battle,"aim_part",False)]
        hovered SetField(battle,"hover_attack",command)
        unhovered SetField(battle,"hover_attack",None)

define spell_hues = dict(fire="#ff7954",water="#4ebcff",earth="#e5a867",ice="#88efff",
                         lightning="#d39aff",dark="#ac7aff",light="#ffdf77",wind="#6bf5bc")

transform wheel_slide(side):
    subpixel True
    ease .2 xoffset ({"enemy":-554,"ally":554}.get(side,0))

transform wheel_warning:
    alpha .95
    ease .45 alpha .33
    ease .45 alpha .95
    repeat

screen wheel_targets(battle,legal,target,others):
    $ page = min(battle.spell_page,(len(legal)-1)//5)
    $ visible = legal[page*5:page*5+5]
    for n,u in enumerate(visible):
        $ delta = n-(len(visible)-1)/2.
        $ edge = ("#ff7979" if u["side"]=="enemy" else "#82edba") if u is target else combat_gold if u in others else "#856ea3"
        button:
            id ("spell_target_"+u["key"])
            pos (1280+round(delta*166),238+round(10*delta*delta))
            anchor (.5,.5)
            xysize (150,168)
            padding (6,6)
            background modal_surface("#241537fa",edge,"#674878")
            hover_background modal_surface("#543768",combat_gold,"#674878")
            action Function(squad_select_on_field,battle,u["key"],True)
            alt u["name"]
            vbox:
                align (.5,.5)
                add combat_portrait(u["side"],u["entity"]) xysize (108,108) fit "contain" xalign .5
                bar value u["hp"] range max(1,u["max_hp"]) xysize (130,10) left_bar Solid(edge) right_bar Solid("#11091b")
                text ("{}/{}".format(u["hp"],u["max_hp"])) size 23 xalign .5 color combat_ink
    if len(legal)>5:
        for step in (-1,1):
            textbutton ("‹" if step<0 else "›") style "combat_command" xcenter (1280+step*490) ycenter 260 action SetField(battle,"spell_page",(page+step)%((len(legal)+4)//5))

screen wheel_confirm(ready,confirm_action,school=None,danger=False):
    imagebutton:
        id "squad_confirm"
        align (.5,.5)
        idle Transform(radial_dir+"base.webp",xysize=(208,208))
        hover Transform(radial_dir+"base.webp",xysize=(208,208),matrixcolor=BrightnessMatrix(.16))
        insensitive Transform(radial_dir+"base.webp",xysize=(208,208),matrixcolor=SaturationMatrix(0.),alpha=.75)
        alt _("Подтвердить")
        sensitive bool(ready)
        action confirm_action
    if school:
        add "images/ui/combat/charge_gem.svg" align (.5,.5) matrixcolor TintMatrix(spell_hues[school]) alpha (1. if ready else .35)
        if danger:
            add "images/ui/combat/charge_gem.svg" align (.5,.5) matrixcolor TintMatrix("#ff4133") at wheel_warning
    add (radial_dir+"confirm.svg") align (.5,.5) alpha (1. if ready else .34)

translate english strings:
    old "Навыки и инвентарь"
    new "Skills and inventory"
