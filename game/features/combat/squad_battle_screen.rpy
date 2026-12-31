define squad_control_groups = {
    "attack": (("quick", _("Быстрая")), ("normal", _("Обычная")), ("heavy", _("Тяжёлая")), ("part", _("Удар по части"))),
    "magic": (("spell", _("Заклинание")), ("heal", _("Исцеление")), ("talent", _("Талант"))),
    "defense": (("guard", _("Защита")), ("evade", _("Уклонение")), ("retreat", _("Отступить"))),
}

# Transparent space below the feet, as a fraction of the rendered idle image width.
# Flying enemies deliberately retain their clearance above the floor.
define squad_bottom_padding = {
    "acid_centipede": .20, "blade_stalker": .18, "beetle": .19,
    "cave_mimic": .04, "cave_rat": .125, "crystal_crab": .18,
    "ember_lizard": .21, "frost_crawler": .16, "moss_slug": .22,
    "rootling": .18, "slime": .30, "sporecap": .23, "venom_spider": .15,
}

define squad_battle_backgrounds = {
    "stone_dungeon": "images/locations/battle/stone_dungeon.webp",
    "cave": "images/locations/battle/cave.webp",
    "forest": "images/locations/battle/forest.webp",
    "beginner_forest_stream": "images/locations/battle/forest.webp",
    "beginner_watchpost": "images/locations/battle/forest.webp",
    "beginner_spider_hollow": "images/locations/battle/forest.webp",
    "beginner_forest_edge": "images/locations/battle/forest.webp",
    "academy_arena": "images/locations/battle/academy_arena.webp",
    "boss_room": "images/locations/battle/boss_room.webp",
    "sewer_corridor": "images/locations/sewer_corridor.webp",
    "sewer_weaver_nest": "images/locations/sewer_weaver_nest.webp",
}

# Порядок определяет движение при нескольких эффектах. Кадр выбираем отдельно.
define squad_status_poses = (
    ("sleep", "combat_sleep"), ("silence", "combat_silenced"),
    ("stun", "combat_stunned"), ("tentacles", "combat_entangled"),
    ("daze", "combat_confused"), ("freeze", "combat_frozen"),
    ("web", "combat_webbed"), ("shock", "combat_paralyzed"),
    ("burn", "combat_burning"), ("poison", "combat_poisoned"),
    ("fear", "combat_fear"), ("blind", "combat_confused"),
    ("slow", "combat_debuff"), ("armor_break", "combat_debuff"),
    ("bleed", "combat_debuff"), ("wet", "combat_debuff"),
)
define squad_status_frames = frozenset(dict(squad_status_poses).values())

init python:
    def squad_ally_frame(entity, pose):
        if pose in squad_status_frames:
            for candidate in ("combat_debuff", "combat"):
                path = character_sprite_path(entity, candidate)
                if path and renpy.loadable(path):
                    return candidate
        return pose

    def enemy_combat_art(character_id, pose="combat"):
        if character_id == "beetle":
            character_id = "cave_beetle"
        path = "images/characters/{0}/sprites/combat/{0}_{1}.webp".format(character_id,pose)
        if character_id in bus_enemy_ids and pose == "combat" and not renpy.loadable(path):
            return monster_icon_file(character_id + ".webp")
        return clean_sprite_matte(path, character_id, pose) if renpy.loadable(path) else None

    def squad_battle_sprite(battle, unit, resting=False):
        sequence = battle.visual
        if sequence and not sequence["impact"] and (resting or unit["key"] != sequence["actor"]):
            unit = dict(unit, **sequence.get("before_pose", {}).get(unit["key"], {}))
            resting = True
        visual = None if resting else sequence
        if unit["side"] == "ally":
            pose = squad_ally_frame(unit["entity"], combat_pose(visual, unit))
            if unit["entity"] in ("riot", "lirissa") and unit["hp"] and not sequence and battle.result() == "victory":
                pose = "combat_victory"
            if unit["entity"] == "embertail" and not character_has_sprite("embertail", pose):
                pose = "combat_attack" if pose in ("combat_fast_attack", "combat_heavy_attack", "combat_critical", "combat_cast_magic") else "combat"
            if unit["entity"] == "aurelia" and not character_sprite_path("aurelia",pose):
                pose = "worried" if pose in ("combat_hurt","combat_defeated") and character_sprite_path("aurelia","worried") else "neutral"
            asset = game_art(character_sprite_path(unit["entity"], pose))
            return clean_sprite_matte(asset, unit["entity"], pose)
        monster_id = unit["entity"]
        defeated = not unit["hp"] and (not visual or visual["impact"])
        if defeated:
            art = enemy_combat_art(monster_id,"combat_dead") or enemy_combat_art(monster_id,"combat_defeated")
            if not art and monster_id in bus_enemy_ids:
                return Transform(enemy_combat_art(monster_id), xzoom=-1, alpha=.35)
            return Transform(art,xzoom=-1) if art else missing_art
        # The intact action frames would grow the arm back. Keep the damaged
        # silhouette throughout the lunge and reactions, including the last hit.
        if monster_id == "stone_guardian" and unit["data"].get("arm_hp") and not unit["arm"]:
            return enemy_combat_art(monster_id, "arm_broken") or missing_art
        tag = dungeon_enemy_sprite_tag(monster_id)
        if not resting and battle.heavy_pose == unit["key"] and renpy.has_image((tag,"heavy_attack"),exact=True):
            return tag + " heavy_attack"
        pose = combat_pose(visual,unit) if unit["hp"] else "combat"
        if pose == "combat" and unit.get("charging"):
            pose = "combat_skill"
        if pose == "combat" and Enrage.bonus(unit):
            pose = "combat_buff"
        if pose != "combat":
            frame = "combat_debuff" if pose in squad_status_frames else pose
            art = enemy_combat_art(monster_id,frame)
            if art:
                return Transform(art,xzoom=-1)
        if unit["data"].get("arm_hp") and not unit["arm"]:
            broken = "part_broken"
            if renpy.has_image((tag, broken), exact=True):
                return tag + " " + broken
            for extension in ("webp","png"):
                path = "images/characters/{0}/sprites/{0}_{1}.{2}".format(monster_id,broken,extension)
                if renpy.loadable(path):
                    return Transform(path,xzoom=-1)
        art = enemy_combat_art(monster_id)
        if monster_id == "cave_bat":
            return dungeon_enemy_image(monster_id)
        if not art:
            return missing_art
        return Transform(art, xzoom=dungeon_idle_facing(monster_id))

    def squad_battle_target(battle):
        action = battle.target_mode or "normal"
        targets = battle.targets(action)
        if not targets:
            return None
        side = targets[0]["side"]
        inspected = (battle.units.get(battle.selected_enemy) if side == "enemy"
                     else battle.inspected_unit(side))
        if inspected in targets:
            return inspected
        return min(targets, key=lambda unit: unit["cell"])

    def squad_battle_forecast(battle, action, target):
        if battle.support_kind(action) or action not in squad_attack_actions or target is None or not battle.available(action):
            return None
        actor = battle.units[battle.actor]
        damage, miss = battle.ally_attack_values(actor, target, action)
        if action == "forgebreaker":
            return damage, 100, 0
        damage,hit,critical = combat_attack_forecast(damage,miss,actor["first_strike"],actor["key"])
        extra = min(100,battle_bonus(actor,"critical_chance"))
        return damage,hit,round(critical+(100-critical)*extra/100.)

    def squad_battle_title(battle, actor, action, title):
        if action == "spell":
            return _("Заклинания")
        if action == "heal":
            if actor["key"] == "aurelia" and not battle.dark_aspect(actor):
                title = _("Свет и очищение")
            return "{} · {} MP".format(renpy.translate_string(title), aw_mana(actor,combat_heal_cost))
        return renpy.translate_string(title)

    def squad_battle_action_note(battle, actor, action):
        if action=="retreat" and battle.background_kind=="boss_room":
            return _("Двери заперты")
        if action in ("heal","spell") and "shock" in actor["effects"]:
            return _("Шок блокирует магию")
        if not battle.actions_left(battle.action_pool(action)):
            return _("Действие потрачено")
        if action == "spell" and actor["mp"] < battle.spell_data(actor)[0]:
            return _("Мало маны")
        if action == "heal":
            if battle.dark_aspect(actor):
                return _("Закрыто")
            if actor["mp"] < aw_mana(actor,combat_heal_cost):
                return _("Мало маны")
        if action in ("heal", "part"):
            return _("Нет подходящей цели")
        return _("Уже применён")

