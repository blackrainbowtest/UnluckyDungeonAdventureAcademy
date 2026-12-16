define squad_control_groups = {
    "attack": (("quick", _("Быстрая")), ("normal", _("Обычная")), ("heavy", _("Тяжёлая")), ("part", _("Удар по части"))),
    "magic": (("spell", _("Заклинание")), ("heal", _("Исцеление")), ("talent", _("Талант"))),
    "defense": (("guard", _("Защита")), ("evade", _("Уклонение")), ("retreat", _("Отступить"))),
}

define squad_battle_backgrounds = {
    "stone_dungeon": "images/locations/battle/stone_dungeon.png",
    "cave": "images/locations/battle/cave.png",
    "forest": "images/locations/battle/forest.png",
    "academy_arena": "images/locations/battle/academy_arena.png",
    "boss_room": "images/locations/battle/boss_room.png",
}

init python:
    def squad_combat_art(character_id):
        path = "images/characters/{0}/sprites/combat/{0}_combat.png".format(character_id)
        return path if renpy.loadable(path) else None

    def squad_battle_position(unit):
        depth, lane = unit["cell"]
        x = 1055 - 351 * depth if unit["side"] == "ally" else 1505 + 351 * depth
        return x + (96, 0, -82)[lane], 805 + 186 * lane - 40 * depth

    def squad_battle_sprite_size(unit):
        return 515, 590

    def squad_battle_sprite(battle, unit):
        if unit["side"] == "ally":
            art = squad_combat_art(unit["entity"])
            if art:
                return art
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
        if battle.heavy_pose == unit["key"]:
            return tag + " heavy_attack"
        if unit["data"].get("arm_hp") and not unit["arm"]:
            pose = "arm_broken" if monster_id == "stone_guardian" else "part_broken"
            if renpy.has_image((tag, pose), exact=True):
                return tag + " " + pose
        art = squad_combat_art(monster_id)
        if art and monster_id != "cave_bat":
            return Transform(art, xzoom=-1)
        return dungeon_enemy_image(monster_id)

    def squad_battle_target(battle):
        action = battle.target_mode or "normal"
        targets = battle.targets(action)
        if not targets:
            return None
        side = targets[0]["side"]
        inspected = (battle.units.get(getattr(battle, "selected_enemy", None)) if side == "enemy"
                     else battle.inspected_unit(side))
        if inspected in targets:
            return inspected
        return min(targets, key=lambda unit: unit["cell"])

    def squad_battle_forecast(battle, action, target):
        if action not in squad_attack_actions or target is None or not battle.available(action):
            return None
        actor = battle.units[battle.actor]
        damage, miss = battle.ally_attack_values(actor, target, action)
        if action == "forgebreaker":
            return damage, 100, 0
        return combat_attack_forecast(damage, miss, actor["first_strike"], actor["key"])

    def squad_battle_title(battle, actor, action, title):
        if action == "spell":
            if actor["key"] == "aurelia":
                title = _("Теневой удар") if battle.dark_aspect(actor) else _("Вспышка Света")
            return "{} · {} MP".format(renpy.translate_string(title), training_spell_cost)
        if action == "heal":
            if actor["key"] == "aurelia" and not battle.dark_aspect(actor):
                title = _("Исцеление Светом")
            return "{} · {} MP".format(renpy.translate_string(title), combat_heal_cost)
        return renpy.translate_string(title)

    def squad_battle_action_note(battle, actor, action):
        if not battle.actions_left(battle.action_pool(action)):
            return _("Действие потрачено")
        if action == "spell" and actor["mp"] < training_spell_cost:
            return _("Мало маны")
        if action == "heal":
            if battle.dark_aspect(actor):
                return _("Закрыто")
            if actor["mp"] < combat_heal_cost:
                return _("Мало маны")
        if action in ("heal", "part"):
            return _("Нет подходящей цели")
        return _("Уже применён")

