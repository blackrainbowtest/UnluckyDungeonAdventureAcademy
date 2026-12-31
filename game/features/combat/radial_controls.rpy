define radial_dir = "images/ui/combat/radial/"
define radial_commands = (
    ("physical", 1160, _("Физические действия"), "main", ("attack", "defense")),
    ("arcane", 1430, _("Магия"), "main", ("spells",)),
    ("extra", 1700, _("Дополнительные действия"), "bonus", ("magic", "items")),
    ("inspect", 1970, _("Осмотр"), None, ("inspect",)),
    ("end_turn", 2320, _("Закончить ход"), None, ()),
)
define radial_options = {
    "physical": (("attack", _("Атака"), "attack"), ("defense", _("Защита"), "defense")),
    "arcane": (("offense", _("Атакующая магия"), "fire"), ("support", _("Защитная магия"), "light")),
    "extra": (("magic", _("Навыки"), "magic"), ("items", _("Инвентарь"), "items")),
}

transform radial_open:
    alpha 0.0 yoffset 28
    easeout .16 alpha 1.0 yoffset 0

screen radial_commands_bar(battle, actor, reset_action, close_panel):
    $ group = battle.menu_group
    if group in radial_options:
        dismiss action close_panel
    for name, cx, caption, pool, children in radial_commands:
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
            idle Transform(art, xysize=(252,252))
            hover Transform(art, xysize=(252,252), matrixcolor=BrightnessMatrix(.14))
            insensitive Transform(art, xysize=(252,252), matrixcolor=SaturationMatrix(.12), alpha=.52)
            focus_mask True
            alt caption
            tooltip caption
            action choose
            sensitive enabled
        if group == name and name in radial_options:
            fixed:
                at radial_open
                pos (cx-238, 920)
                xysize (476,206)
                for side, option in enumerate(radial_options[name]):
                    $ destination, label_text, icon = option
                    $ icon_path = combat_action_icons.get(icon, "images/ui/combat/"+icon+".svg")
                    $ sector = Transform(radial_dir + ("sector_right.svg" if side else "sector.svg"), xzoom=-1 if side else 1)
                    $ commands = reset_action + [SetField(battle,"menu_group",destination)]
                    if name == "arcane":
                        $ commands = reset_action + [SetField(battle,"support_filter",bool(side)), SetField(battle,"school",None), SetField(battle,"menu_group","spells")]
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
    old "Защитная магия"
    new "Defensive magic"
    old "Нет доступных навыков"
    new "No skills available"
    old "Закончить ход"
    new "End turn"