transform squad_battle_number_motion(duration=0.65):
    alpha 1.0
    yoffset 0
    parallel:
        easeout duration yoffset (-battle_visual_style["rise"])
    parallel:
        pause (duration * 0.40)
        easein (duration * 0.60) alpha 0.0

screen squad_battle_backdrop(battle):
    zorder -10
    $ backdrop = battle.background_file or squad_battle_backgrounds.get(battle.background_kind)
    $ kick = battle.visual and battle.visual["impact"] and (battle.visual.get("contact") or battle.visual.get("recoil"))
    if kick:
        add Transform(game_art(backdrop),xysize=(config.screen_width+32,config.screen_height+16)) align (.5,.5) at strike_kick(6 if battle.visual["dx"]>=0 else -6)
    else:
        add Transform(game_art(backdrop), xysize=(config.screen_width, config.screen_height)) id "squad_battle_background"

init python:
    from time import monotonic as squad_tap_clock

    def squad_field_tap(battle, key=None, targetable=False):
        now = squad_tap_clock()
        scene = "squad_battle_scene"
        last, previous = renpy.get_screen_variable("vitals_tap", screen=scene)
        double = previous is not None and last == key and 0 <= now - previous <= .38
        renpy.set_screen_variable("vitals_tap", (key, None if double else now), screen=scene)
        if key is not None:
            squad_select_on_field(battle, key, targetable)
        renpy.set_screen_variable("vitals_view", ("all" if double else key, now), screen=scene)

screen squad_battle_scene(battle):
    default vitals_tap = (None, None)
    default vitals_view = (None, None)
    zorder 145

    if not dialogue_ui_active():
        add Solid("#170D2444")
        if battle.visual is None and renpy.get_screen("squad_battle_controls"):
            button:
                xfill True
                yfill True
                background None
                keyboard_focus False
                action Function(squad_field_tap, battle)
        if vitals_view[0] is not None:
            for stamp index stamp in (vitals_view[1],):
                timer 4.0 action SetScreenVariable("vitals_view", (None, None))
        if getattr(battle,"spoils",None) and not renpy.get_screen("room_fall"):
            use room_small_chest(0)
        $ acting = battle.units.get(battle.actor) or battle.inspected_unit("ally")
        $ idle_ally = battle.inspected_unit("ally")
        $ hero = acting if acting["side"] == "ally" else idle_ally
        $ visual = battle.visual
        $ controlling = visual is None and renpy.get_screen("squad_battle_controls") is not None and acting["side"] == "ally"
        $ ordered_units = sorted(battle.units.values(), key=lambda unit: squad_battle_position(unit)[1])
        $ moving = visual["actor"] if visual and visual["approach"] else None
        $ sprite_order = [unit for unit in ordered_units if unit["key"] != moving]
        if moving:
            $ sprite_order.append(battle.units[moving])
        $ selected = squad_battle_target(battle) if controlling else None
        $ action = battle.target_mode if controlling else None
        $ legal = battle.targets(action or "normal") if controlling else []
        $ forecast = squad_battle_forecast(battle, action, selected)
        $ affected = squad_secondary_targets(battle, acting, selected, action)
        if selected and ((action == "heal" and acting["key"] == "aurelia") or party_support(acting["key"], battle.support_kind(action))):
            $ affected = [ally for ally in legal if ally is not selected]

        $ contact = visual and visual["impact"] and visual.get("contact")
        $ shake_field = contact or (visual and visual["impact"] and visual.get("recoil"))
        $ kick = int(visual["shake"]*.55)*(1 if visual["dx"]>=0 else -1) if shake_field else 0
        fixed at (strike_kick(kick) if shake_field else Transform()):
            for tile in squad_grid_tiles(battle, selected if action else None, affected):
                if tile.accent:
                    add tile pos tile.origin at squad_target_glow
                else:
                    add tile pos tile.origin
            for unit in ordered_units:
                if unit["hp"] and unit["key"] != moving:
                    $ foot_x, foot_y = squad_battle_position(unit)
                    $ foot_width = int(squad_battle_sprite_size(unit)[0] * .65)
                    add SquadGroundShadow(foot_width) xcenter foot_x ycenter (foot_y - 5)
            for unit in sprite_order:
                if unit.get("rebirth") and not visual:
                    $ egg_size = int(min(squad_battle_sprite_size(unit))*.78)
                    add "images/ui/combat/phoenix_egg.webp" pos squad_battle_position(unit) anchor (.5,1.) xysize (egg_size,egg_size) fit "contain" at phoenix_hatch
                else:
                    use squad_battle_unit(battle, unit, unit is selected, unit in legal, unit in affected, controlling)
            if contact:
                use strike_contact(battle,visual)
            if contact and visual["recoil"]:
                use combat_impact_debris(battle, visual)
        for unit in ordered_units:
            $ aiming_at_part = action == "part" or (battle.aim_part and battle.can_aim_part(action, unit))
            $ damage = (forecast[0] if forecast and not aiming_at_part else 0) if unit is selected else 0
            if unit in affected and action == "forgebreaker":
                $ damage = battle.forgebreaker_damage(acting, unit, False)
            elif unit in affected and action == "heavy":
                $ damage = heavy_secondary_damage(battle, acting, unit)
            use squad_battle_unit_status(battle, unit, unit is selected, unit in legal, unit in affected, damage, vitals_view[0] in ("all", unit["key"]))
        # Keep each unit's target button above overlapping foreground sprites.
        if controlling:
            for unit in ordered_units:
                if unit["hp"]:
                    $ key = unit["key"]
                    for index, cell in enumerate(squad_cells(unit)):
                        $ mask = SquadTile(unit["side"],cell)
                        button:
                            id ("squad_unit_" + key if index == 0 else "squad_cell_{}_{}".format(key,index))
                            pos mask.origin
                            xysize mask.bounds
                            padding (0,0)
                            background None
                            hover_background None
                            focus_mask mask
                            hovered SetField(battle,"hover_unit",key)
                            unhovered SetField(battle,"hover_unit",None)
                            alt unit["name"]
                            action Function(squad_field_tap,battle,key,unit in legal)
        if visual and visual["impact"]:
            for unit in ordered_units:
                use squad_battle_numbers(unit, visual)

        $ proposed = (battle.hover_attack if controlling and battle.menu_group=="attack" else None) or action
        $ schedule = (visual and visual.get("turn_order")) or battle.turn_schedule(5, proposed)
        $ queue = [battle.units[entry[0]] for entry in schedule]
        $ turn_actions = [Show("squad_turn_info", battle=battle, schedule=schedule, slot=i) for i in range(len(queue))] if controlling else []
        $ warnings = [i for i,u in enumerate(queue) if u.get("charging") and u not in queue[:i]]
        $ order = [(combat_portrait(unit["side"], unit["entity"]), unit["name"]) for unit in queue]
        use combat_header(order, battle.turn_number,
                          [SetField(battle, "target_mode", None), SetField(battle, "menu_group", "log")] if controlling else None, ShowMenu(), turn_side=acting["side"], warnings=warnings, turn_actions=turn_actions)
        $ hero_before = visual["before"][hero["key"]] if visual else (hero["hp"], hero["mp"])
        $ hero_hp, hero_mp = hero_before if visual and not visual["impact"] else (hero["hp"], hero["mp"])
        use combat_actor_card(hero["name"], hero["level"], combat_portrait("ally", hero["entity"]),
                              hero_hp, hero["max_hp"], hero_mp, hero["max_mp"], hero_before)

        $ tapped = battle.units.get(vitals_view[0])
        if controlling and not battle.menu_group and tapped and tapped["hp"] and tapped["effects"]:
            frame:
                xalign .5
                ypos 138
                padding (20,10)
                background Solid("#160f24ee")
                hbox:
                    spacing 18
                    text tapped["name"] size 30 color combat_gold yalign .5 substitute False
                    use combat_condition_labels(tapped)
        elif battle.feedback and (not visual or visual["impact"]) and not (controlling and battle.menu_group):
            text battle.feedback:
                xalign 0.5
                ypos 135
                textalign 0.5
                xmaximum 1440
                size 29
                color combat_ink
                substitute False
                outlines [(2, "#191423", 0, 0)]

        if visual and visual["impact"] and visual.get("ally_hit"):
            add "images/ui/combat/damage_rim.svg" xysize (config.screen_width, config.screen_height) at party_damage_fade