transform squad_battle_number_motion:
    alpha 1.0
    yoffset 8
    easeout 0.34 yoffset -24

screen squad_battle_backdrop(battle):
    zorder -10
    $ backdrop = squad_battle_backgrounds.get(getattr(battle, "background_kind", None))
    if backdrop and renpy.loadable(backdrop):
        add Transform(backdrop, xysize=(config.screen_width, config.screen_height), fit="contain") id "squad_battle_background"

screen squad_battle_scene(battle):
    zorder 145

    if not dialogue_ui_active():
        add Solid("#170D2444")
        $ acting = battle.units.get(battle.actor) or battle.inspected_unit("ally")
        $ idle_ally = battle.inspected_unit("ally")
        $ hero = acting if acting["side"] == "ally" else idle_ally
        $ controlling = renpy.get_screen("squad_battle_controls") is not None and acting["side"] == "ally"
        $ ordered_units = sorted(battle.units.values(), key=lambda unit: squad_battle_position(unit)[1])
        $ selected = squad_battle_target(battle) if controlling else None
        $ action = battle.target_mode if controlling else None
        $ legal = battle.targets(action or "normal") if controlling else []
        $ forecast = squad_battle_forecast(battle, action, selected)
        $ affected = battle.adjacent_enemies(selected) if selected and action == "forgebreaker" else []

        for unit in ordered_units:
            use squad_battle_unit(battle, unit, unit is selected, unit in legal, unit in affected)
        for unit in ordered_units:
            $ aiming_at_part = action == "part" or (battle.aim_part and battle.can_aim_part(action, unit))
            $ damage = (forecast[0] if forecast and not aiming_at_part else 0) if unit is selected else 0
            if unit in affected:
                $ damage = battle.forgebreaker_damage(acting, unit, False)
            use squad_battle_unit_status(battle, unit, unit is selected, unit in legal, unit in affected, damage)

        $ order = [(combat_portrait(unit["side"], unit["entity"]), unit["name"]) for unit in (battle.units[key] for key in battle.preview(5))]
        use combat_header(order, getattr(battle, "turn_number", 1),
                          [SetField(battle, "target_mode", None), SetField(battle, "menu_group", "log")] if controlling else None, ShowMenu())
        use combat_actor_card(hero["name"], hero["level"], combat_portrait("ally", hero["entity"]),
                              hero["hp"], hero["max_hp"], hero["mp"], hero["max_mp"])

        if battle.feedback:
            text battle.feedback:
                pos (combat_edge, 1163)
                xmaximum 1120
                size 29
                color combat_ink
                substitute False
                outlines [(2, "#191423", 0, 0)]

screen squad_battle_details(battle, display):
    vbox:
        spacing 9
        text display["name"] size 38 color combat_gold substitute False
        text "{}/{} HP  ·  {}/{} MP".format(display["hp"], display["max_hp"], display["mp"], display["max_mp"]) size 30 color combat_ink
        grid 2 3:
            spacing 8
            for stat, title in (("atk", _("Атака")), ("def", _("Защита")), ("spd", _("Скорость")),
                                ("matk", _("Маг. атака")), ("mdef", _("Маг. защита")), ("eva", _("Уклонение"))):
                $ value = battle.effective_speed(display) if stat == "spd" else battle.stat(display, stat)
                text "{} · {}".format(renpy.translate_string(title), value) size 27 color combat_ink xminimum 266
        $ effects = ", ".join(renpy.translate_string(dungeon_effect_specs[key][0]) for key in display["effects"])
        if effects:
            text effects size 27 color combat_muted substitute False
        if display.get("data", {}).get("arm_hp"):
            $ part = renpy.translate_string(dungeon_part_name(display["data"]))
            text "{} · {}/{} HP".format(part, display["arm"], display["data"]["arm_hp"]) size 27 color combat_muted
        if display["side"] == "enemy":
            use combat_known_monster_facts(display["entity"])

