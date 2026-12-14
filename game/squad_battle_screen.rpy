define squad_control_groups = {
    "attack": (("quick", _("Быстрая")), ("normal", _("Обычная")), ("heavy", _("Тяжёлая")), ("part", _("Удар по части"))),
    "magic": (("spell", _("Заклинание · 8 MP")), ("heal", _("Исцеление · 10 MP"))),
    "items": (("potion_hp", _("Зелье HP")), ("potion_mp", _("Зелье MP"))),
    "defense": (("guard", _("Защита")), ("evade", _("Уклонение")), ("talent", _("Талант"))),
}

init python:
    def squad_battle_position(unit):
        depth, lane = unit["cell"]
        x = 1070 - 328 * depth if unit["side"] == "ally" else 1490 + 328 * depth
        return x, 445 + 230 * lane

    def squad_battle_sprite(unit):
        if unit["side"] == "ally":
            if unit["entity"] != "nyra":
                npc_id = unit["entity"]
                path = "images/characters/{0}/sprites/special/{0}_combat.png".format(npc_id)
                if renpy.loadable(path):
                    return path
                if not character_profile_portrait(npc_id):
                    return None
            return squad_sprite(unit["entity"])
        monster_id = unit["entity"]
        tag = dungeon_enemy_sprite_tag(monster_id)
        if unit["data"].get("arm_hp") and not unit["arm"]:
            pose = "arm_broken" if monster_id == "stone_guardian" else "part_broken"
            if renpy.has_image((tag, pose), exact=True):
                return tag + " " + pose
        return dungeon_enemy_image(monster_id)

transform squad_battle_number_motion:
    alpha 1.0
    yoffset 8
    easeout 0.34 yoffset -24

screen squad_battle_delay(seconds):
    zorder 146
    timer seconds action Return(True)

screen squad_battle_scene(battle):
    modal True
    zorder 145
    add Solid("#140D1E44")
    $ acting = battle.units.get(battle.actor) or battle.inspected_unit("ally")
    $ turn_header = renpy.translate_string(_("Ход: {name}")).format(name=acting["name"])
    frame:
        xalign 0.5
        ypos 22
        xysize (812, 135)
        padding (22, 10)
        background Solid("#21152BF0")
        vbox:
            xalign 0.5
            spacing 10
            text turn_header xalign 0.5 size 39 color ("#AAF2C8" if acting["side"] == "ally" else "#FFAFB6") substitute False
            hbox:
                xalign 0.5
                spacing 13
                for key in battle.preview(4):
                    $ unit = battle.units[key]
                    $ queue_name = renpy.translate_string(combat_enemy_short_names.get(unit["entity"], unit["name"])) if unit["side"] == "enemy" else unit["name"]
                    fixed:
                        xysize (170, 36)
                        add Transform(Text(queue_name, size=27, substitute=False, layout="nobreak",
                                           color=("#D4EEFF" if unit["side"] == "ally" else "#EFD3D8")),
                                      xysize=(170, 36), fit="scale-down") align (0.5, 0.5)
    textbutton _("Меню"):
        xalign 0.5
        ypos 166
        xysize (250, 94 if renpy.variant("touch") else 76)
        style "inventory_action_button"
        text_size 31
        action ShowMenu()

    use squad_battle_details(battle, "ally", (55, 22))
    use squad_battle_details(battle, "enemy", (1785, 22))

    $ legal_targets = [unit["key"] for unit in battle.targets(battle.target_mode)] if battle.target_mode else []
    for side in ("ally", "enemy"):
        for depth in range(3):
            for lane in range(3):
                $ cell_x, cell_y = squad_battle_position({"side": side, "cell": (depth, lane)})
                fixed:
                    xcenter cell_x
                    ypos (cell_y - 162)
                    xysize (314, 220)
                    add Solid("#B0E4D95E" if side == "ally" else "#FCB5BD63")
                    add Solid("#1E2B35CF" if side == "ally" else "#372335CF") pos (2, 2) xysize (310, 216)
    for key, unit in battle.units.items():
        use squad_battle_unit(battle, unit, key in legal_targets)

    if battle.feedback:
        text battle.feedback xalign 0.5 ypos 987 size 31 color "#FFF1DA" xmaximum 2100 substitute False outlines [(2, "#21152B", 0, 0)]