screen squad_battle_details(battle, display):
    vbox:
        spacing 9
        $ role_title = enemy_growth[display["data"]["role"]][0] if display["side"]=="enemy" else growth_roles[member_role(display["key"])][0]
        if display["side"] == "enemy":
            $ role_title = "{} · {}".format(renpy.translate_string(role_title), _("Клеток: {}").format(len(squad_cells(display))))
        hbox:
            spacing 18
            use combat_portrait_tile(combat_portrait(display["side"],display["entity"]),display["name"],104)
            vbox:
                spacing 8
                text "{} · {}".format(display["name"],renpy.translate_string(role_title)) size 31 color combat_gold substitute False
                hbox:
                    spacing 14
                    for resource,icon in (("hp","vit"),("mp","mana")):
                        add combat_symbol("stats",icon) xysize (38,38)
                        text "{}  {} / {}".format(resource.upper(),display[resource],display["max_"+resource]) size 28 yalign .5 xsize 244 color combat_ink
        grid 2 3:
            spacing 12
            for stat, title in (("atk", _("Атака")), ("def", _("Защита")), ("spd", _("Скорость")),
                                ("matk", _("Маг. атака")), ("mdef", _("Маг. защита")), ("eva", _("Уклонение"))):
                $ value = battle.effective_speed(display) if stat == "spd" else battle.stat(display, stat)
                $ delta = value - display["stats"][stat]
                hbox:
                    spacing 10
                    add combat_symbol("stats",stat) xysize (38,38)
                    text title size 26 xsize 188 yalign .5 color combat_ink
                    text (str(value) + (" ({:+})".format(delta) if delta else "")) size 26 xsize 194 yalign .5 color ("#96efba" if delta>0 else "#ff928b" if delta<0 else combat_ink)
        if display["side"] == "ally":
            $ hp_gain, mp_gain = battle.turn_recovery(display)
            text renpy.translate_string(_("От характеристик за ход · +{} HP · +{} MP · Контратака {}%")).format(hp_gain, mp_gain, battle.counter_chance(display)) size 25 color combat_gold
        $ statuses = combat_statuses(display)
        null height 12
        text renpy.translate_string(_("Эффекты · {}")).format(len(statuses)) size 32 color combat_gold
        if statuses:
            viewport:
                ysize min(228,76*len(statuses))
                mousewheel True
                draggable True
                scrollbars "vertical"
                vbox:
                    spacing 6
                    for symbol, caption, duration, positive in statuses:
                        button:
                            background Solid("#281b40")
                            hover_background Solid("#493362")
                            padding (14,6)
                            action Show("combat_status_info",symbol=symbol,caption=caption,duration=duration)
                            hbox:
                                spacing 16
                                add combat_symbol("effects",symbol) xysize (56,56)
                                text caption xsize 626 yalign .5 size 25 color ("#A7F0C4" if positive else "#FFB5AB") substitute False
                                text ("×{}".format(duration) if duration else "—") yalign .5 size 26 color combat_gold
            text _("× — осталось ходов носителя") size 23 color combat_muted
        if display.get("data", {}).get("arm_hp"):
            $ part = renpy.translate_string(dungeon_part_name(display["data"]))
            text "{} · {}/{} HP".format(part, display["arm"], display["data"]["arm_hp"]) size 27 color combat_muted
        if display["side"] == "enemy":
            use combat_known_monster_facts(display["entity"])

# Дыхание и боковая реакция независимы. Компенсация нижнего поля
# сохраняет высоту опоры даже у спрайтов с прозрачным отступом.
transform squad_status_motion(seconds, rise, margin, drift, reaction):
    subpixel True
    transform_anchor True
    offset (0, 0)
    yzoom 1.0
    parallel:
        ease seconds yzoom (1.0 + rise) yoffset (margin * rise)
        ease seconds yzoom 1.0 yoffset 0
        repeat
    parallel:
        reaction(drift)

transform squad_struggle(drift):
    easein .32 xoffset (-drift)
    easeout .16 xoffset drift
    ease .24 xoffset (-drift * .55)
    ease .38 xoffset 0
    pause 1.05
    repeat

transform squad_sway(drift):
    ease 1.05 xoffset drift
    ease 2.1 xoffset (-drift)
    ease 1.05 xoffset 0
    repeat

transform squad_flinch(drift):
    pause .72
    easeout .09 xoffset drift
    ease .14 xoffset (-drift * .6)
    ease .19 xoffset 0
    pause .48
    repeat

transform squad_tremble(drift):
    ease .09 xoffset drift
    ease .13 xoffset (-drift)
    ease .10 xoffset 0
    pause .58
    repeat

# Множитель длительности вдоха, глубина, сдвиг как доля размера спрайта.
define squad_motion_profiles = {
    "combat_entangled": (.68, 1.25, .021, squad_struggle),
    "combat_webbed":    (.76, 1.15, .016, squad_struggle),
    "combat_stunned":   (1.32, .56, .014, squad_sway),
    "combat_confused":  (1.10, .80, .020, squad_sway),
    "combat_burning":   (.55, 1.28, .009, squad_flinch),
    "combat_poisoned":  (1.22, 1.24, .006, squad_sway),
    "combat_paralyzed": (1.35, .32, .005, squad_tremble),
    "combat_fear":      (.60, .90, .007, squad_tremble),
    "combat_debuff":    (1.18, .85, 0, None),
}