screen squad_battle_unit(battle, unit, selected, targetable, affected):
    $ key = unit["key"]
    $ x, y = squad_battle_position(unit)
    $ sprite = squad_battle_sprite(battle, unit)
    $ ally = unit["side"] == "ally"
    $ active = key == battle.actor
    $ living = unit["hp"] > 0
    $ focus_height = 182
    $ is_nyra = key == "nyra"
    $ sprite_size = squad_battle_sprite_size(unit)
    $ sprite_y = max(y, 124 + sprite_size[1]) if is_nyra else y

    if living and (active or selected or affected):
        text ("◆" if active else "◇") xcenter x ycenter sprite_y size 43 color ("#AEE7EC" if active else combat_gold) outlines [(2, "#21152B", 0, 0)]

    if sprite:
        add Transform(sprite, xysize=sprite_size, fit="contain", alpha=(1.0 if living else 0.24)):
            xcenter x
            ypos sprite_y
            yanchor 1.0
    elif living:
        frame:
            xcenter x
            ypos (y - 188)
            padding (18, 14)
            background Solid(combat_panel_fill)
            text unit["name"][:2].upper() size 52 color combat_gold substitute False

    if targetable or (living and battle.menu_group == "inspect"):
        $ select_unit = ([Function(battle.inspect, key), SetField(battle, "inspection_side", unit["side"])]
                    + ([SetField(battle, "selected_enemy", key), SetField(battle, "aim_part", False)] if targetable and not ally and battle.selected_enemy != key else []))
        if sprite:
            button:
                xcenter x
                ypos sprite_y
                yanchor 1.0
                xysize sprite_size
                padding (0, 0)
                background None
                focus_mask Transform(sprite, xysize=sprite_size, fit="contain")
                keyboard_focus False
                action select_unit
        button:
            id ("squad_unit_" + key)
            xcenter x
            ypos (y - focus_height)
            xysize (340, focus_height)
            padding (0, 0)
            background None
            hover_background Solid("#EFD8AB19")
            alt unit["name"]
            action select_unit

screen squad_battle_unit_status(battle, unit, selected, targetable, affected, damage):
    $ key = unit["key"]
    $ x, y = squad_battle_position(unit)
    $ ally = unit["side"] == "ally"
    if unit["hp"] or targetable:
        vbox:
            xcenter x
            ypos (y - 79)
            spacing 3
            if selected or affected:
                text ("▼" if selected else "◇") xalign 0.5 size 35 color combat_gold outlines [(2, "#21152B", 0, 0)]
            frame:
                xalign 0.5
                padding (8, 4)
                background Solid("#21182BDC")
                text unit["name"]:
                    size 24
                    color (combat_gold if selected or affected else combat_ink)
                    xmaximum 320
                    substitute False
            fixed:
                xalign 0.5
                xysize (212, 30)
                use combat_vitals(unit["hp"], unit["max_hp"], unit["mp"], unit["max_mp"], damage, ally, width=212)
                text str(unit["hp"]) id ("squad_hp_" + key) xalign 1.0 ypos 12 size 19 color combat_ink outlines [(2, "#21152B", 0, 0)]

    if unit.get("charging"):
        text "!" pos (x + 120, y - 138) size 47 color "#FFD36C" outlines [(3, "#21152B", 0, 0)]
    if battle.mark and battle.mark[0] == key:
        $ mark_key, amount, resource = battle.mark
        text "{:+d}{}".format(amount, " MP" if resource == "mp" else "") at squad_battle_number_motion:
            pos (x + 102, y - 183)
            xanchor 0.5
            size 52
            color ("#9FE5FF" if resource == "mp" else "#9FE9B9" if amount > 0 else "#FFC5C6")
            outlines [(3, "#21152B", 0, 0)]