screen squad_battle_details(battle, side, position):
    $ display = battle.inspected_unit(side)
    frame:
        id ("squad_details_" + side)
        pos position
        xsize 720
        padding (22, 12)
        background Solid("#21152BF0")
        vbox:
            xfill True
            spacing 6
            $ label = renpy.translate_string(_("{name} · ур. {level}")).format(name=display["name"], level=display["level"])
            text label id ("squad_inspected_name_" + side) size 34 color ("#AAF2C8" if side == "ally" else "#FFAFB6") substitute False
            $ vitals = "{} / {} HP   ·   {} / {} MP".format(display["hp"], display["max_hp"], display["mp"], display["max_mp"])
            text vitals size 30 color "#E9DCEF"
            grid 2 3:
                spacing 5
                for stat, title in (("atk", _("Атака")), ("def", _("Защита")), ("spd", _("Скорость")),
                                    ("matk", _("Маг. атака")), ("mdef", _("Маг. защита")), ("eva", _("Уклонение"))):
                    $ value = battle.effective_speed(display) if stat == "spd" else battle.stat(display, stat)
                    fixed:
                        xysize (320, 30)
                        text "{} · {}".format(renpy.translate_string(title), value) size 26 color "#FFF1DA"
            $ effects = ", ".join(renpy.translate_string(dungeon_effect_specs[key][0]) for key in display["effects"])
            if effects:
                text effects size 23 color "#FFA8B4"
            elif display.get("data", {}).get("arm_hp"):
                $ part = renpy.translate_string(dungeon_part_name(display["data"]))
                text "{} · {}/{} HP".format(part, display["arm"], display["data"]["arm_hp"]) size 23 color "#E9DCEF"

screen squad_battle_unit(battle, unit, targetable):
    $ key = unit["key"]
    $ x, y = squad_battle_position(unit)
    $ living = bool(unit["hp"])
    $ sprite = squad_battle_sprite(unit)
    $ short_name = unit["name"] if len(unit["name"]) <= 23 else unit["name"][:22].rstrip() + "…"
    $ border = "#E6BF63" if key == battle.actor else "#93E7BB" if targetable else "#AB8DD1" if unit is battle.inspected_unit(unit["side"]) else "#5C4966"
    button:
        id ("squad_unit_" + key)
        pos (x, y - 162)
        xanchor 0.5
        xysize (314, 220)
        padding (0, 0)
        background None
        alt unit["name"]
        action (Return((battle.target_mode, key)) if targetable else Function(battle.inspect, key))
        if sprite:
            add Transform(sprite, xysize=(296, 162), fit="contain", alpha=(1.0 if living else 0.30)) xalign 0.5
        else:
            fixed:
                xysize (132, 132)
                align (0.5, 0.25)
                add Frame(inventory_art + "slot_idle.png", 22, 22)
                text unit["name"][:2].upper() align (0.5, 0.5) size 54 color ("#F1D3F4" if living else "#7C6986") substitute False
    fixed:
        pos (x, y)
        xanchor 0.5
        xysize (314, 58)
        add Solid(border)
        add Solid("#21152BF4", xysize=(306, 50)) align (0.5, 0.5)
        text short_name xalign 0.5 ypos 3 size (20 if len(short_name) > 18 else 24) color "#FFF1DA" xmaximum 298 substitute False
        bar:
            pos (15, 34)
            xysize (175, 15)
            value StaticValue(unit["hp"], unit["max_hp"])
            left_bar Solid("#75C49B" if unit["side"] == "ally" else "#D46B78")
            right_bar Solid("#5A384C")
            thumb None
        text "{}/{}".format(unit["hp"], unit["max_hp"]) id ("squad_hp_" + key) pos (204, 27) size 24 color "#FFF1DA"
    if unit.get("charging"):
        text "!" pos (x + 112, y - 123) size 47 color "#FFD36C" outlines [(3, "#21152B", 0, 0)]
    if battle.mark and battle.mark[0] == key:
        $ mark_key, amount, resource = battle.mark
        $ numeral = "{:+d}{}".format(amount, " MP" if resource == "mp" else "")
        text numeral at squad_battle_number_motion:
            pos (x, y - 156)
            xanchor 0.5
            size 53
            color ("#9FE5FF" if resource == "mp" else "#9FE9B9" if amount > 0 else "#FFC5C6")
            outlines [(3, "#21152B", 0, 0)]