init python:
    def squad_rest_motion(unit, margin, size):
        entity = unit["entity"]
        pose = combat_pose(None, unit)
        if pose == "combat_frozen":
            return Transform()
        if unit["side"] == "enemy" and pose == "combat":
            return monster_idle_motion(entity, margin, size / 850.0)

        # Разные персонажи не должны дышать в унисон.
        seconds, rise = monster_breath.get(entity, (1.50 + sum(map(ord, entity)) % 9 * .06, .017))
        if pose not in squad_motion_profiles:
            return monster_breathe(seconds, rise, margin)
        tempo, depth, shift, reaction = squad_motion_profiles[pose]
        if reaction is None:
            return monster_breathe(seconds * tempo, rise * depth, margin)
        return squad_status_motion(seconds * tempo, rise * depth, margin, size * shift, reaction)

screen squad_battle_unit(battle, unit, selected, targetable, affected, controlling):
    $ key = unit["key"]
    $ x, y = squad_battle_position(unit)
    $ sprite = squad_battle_sprite(battle, unit)
    $ sprite_size = squad_battle_sprite_size(unit)
    $ padding = squad_bottom_padding.get(unit["entity"], 0)
    $ sprite_y = y + round(min(sprite_size)*padding)
    $ visual = battle.visual
    $ impact = visual and visual["impact"]
    $ before_hp = visual["before"][key][0] if visual else unit["hp"]
    $ living = bool(unit["hp"] if impact else before_hp)
    $ active = key == battle.actor
    $ moving = visual and visual["actor"] == key and visual["approach"]
    $ select_pulse = controlling and battle.selection and battle.selection[0] == key
    $ shade = 1.0 if (living or impact and before_hp) else battle_visual_style["fallen_alpha"]
    $ art = Transform(sprite, xysize=sprite_size, fit="contain", alpha=shade) if sprite else Text(unit["name"][:2].upper(), size=52, color=combat_gold, outlines=[(4, "#21152B", 0, 0)], substitute=False)

    if sprite:
        $ art = squad_mask_art(art, unit, visual, living)
    $ streams = squad_visible_streams(unit, visual) if living else ()
    if streams:
        $ stream_size = (sprite_size[0], round(min(sprite_size) * .82))
        $ stream_base = sprite_y - y + round(min(sprite_size) * .035)
        $ stream_seed = (sum(map(ord, key)) % 17) / 17.0

    if moving:
        $ rest_sprite = squad_battle_sprite(battle, unit, resting=True)
        $ rest_art = Transform(rest_sprite, xysize=sprite_size, fit="contain", alpha=shade) if rest_sprite else art
        if rest_sprite:
            $ rest_art = squad_mask_art(rest_art, unit, visual, living, resting=True)
        $ perspective = squad_motion_scale(y,visual["dy"])
        $ facing = 1 if visual["dx"] >= 0 else -1
        if visual["dx"] or visual["dy"]:
            use battle_tracks(visual, x, y, facing)
        if impact:
            $ art = squad_pose_change(art, rest_art, squad_contact_time)
            fixed at battle_lunge_return(visual["hold"], visual["dx"], visual["dy"], perspective):
                xcenter x
                ypos sprite_y
                yanchor 1.0
                xysize sprite_size
                fixed at run_brake(facing):
                    align (.5,1.)
                    xysize sprite_size
                    if streams:
                        use squad_stream_layer(streams, stream_size, stream_base, stream_seed, False)
                    use squad_battle_sprite_layer(art, visual, key, living, before_hp, sprite_size)
                    if streams:
                        use squad_stream_layer(streams, stream_size, stream_base, stream_seed, True)
        else:
            use dash_trail(visual,rest_art,x,sprite_y,sprite_size[0],sprite_size[1])
            $ strike_at = visual["approach"] - .16 * (visual["approach"] - visual["windup"])
            $ art = squad_pose_change(rest_art, art, strike_at)
            fixed at battle_lunge(visual["approach"], visual["windup"], visual["back_x"], visual["back_y"], visual["dx"], visual["dy"], perspective):
                xcenter x
                ypos sprite_y
                yanchor 1.0
                xysize sprite_size
                if streams:
                    use squad_stream_layer(streams, stream_size, stream_base, stream_seed, False)
                add art align (.5,1.) at run_stride(visual["windup"], (visual["approach"]-visual["windup"])/2., facing)
                if streams:
                    use squad_stream_layer(streams, stream_size, stream_base, stream_seed, True)
    else:
        fixed:
            xcenter x
            ypos sprite_y
            yanchor 1.0
            xysize sprite_size
            if streams:
                use squad_stream_layer(streams, stream_size, stream_base, stream_seed, False)
            if impact and (living or before_hp):
                if living and visual["reactions"].get(key) in ("hit", "critical", "block", "evade") and key != visual["actor"]:
                    $ recovered = squad_battle_sprite(battle, unit, resting=True)
                    if recovered:
                        $ recovered_art = Transform(recovered, xysize=sprite_size, fit="contain", alpha=shade)
                        $ recovered_art = squad_mask_art(recovered_art, unit, visual, living, resting=True)
                        $ art = squad_pose_change(art, recovered_art, min(.28, visual["hold"] * .75))
                use squad_battle_sprite_layer(art, visual, key, living, before_hp, sprite_size)
            elif select_pulse:
                # Key the transform cache by click so the pulse replays on the same unit.
                for serial index serial in (battle.selection[1],):
                    add art at battle_selection_pulse(battle_visual_timing["selection"], battle_visual_style["selection_zoom"]):
                        id ("squad_pulse_{}_{}".format(key, serial))
                        align (0.5, 1.0)
            elif (living and visual is None and battle.heavy_pose != key
                  and (unit["side"] == "ally" or combat_pose(None, unit) != "combat"
                       or (unit["entity"] != "cave_bat" and not unit.get("charging")
                           and not Enrage.bonus(unit)
                           and not (unit["data"].get("arm_hp") and not unit["arm"])))):
                add art align (.5, 1.) at squad_rest_motion(unit, sprite_y - y, min(sprite_size)):
                    id ("squad_idle_{}_{}".format(key, combat_pose(None, unit)))
            else:
                add art align (0.5, 1.0)
            if streams:
                use squad_stream_layer(streams, stream_size, stream_base, stream_seed, True)

    if living and (selected or (not active and (targetable or affected))):
        $ marker, color = ("▼", combat_gold) if selected else ("◇", "#F3AE79") if affected else ("·", combat_muted)
        text marker xcenter (x - 111) ycenter (y - 13) size 37 color color outlines [(2, "#21152B", 0, 0)]

    if controlling and living:
        $ select_unit = Function(squad_field_tap, battle, key, targetable)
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
                hovered SetField(battle,"hover_unit",key)
                unhovered SetField(battle,"hover_unit",None)
                action select_unit

screen squad_battle_sprite_layer(art, visual, key, living, before_hp, sprite_size):
    $ reaction = squad_sprite_reaction(visual, key, living or not before_hp)
    add art at reaction align (0.5, 1.0)
    if visual["reactions"].get(key) in ("block", "ready"):
        $ diameter = round(82 * sprite_size[1] / 590)
        $ shield = Transform("images/ui/combat/guard.webp", xysize=(diameter, diameter), fit="contain")
        add shield at squad_battle_number_motion(visual["hold"]) xalign 0.5 yalign 0.74