screen squad_action_budget(battle):
    frame:
        id "squad_action_budget"
        xpos combat_edge
        ypos ((combat_touch_actions_y if renpy.variant("touch") else combat_actions_y) - 40)
        background Solid(combat_panel_fill)
        padding (23, 15)
        hbox:
            spacing 26
            for pool, symbol, title in (("main", "●", _("Основное")), ("bonus", "■", _("Дополнительное"))):
                $ remaining = battle.actions_left(pool)
                $ total = battle.actions_total(pool)
                hbox:
                    spacing 10
                    text symbol size 34 color (combat_gold if remaining else combat_muted)
                    text "{} {}/{}".format(renpy.translate_string(title), remaining, total):
                        id ("squad_actions_" + pool)
                        size 32
                        color (combat_ink if remaining else combat_muted)
                        substitute False


screen squad_battle_controls(battle):
    zorder 146

    if not dialogue_ui_active():
        $ menu_group = battle.menu_group
        $ actor = battle.units[battle.actor]
        $ touch = renpy.variant("touch")
        $ target = squad_battle_target(battle)
        $ selected_action = battle.target_mode
        $ reset_action = [SetField(battle, "target_mode", None), SetField(battle, "aim_part", False)]
        $ close_panel = reset_action + [SetField(battle, "menu_group", None)]
        $ back = reset_action if selected_action else close_panel
        key "game_menu" action (back if menu_group else ShowMenu())

        use squad_action_budget(battle)

        hbox:
            xalign 1.0
            xoffset -combat_edge
            ypos (combat_touch_actions_y if touch else combat_actions_y)
            spacing 10
            for group, title in (("attack", _("Атака")), ("defense", _("Защита")), ("magic", _("Навыки")),
                                 ("items", _("Вещи")), ("inspect", _("Осмотр"))):
                $ pool = "main" if group in ("attack", "defense") else "bonus" if group in ("magic", "items") else None
                use combat_command_button(group, title, reset_action + [SetField(battle, "menu_group", group)],
                                          "squad_menu_" + group, selected=group == menu_group,
                                          enabled=(pool is None or battle.actions_left(pool) > 0))
            textbutton _("Закончить\nход"):
                id "squad_end_turn"
                style "combat_command"
                xysize ((190, 188) if touch else (180, 146))
                action Return(("end_turn", None, False))

        if menu_group:
            $ panel_width = 776 if menu_group in ("inspect", "log") else 1110
            frame:
                xpos (config.screen_width - combat_edge - panel_width if selected_action in squad_potion_actions or selected_action == "heal" else combat_edge)
                ypos 1138
                yanchor 1.0
                xsize panel_width
                padding (22, 18)
                background Solid(combat_panel_fill)
                vbox:
                    xfill True
                    spacing 12
                    if menu_group == "inspect":
                        $ inspected = battle.inspected_unit(getattr(battle, "inspection_side", "enemy"))
                        use squad_battle_details(battle, inspected)
                    elif menu_group == "log":
                        use combat_log_lines(getattr(battle, "journal", ()))
                    elif menu_group == "items":
                        if selected_action:
                            $ item_id = squad_potion_actions[selected_action][0]
                            text item_database[item_id]["name"] size 36 color combat_gold
                            text item_database[item_id]["effect"] size 28 color combat_ink
                        else:
                            $ carried = [(key, spec[0], inventory_count(spec[0])) for key, spec in squad_potion_actions.items() if inventory_has(spec[0])]
                            text _("Боевой инвентарь") size 36 color combat_gold
                            if not carried:
                                text _("Нет боевых предметов") size 30 color combat_muted
                            for action, item_id, count in carried:
                                use combat_item_row(item_id, count, SetField(battle, "target_mode", action),
                                                    "squad_action_" + action, battle.available(action))
                            if not battle.formation_rules:
                                textbutton _("Инвентарь"):
                                    id "squad_full_inventory"
                                    style "combat_command"
                                    action Show("nyra_character_sheet", initial_tab="inventory", battle=battle)
                                    sensitive battle.available("inventory_use")
                    else:
                        $ actions = squad_control_groups[menu_group]
                        if menu_group == "attack" and not battle.formation_rules:
                            $ actions = tuple((key, title) for key, title in actions if key != "part")
                        if menu_group == "magic":
                            $ actions = tuple((key, title) for key, title in actions if actor["key"] == "nyra" or (actor["key"] == "aurelia" and key != "talent"))
                            if actor["key"] == "ironclad":
                                $ actions = (("forgebreaker", _("Сокрушитель наковален")),)
                            if not actions:
                                text _("У бойца нет доступных навыков") size 32 color combat_muted
                        if actions:
                            hbox:
                                spacing 8
                                for action, title in actions:
                                    $ title = squad_battle_title(battle, actor, action, title)
                                    $ enabled = battle.available(action)
                                    $ option_target = target if target in battle.targets(action) else None
                                    $ preview = squad_battle_forecast(battle, action, option_target)
                                    button:
                                        id ("squad_action_" + action)
                                        style "combat_command"
                                        xsize ((panel_width - 44 - (len(actions) - 1) * 8) // len(actions))
                                        yminimum (108 if touch else 94)
                                        action [SetField(battle, "target_mode", action), SetField(battle, "aim_part", False)]
                                        sensitive enabled
                                        selected action == selected_action
                                        vbox:
                                            spacing 4
                                            text title size 29 color combat_ink xalign 0.5 textalign 0.5 substitute False
                                            if preview:
                                                text str(preview[0]) size 26 color combat_gold xalign 0.5
                                            elif not enabled:
                                                text squad_battle_action_note(battle, actor, action) size 23 color combat_muted xalign 0.5
                                            elif action in squad_attack_actions and target is not None:
                                                text _("Другая цель") size 23 color combat_muted xalign 0.5
                        if selected_action == "guard":
                            text _("Блок снижает урон следующего удара. Эффект зависит от защиты и выносливости.") size 28 color combat_ink
                        elif selected_action == "evade":
                            text _("Повысить шанс уклониться от следующего удара.") size 28 color combat_ink
                        elif selected_action == "talent":
                            $ talent = player_talent("physical")
                            if talent in talent_descriptions:
                                text talent_descriptions[talent] size 28 color combat_ink
                        elif selected_action == "forgebreaker":
                            text _("Поражает цель и соседей по стороне клетки. Один раз за бой.") size 28 color combat_ink

                    $ legal = battle.targets(selected_action) if selected_action else []
                    $ aim_part = False
                    if legal and target in legal:
                        text target["name"] size 30 color combat_gold substitute False
                        $ forecast = squad_battle_forecast(battle, selected_action, target)
                        if forecast:
                            text combat_forecast_text(forecast) size 30 color combat_ink substitute False
                        if battle.can_aim_part(selected_action, target):
                            $ aim_part = battle.aim_part
                            hbox:
                                spacing 8
                                textbutton _("Корпус"):
                                    id "squad_aim_body"
                                    style "combat_command"
                                    selected not aim_part
                                    action SetField(battle, "aim_part", False)
                                textbutton dungeon_part_name(target["data"]):
                                    id "squad_aim_part"
                                    style "combat_command"
                                    selected aim_part
                                    action SetField(battle, "aim_part", True)
                        if (aim_part or selected_action == "part") and forecast:
                            use combat_vitals(target["arm"], target["data"]["arm_hp"], damage=forecast[0], width=212)
                    hbox:
                        spacing 12
                        textbutton _("Назад") style "combat_command" xminimum 180 yminimum 80 action back
                        if selected_action:
                            $ needs_target = selected_action in squad_attack_actions or selected_action == "heal" or selected_action in squad_potion_actions
                            $ valid = battle.available(selected_action) and (not needs_target or target in legal)
                            textbutton (_("Отступить") if selected_action == "retreat" else _("Подтвердить")):
                                id "squad_confirm"
                                style "combat_command"
                                xminimum 270
                                yminimum 80
                                sensitive valid
                                action Return((selected_action, target["key"] if needs_target and target in legal else None, aim_part))