screen squad_battle_controls(battle):
    zorder 146
    $ menu_group = battle.menu_group
    $ actor = battle.units[battle.actor]
    $ touch = renpy.variant("touch")
    $ button_height = 108 if touch else 82
    key "game_menu" action ([SetField(battle, "target_mode", None), SetField(battle, "menu_group", None)] if menu_group else ShowMenu())
    frame:
        xalign 0.5
        ypos 1069
        xysize (2180, 292)
        padding (25, 18)
        background Solid("#21152BF0")
        vbox:
            spacing 14
            if battle.target_mode:
                $ choosing_ally = battle.target_mode not in squad_attack_actions
                text (_("Кто получает лечение или пьёт зелье?") if choosing_ally else _("Кого атаковать?")) size 34 color "#FFF1DA"
                viewport:
                    xysize (2120, button_height)
                    mousewheel "horizontal"
                    draggable True
                    hbox:
                        spacing 12
                        for target in battle.targets(battle.target_mode):
                            $ title = target["name"]
                            textbutton title:
                                id ("squad_target_" + target["key"])
                                style "inventory_tab_button"
                                text_size (35 if touch else 30)
                                xminimum (270 if touch else 220)
                                yminimum button_height
                                action Return((battle.target_mode, target["key"]))
                textbutton _("Назад") style "inventory_action_button" text_size 33 xminimum 230 yminimum button_height action SetField(battle, "target_mode", None)
            elif menu_group:
                $ actions = squad_control_groups[menu_group]
                if menu_group == "attack" and actor["key"] == "ironclad":
                    $ actions += (("forgebreaker", _("Сокрушитель наковален")),)
                hbox:
                    spacing 14
                    for action, title in actions:
                        if menu_group == "magic" and actor["key"] == "aurelia":
                            if action == "spell":
                                $ title = _("Теневой удар · 8 MP") if battle.dark_aspect(actor) else _("Вспышка Света · 8 MP")
                            elif not battle.dark_aspect(actor):
                                $ title = _("Исцеление Светом · 10 MP")
                        textbutton title:
                            id ("squad_action_" + action)
                            style "inventory_tab_button"
                            text_size (35 if touch else 30)
                            xminimum (285 if touch else 220)
                            yminimum button_height
                            sensitive battle.available(action)
                            action ([Function(battle.inspect, actor["key"]), SetField(battle, "target_mode", action)]
                                    if action in squad_attack_actions or action == "heal" or action in squad_potion_actions
                                    else Return((action, None)))
                if menu_group == "attack" and actor["key"] == "ironclad":
                    text _("Физические атаки пробивают броню с шансом 15%. Сокрушитель поражает цель и соседей по стороне клетки. Один раз за бой."):
                        size 25
                        color "#E9DCEF"
                        xmaximum 2100
                textbutton _("Назад") style "inventory_action_button" text_size 33 xminimum 230 yminimum button_height action SetField(battle, "menu_group", None)
            else:
                hbox:
                    xalign 0.5
                    spacing 15
                    for group, title in (("attack", _("Атака")), ("magic", _("Магия")), ("defense", _("Защита")), ("items", _("Предметы"))):
                        textbutton title:
                            id ("squad_menu_" + group)
                            style "inventory_tab_button"
                            text_size (37 if touch else 31)
                            xminimum (315 if touch else 260)
                            yminimum button_height
                            sensitive (group != "magic" or actor["key"] in ("nyra", "aurelia"))
                            action [Function(battle.inspect, actor["key"]), SetField(battle, "menu_group", group)]
                    textbutton _("Отступить"):
                        id "squad_retreat"
                        style "inventory_action_button"
                        text_size (37 if touch else 31)
                        xminimum (315 if touch else 260)
                        yminimum button_height
                        action Return(("retreat", None))