screen squad_battle_unit_status(battle, unit, selected, targetable, affected, damage, show_card):
    $ key = unit["key"]
    $ x, y = squad_battle_position(unit)
    $ visual = battle.visual
    $ vitals = (unit["hp"], unit["mp"])
    $ before = visual["before"][key] if visual else vitals
    $ hp, mp = before if visual and not visual["impact"] else vitals
    $ active = key == battle.actor
    if active and hp:
        $ turn_x = x + (-139 if unit["side"] == "ally" else 139)
        add combat_turn_icons[unit["side"]] xcenter turn_x ycenter (y - 54) xysize (90,76) at combat_turn_float
    # Keep the front rim visible below the feet, including the diamond tips.
    $ aura_gap = squad_aura_clearance(unit, visual) if hp and (active or show_card or (selected and battle.target_mode)) else 0
    if show_card and (hp or before[0] or targetable):
        fixed:
            xcenter x
            ypos (y + aura_gap + 3)
            xysize (252, 100)
            use squad_vitals_card(unit, hp, mp, before, damage, active, selected, targetable, affected)
    if (active or show_card or (selected and battle.target_mode)) and hp and not (visual and not visual["impact"]):
        $ badges = combat_statuses(unit)
        if badges:
            hbox:
                xcenter x
                ypos (y + aura_gap + (93 if show_card else 3))
                spacing 4
                for symbol, caption, duration, positive in badges[:6]:
                    fixed:
                        xysize (46,46)
                        add combat_symbol("effects",symbol) xysize (46,46)
                        if duration:
                            text str(duration) align (1.,1.) size 21 outlines [(2,"#150921",0,0)]
                if len(badges)>6:
                    text "+{}".format(len(badges)-6) size 23
    if unit["hp"] and any(e.get("charging")==unit["key"] for e in battle.living("enemy")):
        text "!" pos (x - 104, y - 102) size 47 color "#FF6666" outlines [(3, "#21152B", 0, 0)]
    if unit.get("charging") and unit["hp"]:
        text "!" pos (x + 104, y - 102) size 47 color "#FFD36C" outlines [(3, "#21152B", 0, 0)]

screen squad_vitals_card(unit, hp, mp, before, damage, active, selected, targetable, affected):
    $ key = unit["key"]
    $ border = combat_gold if selected else combat_turn_colors[unit["side"]] if active else "#F3AE79" if affected else "#8F829C" if targetable else "#433750"
    $ name = unit["name"]
    $ name = name if len(name) <= 12 else name[:11].rstrip() + "…"
    frame:
        id ("squad_vitals_" + key)
        xfill True
        padding (8, 5)
        background Solid(combat_panel_fill)
        add Solid(border, xysize=(236, 2))
        vbox:
            spacing 4
            fixed:
                xysize (236, 25)
                $ area = len(squad_cells(unit))
                if area > 1:
                    grid 3 3:
                        spacing 1
                        yalign 0.5
                        for lane in range(3):
                            for depth in range(3):
                                add Solid(combat_gold if (depth,lane) in squad_cells(unit) else "#ffffff35") xysize (7,7)
                add Transform(Text(name, size=22, color=combat_ink, layout="nobreak", substitute=False), crop=(0, 0, 136 if area > 1 else 165, 26)) xpos (29 if area > 1 else 0)
                text "Lv. {}".format(unit["level"]):
                    size 18
                    color (border if active or selected or affected else combat_muted)
                    xalign 1.0
                    yalign 1.0
                    layout "nobreak"
            use squad_resource_row("HP", hp, unit["max_hp"], before[0], "#77C99E" if unit["side"] == "ally" else "#DB737D", 23, damage, "squad_hp_" + key)
            if unit["max_mp"]:
                use squad_resource_row("MP", mp, unit["max_mp"], before[1], "#82BDF2", 20, 0, "squad_mp_" + key)
            if unit["effects"] or unit.get("buff") or unit.get("guard"):
                $ effect_count = len(unit["effects"]) + bool(unit.get("buff")) + bool(unit.get("guard"))
                text "✦ {}".format(effect_count) size 17 color combat_gold

screen squad_resource_row(label, current, maximum, previous, fill, height, damage=0, text_id=None, bar_width=70, text_width=120):
    $ value = "{}/{}".format(current, maximum)
    $ end = bar_width * current // max(1, maximum)
    $ after = bar_width * max(0, current - damage) // max(1, maximum)
    hbox:
        spacing 6
        text label size 19 color combat_muted xsize 33 yalign 0.5
        fixed:
            xysize (bar_width, height)
            bar:
                xysize (bar_width, height)
                value AnimatedValue(current, max(1, maximum), delay=battle_visual_timing["resource"], old_value=previous)
                left_bar Solid(fill)
                right_bar Solid("#382D47")
                thumb None
                left_gutter 0
                right_gutter 0
                bar_resizing True
            if end > after:
                add Solid("#FFD48C") xpos after xysize (end - after, height)
        text value:
            id text_id
            xsize text_width
            yalign 0.5
            textalign 1.0
            layout "nobreak"
            size min(22, (text_width * 7 // 4) // len(value))
            color combat_ink

screen squad_battle_numbers(unit, visual):
    $ entries = visual["numbers"].get(unit["key"], ())
    $ x, y = squad_battle_position(unit)
    for index, (kind, amount, resource) in enumerate(entries):
        $ label = renpy.translate_string(battle_result_labels[kind]) if amount is None else "{:+d}{}".format(amount, " MP" if resource == "mp" else "")
        if amount is not None and kind == "critical":
            $ label = "{} {}".format(renpy.translate_string(battle_result_labels[kind]), label)
        $ color = battle_visual_style.get(kind + "_color", battle_visual_style.get(kind, combat_muted))
        text label at squad_battle_number_motion(visual["hold"]):
            xcenter (x + 46 + 30 * index)
            ypos (y - int(squad_battle_sprite_size(unit)[1]*.24) - 41 * index)
            size (40 if kind == "critical" else 34)
            color color
            outlines [(3, "#21152B", 0, 0)]
            substitute False

screen squad_action_budget(battle):
    frame:
        id "squad_action_budget"
        xpos combat_edge
        ypos 1178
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
    default chatter = SquadBanter(battle)
    default bag_tab = None
    zorder 146

    if not dialogue_ui_active():
        $ menu_group = battle.menu_group
        $ actor = battle.units[battle.actor]
        $ touch = renpy.variant("touch")
        $ target = squad_battle_target(battle)
        $ selected_action = battle.target_mode
        $ reset_action = [SetField(battle, "target_mode", None), SetField(battle, "aim_part", False)]
        $ close_panel = reset_action + [SetField(battle, "menu_group", None)]
        $ back = reset_action if selected_action else ([SetField(battle,"school",None)] if battle.school else [SetField(battle,"menu_group","magic")]) if menu_group=="spells" else close_panel
        key "game_menu" action (back if menu_group else ShowMenu())

        use squad_action_budget(battle)
        if battle.main_blocked(actor) and not menu_group:
            text _("Доступны только дополнительные действия") xpos combat_edge ypos 1130 size 28 color combat_gold outlines [(2,"#180e30",0,0)]
        $ boss = battle.units["enemy_0"]
        if boss["entity"]=="vishap" and not menu_group and not selected_action:
            $ aim_title = renpy.translate_string(_("Фаза {} · Цель · {}")).format(dragon_phase(boss),renpy.translate_string(dragon_parts[boss["aim"]]))
            if boss["warning"] is not None:
                $ aim_title += renpy.translate_string(_(" · Сбей замах · {}")).format(renpy.translate_string(dragon_parts[boss["warning"]]))
            textbutton aim_title:
                id "dragon_aim_button"
                align (.5,.28)
                background Solid("#732f48ef" if boss["warning"] is not None else "#36204bef")
                padding (22,16)
                text_color "#ffdf9b"
                action Show("dragon_aim",boss=boss)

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
                at combat_lift
                xysize ((190, 188) if touch else (180, 146))
                action Return(("end_turn", None, False))

        if menu_group:
            $ panel_width = 1000 if menu_group in ("inspect", "log") else 1480 if menu_group=="spells" else (1450 if battle.formation_rules and target and target["arm"] else 1120) if menu_group=="attack" else 960 if menu_group=="magic" and actor["key"]!="nyra" else 1160
            if selected_action and menu_group in ("attack", "magic", "spells"):
                $ panel_width = max(panel_width, min(2000, 100 + 236 * len(battle.targets(selected_action))))
            $ enemy_aim = selected_action and target and target["side"] == "enemy"
            if enemy_aim:
                $ panel_width = min(panel_width, 1480)
            frame:
                modal True
                align ((.04,.40) if enemy_aim else (.5,.47))
                xsize panel_width
                padding (46,46)
                background opaque_panel
                vbox:
                    xfill True
                    spacing 12
                    if menu_group == "inspect":
                        $ inspected = battle.inspected_unit(battle.inspection_side)
                        hbox:
                            spacing 15
                            $ candidates = battle.living()
                            $ chosen_index = candidates.index(inspected) if inspected in candidates else 0
                            textbutton "◀" style "inventory_tab_button" xysize (90,70) action Function(squad_select_on_field,battle,candidates[chosen_index-1]["key"],False)
                            text renpy.translate_string(_("Осмотр · {} / {}")).format(chosen_index+1,len(candidates)) size 33 color combat_gold yalign .5 xsize 680 textalign .5
                            textbutton "▶" style "inventory_tab_button" xysize (90,70) action Function(squad_select_on_field,battle,candidates[(chosen_index+1)%len(candidates)]["key"],False)
                        use squad_battle_details(battle, inspected)
                    elif menu_group=="spells":
                        use spell_menu(battle,actor)
                    elif menu_group == "log":
                        use combat_log_lines(battle.journal)
                    elif menu_group == "items":
                        $ bag_groups = battle_bag_groups(battle)
                        $ active_tab = bag_tab or next((k for k in ("supplies", "potions", "food") if bag_groups[k]), "supplies")
                        $ carried = bag_groups[active_tab]
                        text _("Боевой инвентарь") size 36 color combat_gold
                        hbox:
                            spacing 10
                            for tab_key, caption in (("supplies", _("Расходники")), ("food", _("Еда")), ("potions", _("Зелья"))):
                                textbutton "{} ({})".format(renpy.translate_string(caption), len(bag_groups[tab_key])):
                                    id ("battle_bag_" + tab_key)
                                    style "inventory_tab_button"
                                    xysize (280, 80)
                                    text_size 28
                                    selected active_tab == tab_key
                                    action SetScreenVariable("bag_tab", tab_key)
                        if not carried:
                            text _("В этой категории пока нет предметов") size 30 color combat_muted
                        else:
                            viewport:
                                id ("battle_bag_list_" + active_tab)
                                ymaximum 450
                                draggable True
                                mousewheel True
                                vbox:
                                    for slot, item_id, count, cmd, enabled, widget in carried:
                                        $ choose = Show("inventory_give",item_id=item_id,slot=slot,sheet=None,owner=None,battle=battle,potion=None if cmd=="inventory_use" else cmd)
                                        use combat_item_row(item_id, count, choose, widget, enabled)
                        if battle.actor == "nyra":
                            textbutton _("Инвентарь"):
                                id "squad_full_inventory"
                                style "combat_command"
                                at combat_lift
                                action Show("nyra_character_sheet", initial_tab="inventory", battle=battle)
                                sensitive battle.available("inventory_use")
                    else:
                        $ actions = squad_control_groups[menu_group]
                        if menu_group == "attack" and (not battle.formation_rules or not target or not target["arm"]):
                            $ actions = actions[:3]
                        if menu_group == "magic":
                            $ actions = tuple(pair for pair in actions if pair[0]=="spell" or actor["key"]=="nyra" or (pair[0]=="heal" and actor["key"]=="aurelia"))
                            if actor["key"]=="ironclad":
                                $ actions += (("forgebreaker",_("Сокрушитель наковален")),)
                        if actions:
                            hbox:
                                spacing 8
                                for action, title in actions:
                                    $ title = squad_battle_title(battle, actor, action, title)
                                    $ enabled = ("shock" not in actor["effects"]) if action=="spell" else battle.available(action)
                                    $ option_target = target if target in battle.targets(action) else None
                                    $ preview = squad_battle_forecast(battle, action, option_target)
                                    button:
                                        id ("squad_action_" + action)
                                        style "combat_command"
                                        at combat_lift
                                        xsize ((panel_width - 96 - (len(actions) - 1) * 8) // len(actions))
                                        yminimum (108 if touch else 94)
                                        action ([SetField(battle,"school",None),SetField(battle,"target_mode",None),SetField(battle,"menu_group","spells")] if action=="spell" else [SetField(battle, "target_mode", action), SetField(battle, "aim_part", False)])
                                        sensitive enabled
                                        hovered SetField(battle,"hover_attack",action)
                                        unhovered SetField(battle,"hover_attack",None)
                                        selected action == selected_action
                                        vbox:
                                            spacing 4
                                            hbox:
                                                xalign .5
                                                spacing 8
                                                if menu_group=="attack":
                                                    use school_badge(action,48)
                                                text title size 27 color combat_ink yalign .5 textalign 0.5 substitute False
                                            if menu_group == "attack" and not getattr(battle,"bonus_active",False):
                                                $ cost = battle.interval_percent(actor, action)
                                                text renpy.translate_string(_("Интервал {}%")).format(cost) size 23 color ("#ff928b" if cost > 125 else combat_ink) xalign .5
                                            if preview and action!="spell":
                                                text str(preview[0]) size 26 color combat_gold xalign 0.5
                                            elif not enabled:
                                                text squad_battle_action_note(battle, actor, action) size 23 color combat_muted xalign 0.5
                                            elif action in squad_attack_actions and action!="spell" and target is not None:
                                                text _("Другая цель") size 23 color combat_muted xalign 0.5
                        if menu_group == "attack":
                            text _("Тяжёлая подряд задержит следующий ход на 75%. Смените основной приём, чтобы снять усталость.") size 24 color combat_gold
                        if selected_action == "heavy" and target and not (battle.aim_part and battle.can_aim_part("heavy", target)):
                            $ shape, percent = heavy_patterns[heavy_pattern(actor)]
                            text renpy.translate_string(_("{} · Урон соседям: {}%")).format(renpy.translate_string(shape), percent) size 26 color combat_gold
                        elif selected_action == "guard":
                            text (charge_forecast(battle,actor) or _("Блок снижает урон следующего удара. Эффект зависит от защиты и выносливости.")) size 28 color combat_ink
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
                    $ support = battle.support_kind(selected_action)
                    $ innate = selected_action == "heal" and actor["key"] == "aurelia"
                    $ group_cast = innate or party_support(actor["key"], support)
                    if legal and target in legal:
                        if support:
                            text "{} · +{}".format(support_title(actor["key"], support),support_amount(battle,actor,support)) size 28 color combat_gold
                        elif innate:
                            text _("Лечение и очищение отряда") size 28 color combat_gold
                        elif target["side"] == "enemy":
                            text ("№ {} · {}".format(int(target["key"].split("_")[-1])+1,target["name"])) size 28 color combat_gold substitute False
                        use squad_target_cards(battle, legal, target, group_cast, "mp" if selected_action=="potion_mp" else "hp", panel_width-100)
                        if not group_cast:
                            use combat_condition_labels(target)
                        $ splash_count = len(squad_secondary_targets(battle, actor, target, selected_action))
                        if splash_count:
                            text renpy.translate_string(_("Красный — цель · Золотой — урон по области (+{})")).format(splash_count) size 25 color combat_gold
                        $ forecast = squad_battle_forecast(battle, selected_action, target)
                        if forecast:
                            $ interval = renpy.translate_string(_(" · Интервал {}")).format(battle.gap(actor,selected_action)) if selected_action in squad_main_actions and not getattr(battle,"bonus_active",False) else ""
                            text (combat_forecast_text(forecast)+interval) size 27 color combat_ink substitute False
                        if battle.can_aim_part(selected_action, target):
                            $ aim_part = battle.aim_part
                            hbox:
                                spacing 8
                                textbutton _("Корпус"):
                                    id "squad_aim_body"
                                    style "combat_command"
                                    at combat_lift
                                    selected not aim_part
                                    action SetField(battle, "aim_part", False)
                                textbutton dungeon_part_name(target["data"]):
                                    id "squad_aim_part"
                                    style "combat_command"
                                    at combat_lift
                                    selected aim_part
                                    action SetField(battle, "aim_part", True)
                        if (aim_part or selected_action == "part") and forecast:
                            hbox:
                                spacing 24
                                use combat_vitals(target["arm"], target["data"]["arm_hp"], damage=forecast[0], width=212)
                                if target.get("charging") and forecast[0]>=target["arm"]:
                                    text _("Попадание сорвёт замах") size 25 color combat_gold
                    elif support or innate:
                        text _("Нет подходящей цели") size 26 color combat_muted
                    hbox:
                        spacing 12
                        textbutton _("Назад") style "combat_command" xminimum 180 yminimum 80 action back
                        if selected_action:
                            $ needs_target = selected_action in squad_attack_actions or selected_action == "heal" or selected_action in squad_potion_actions
                            $ valid = battle.available(selected_action) and (not needs_target or target in legal)
                            textbutton (_("Отступить") if selected_action == "retreat" else _("Подтвердить")):
                                id "squad_confirm"
                                style "combat_command"
                                at combat_lift
                                xminimum 270
                                yminimum 80
                                sensitive valid
                                action Return((selected_action, target["key"] if needs_target and target in legal else None, aim_part))

        if dungeon_combat_taught and not menu_group and not selected_action and battle.visual is None and not renpy.get_screen("stream_training"):
            add chatter

init python:
    def combat_symbol(group, key):
        if group == "stats" and key == "control":
            return game_art("images/ui/combat/stats/control.svg")
        path = "images/ui/combat/{}/{}".format(group,key)
        return game_art(path+".webp" if renpy.loadable(path+".webp") else path+".png")

    def combat_pose(visual, unit):
        key = unit["key"]
        if not unit["hp"]:
            return "combat_defeated"
        if visual:
            if key == visual["actor"]:
                action = visual.get("action")
                poses = dict(normal="attack",quick="fast_attack",heavy="heavy_attack",part="attack",
                    guard="defend",evade="dodge",talent="buff",
                    forgebreaker="skill",potion_hp="buff",potion_mp="buff",inventory_use="buff")
                if action in ("spell", "heal"):
                    return "combat_cast_magic"
                if action in ("normal","quick","heavy") and "critical" in visual["reactions"].values():
                    return "combat_critical"
                if (key == "riot" and visual.get("riot_mark")) or (key == "lirissa" and visual.get("lirissa_wall")):
                    return "combat_skill"
                if action in combat_throws:
                    return "combat_attack"
                if action in poses or action in tonic_items:
                    return "combat_"+poses.get(action,"buff")
            reaction = visual["reactions"].get(key)
            if visual["impact"] and reaction in ("hit","critical","block","evade"):
                return "combat_"+dict(hit="hurt",critical="hurt",block="defend",evade="dodge")[reaction]
        for effect, pose in squad_status_poses:
            if effect in unit["effects"]:
                return pose
        return "combat"

    def combat_statuses(unit):
        rows = []
        if unit.get("staggered"):
            rows.append(("daze",_("Ошеломление"),1,False))
        for key,turns in unit["effects"].items():
            name,duration,tick = dungeon_effect_specs[key]
            title = renpy.translate_string(name)
            if tick:
                title += renpy.translate_string(_(" · −{} HP/ход")).format(tick)
            rows.append((key,title,turns,key=="rally"))
        for key,(amount,turns) in unit.get("blessings",{}).items():
            rows.append(("tonic_"+key,renpy.translate_string(support_labels[key])+" +{}".format(amount),turns,True))
        for key,(amount,turns) in unit.get("tonics",{}).items():
            rows.append(("tonic_"+key,forge_item_name("tonic_"+key)+" +{}".format(amount),turns,True))
        for key,turns in unit.get("infusions",{}).items():
            rows.append((key,renpy.translate_string(_("Восстановление "))+key.upper(),turns,True))
        if unit.get("buff"):
            for k,n in combat_talent_bonuses.get(unit["buff"],{}).items():
                rows.append((k,"{} {:+}".format(renpy.translate_string(dict(nyra_stat_labels).get(k,k)),n),unit["buff_turns"],True))
        if unit.get("barrier"):
            rows.append(("barrier",renpy.translate_string(_("Барьер · {} HP")).format(unit["barrier"]),None,True))
        if unit.get("guard"):
            rows.append((unit["guard"],_("Блок до удара") if unit["guard"]=="guard" else _("Уклонение до удара"),None,True))
        return rows

define combat_effect_help = {
    "tentacles": _("Щупальца удерживают героя. Можно использовать только дополнительные действия."),
    "web": _("Скорость −3. Доступны только дополнительные действия. Огонь может поджечь паутину."),
    "daze": _("Основное действие потеряно. Противник может вылечиться или восстановить ману."),
    "stun": _("Полный пропуск хода, включая дополнительные действия. Прерывает подготовку удара."),
    "freeze": _("Полный пропуск хода. Тяжёлый удар может расколоть лёд."),
    "slow": _("Скорость −2. Следующий ход наступит позже. Из нескольких замедлений действует сильнейшее."),
    "shock": _("Скорость −3. Нельзя использовать заклинания и магическое лечение."),
    "wet": _("Удар молнией может вызвать цепную реакцию и ранить всех врагов."),
    "bleed": _("В конце каждого хода теряется 4 HP."),
    "poison": _("В конце хода наносит 3 урона до учёта сопротивления яду."),
    "burn": _("Атака −10%. В конце хода наносит 5 урона до учёта сопротивления огню."),
    "armor_break": _("Физическая защита снижена на 20%. Магическая защита не меняется."),
    "fear": _("Противник наносит на 25% меньше урона."),
    "blind": _("Противник промахивается при атаке. Может лечиться."),
    "rally": _("Физическая атака увеличена на 3."),
    "barrier": _("Поглощает входящий урон до исчерпания запаса барьера."),
    "guard": _("Усиливает защиту от следующего удара."),
    "evade": _("Шанс уклониться от следующей физической атаки выше на 28 процентных пунктов."),
    "hp": _("В конце хода восстанавливает 2 HP."),
    "mp": _("В конце хода восстанавливает 2 MP."),
}

screen combat_status_info(symbol,caption,duration):
    modal True
    zorder 260
    key "game_menu" action Hide("combat_status_info")
    button:
        xfill True
        yfill True
        background Solid("#0c071cda")
        action Hide("combat_status_info")
    frame:
        modal True
        align (.5,.5)
        background opaque_panel
        xsize 920
        padding (70,65)
        vbox:
            spacing 22
            hbox:
                spacing 20
                add combat_symbol("effects",symbol) xysize (82,82)
                text caption size 34 xsize 660 yalign .5 color combat_gold substitute False
            text combat_effect_help.get(symbol,_("Временный бонус к характеристике. Его величина уже учтена в окне осмотра.")) size 30 color combat_ink
            if duration:
                text _("Осталось ходов носителя — [duration]") size 27 color combat_muted
            textbutton _("Понятно") style "modal_button" xalign .5 action Hide("combat_status_info")

init python:
    def squad_speed_notes(battle, fighter):
        changes = []
        talent = combat_talent_bonuses.get(fighter.get("buff"), {}).get("spd", 0)
        tonic = fighter.get("tonics", {}).get("spd", (0, 0))[0]
        training = battle.stat(fighter, "spd") - fighter["stats"]["spd"] - talent - tonic
        for label, amount in ((_("талант"), talent), (_("тоник"), tonic), (_("тренировка"), training)):
            if amount:
                changes.append("{} {:+}".format(renpy.translate_string(label), amount))
        effects = fighter["effects"]
        penalties = [renpy.translate_string(dungeon_effect_specs[k][0]) for k in ("shock","web","slow") if k in effects]
        if penalties:
            penalty = battle.stat(fighter,"spd") - battle.effective_speed(fighter)
            changes.append("{} −{}".format(" / ".join(penalties), penalty))
        return " (" + ", ".join(changes) + ")" if changes else ""

screen squad_turn_info(battle, schedule, slot):
    modal True
    zorder 260
    $ key, moment, interval = schedule[slot]
    $ fighter = battle.units[key]
    $ fighter_name = fighter["name"]
    $ speed = battle.effective_speed(fighter)
    $ base_speed = fighter["stats"]["spd"]
    $ notes = squad_speed_notes(battle, fighter)
    $ normal_gap = battle.gap(fighter)
    $ wait_time = moment - schedule[0][1]
    $ place = slot + 1
    key "game_menu" action Hide("squad_turn_info")
    button:
        xfill True
        yfill True
        background Solid("#0c071cda")
        action Hide("squad_turn_info")
    frame:
        modal True
        align (.5,.5)
        background opaque_panel
        xsize 1040
        padding (62,54)
        vbox:
            xfill True
            spacing 18
            text _("Место [place] · [fighter_name!q]") size 38 color combat_gold
            use combat_condition_labels(fighter)
            text _("Скорость [speed][notes]") size 34 color combat_ink
            text _("Базовая скорость [base_speed] · Обычный интервал [normal_gap]") size 28 color combat_muted
            if not interval:
                text _("Дополнительный ход вне очереди. Он не сдвигает обычный ход.") size 30 color combat_ink
            else:
                if slot == 0:
                    text _("Ходит сейчас") size 32 color combat_gold
                else:
                    text _("До этого хода — [wait_time] ед. времени") size 32 color combat_gold
                if fighter.get("first_strike") and slot == 0 and battle.turn_number == 1:
                    text _("«Тихий шаг» позволяет Найре опередить первого врага.") size 28 color combat_ink
                if interval != normal_gap:
                    $ modifier = "−20%" if interval < normal_gap else "+25%"
                    text _("Интервал после действия — [interval] ([modifier])") size 30 color combat_ink
            text _("Первым ходит тот, кто раньше будет готов. После хода к его времени прибавляется интервал. При равенстве действует порядок бойцов в бою.") size 27 color combat_ink
            text _("Обычный интервал — 1000 ÷ скорость, с округлением вниз. Минимум 40. Скорость ниже 1 считается равной 1.") size 26 color combat_muted
            textbutton _("Понятно") style "modal_button" xalign .5 action Hide("squad_turn_info")

screen squad_target_cards(battle, legal, target, group_cast, meter, panel_space):
    $ friendly = target["side"] == "ally"
    $ candidates = [u for u in battle.units.values() if u["side"] == "ally"] if friendly else sorted(battle.living("enemy"), key=lambda u: u["cell"])
    $ splash = squad_secondary_targets(battle, battle.units[battle.actor], target, battle.target_mode)
    $ card_width = min(254, (panel_space - 10 * (len(candidates)-1)) // len(candidates))
    $ edge = min(132, card_width - 18)
    hbox:
        xalign .5
        spacing 10
        for unit in candidates:
            $ key = unit["key"]
            $ eligible = unit in legal
            $ marked = eligible and (group_cast or unit is target)
            $ tint = "#80ebc1" if friendly else "#ff5368" if marked else "#ffb535"
            $ secondary = unit in splash
            $ current, cap = unit[meter], unit["max_" + meter]
            button:
                id ("spell_target_" + key)
                xysize (card_width, edge+96)
                padding (4,4)
                background Solid(tint if marked or secondary else "#574665" if eligible else "#392e44")
                hover_background Solid(tint if marked else "#ac85bf")
                action (None if group_cast or not eligible else Function(squad_select_on_field,battle,key,True))
                insensitive_background Solid(tint if marked else "#392e44")
                fixed:
                    xysize (card_width-8, edge+88)
                    add Solid("#24423f" if marked and friendly else "#682333" if marked else "#55371f" if secondary else "#30233e" if eligible else "#211c2d")
                    vbox:
                        align (.5,.5)
                        spacing 4
                        add Transform(combat_portrait(unit["side"],unit["entity"]),xysize=(edge,edge),fit="contain",alpha=1. if eligible else .4) xalign .5
                        $ caption = unit["name"] if friendly else "№ " + str(int(key.split("_")[-1])+1)
                        text caption size 25 color (tint if marked else combat_ink if eligible else combat_muted) xalign .5 substitute False
                        text "{}/{}".format(current, cap) size 22 color combat_ink xalign .5
                        bar value current range max(1,cap) xysize (card_width-26,13) xalign .5 left_bar Solid("#71b6fa" if meter=="mp" else "#ed6a77") right_bar Solid("#160f21")
                    hbox:
                        pos (4,4)
                        spacing 2
                        for condition in combat_conditions(unit)[:3]:
                            add combat_symbol("effects",condition) xysize (42,42)

init python:
    def combat_conditions(unit):
        priority = ("poison", "web", "tentacles", "burn", "freeze", "stun")
        return sorted(unit["effects"], key=lambda k: priority.index(k) if k in priority else len(priority))

screen combat_condition_labels(fighter):
    $ conditions = combat_conditions(fighter)
    if conditions:
        vbox:
            spacing 4
            for condition in conditions[:3]:
                $ label, duration, tick = dungeon_effect_specs[condition]
                $ tint = {"poison":"#adf588", "web":"#bcdeff", "tentacles":"#efafff", "burn":"#ffac76"}.get(condition,combat_ink)
                hbox:
                    spacing 10
                    add combat_symbol("effects",condition) xysize (46,46)
                    text renpy.translate_string(label) size 25 color tint yalign .5 substitute False
                    if tick:
                        text renpy.translate_string(_(" · −{} HP/ход")).format(tick) size 24 color tint yalign .5
                    text renpy.translate_string(_("Осталось ходов: {}")).format(fighter["effects"][condition]) size 24 color combat_ink yalign .5

transform phoenix_hatch:
    alpha .25 zoom .6
    easeout .2 alpha 1. zoom 1.
    ease .25 zoom 1.1
    ease .2 zoom .95
    easein .3 alpha 0. zoom 1.3
