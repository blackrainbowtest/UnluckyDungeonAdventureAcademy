define combat_nyra_zoom = 0.80

define combat_panel_fill = "#191423EB"
define combat_gold = "#F7D79D"
define combat_ink = "#FFF1DC"
define combat_muted = "#DBCBDF"
define combat_edge = 48
define combat_actions_y = 1246
define combat_touch_actions_y = 1204
define combat_action_icons = {
    "attack": "images/ui/combat/attack.webp",
    "defense": "images/ui/combat/guard.webp",
    "magic": "images/ui/hud/hud_icon_skills.webp",
    "items": "images/ui/hud/hud_icon_inventory.webp",
    "inspect": "images/ui/dungeon_findings/inspect.webp",
}

transform combat_lift:
    subpixel True
    on hover, selected_hover:
        easeout .10 yoffset -7 matrixcolor BrightnessMatrix(.13)
        easein .08 yoffset -4
    on idle, selected_idle, insensitive:
        ease .14 yoffset 0 matrixcolor BrightnessMatrix(0.)

style combat_command is button:
    background modal_surface("#291d42","#98749e","#573566")
    hover_background modal_surface("#503064","#ffda8b","#985389")
    selected_background modal_surface("#583155","#ffc261","#be745a")
    selected_hover_background modal_surface("#724264","#ffe7b0","#e48f69")
    insensitive_background modal_surface("#211c2c","#514657","#382d42")
    padding (18, 12)

style combat_command_text is button_text:
    size 33
    color combat_ink
    selected_color "#FFF4D7"
    hover_color "#FFFFFF"
    insensitive_color "#C9B9CB"
    xalign 0.5
    textalign 0.5

init python:
    def monster_icon_file(filename):
        path = encyclopedia_art + filename
        if renpy.loadable(path):
            return path
        key = filename.removesuffix(".webp")
        if key in bus_enemy_ids:
            sprite = "images/characters/{0}/sprites/combat/{0}_combat.webp".format(key)
            return sprite if renpy.loadable(sprite) else bus_enemy_symbol(key)
        if filename == "cave_bat.webp":
            return "images/characters/cave_bat/sprites/cave_bat_neutral.webp"
        if filename in ("forest_queen.webp","silk_spider.webp"):
            return encyclopedia_art + "venom_spider.webp"
        return path

    def combat_portrait(side, entity):
        if side == "enemy":
            path = monster_icon_file(entity + ".webp")
            return game_art(path)
        return character_portrait(entity)

    def combat_forecast_text(forecast):
        if forecast is None:
            return ""
        damage, hit, critical = forecast
        return renpy.translate_string(_("Обычный урон {damage} · Попадание {hit}% · Крит. {critical}%")).format(
            damage=damage, hit=hit, critical=critical)

screen combat_portrait_tile(portrait, name, size, active=False):
    fixed:
        xysize (size, size)
        add Solid(combat_gold if active else "#796580")
        add Solid("#21182B") pos (3, 3) xysize (size - 6, size - 6)
        if portrait:
            add Transform(portrait, xysize=(size - 8, size - 8), fit="contain") align (0.5, 0.5)
        else:
            text name[:2].upper() size (size // 3) color combat_gold align (0.5, 0.5) substitute False

define combat_turn_colors = {"ally": "#76EBFF", "enemy": "#FF7264"}
define combat_turn_icons = {"ally": "images/ui/combat/turn_ally.svg", "enemy": "images/ui/combat/turn_enemy.svg"}

transform combat_turn_float:
    ease 0.65 yoffset -5
    ease 0.65 yoffset 0
    repeat

screen combat_header_button(icon, caption, command, widget_id, cx):
    fixed:
        xcenter cx ycenter 82
        xysize (132,132)
        add (radial_dir+"shadow.svg") xysize (152,152) pos (-10,-4) alpha .75
        $ art = Composite((132,132),
            (0,0), Transform(radial_dir+"base.webp", xysize=(132,132)),
            (30,27), Transform(radial_dir+icon, xysize=(72,72)))
        imagebutton:
            id widget_id
            at combat_lift
            idle art
            insensitive Transform(art, matrixcolor=SaturationMatrix(.15), alpha=.68)
            alt caption
            tooltip caption
            action command

screen combat_header(order, turn, combat_log, menu_action, turn_side, warnings=(), turn_actions=()):
    fixed:
        pos (combat_edge,32)
        xysize (240,108)
        add (radial_dir+"turn_badge.svg")
        text "{} {}".format(renpy.translate_string(_("Ход")), turn):
            xcenter 120 ycenter 50
            size (40 if turn < 1000 else 32)
            color combat_gold
            outlines [(2,"#1a0d21",0,2)]
            layout "nobreak"
    use combat_header_button("header_log.svg", _("Журнал"), combat_log, "combat_log", combat_edge+319)
    use combat_header_button("header_menu.svg", _("Меню"), menu_action, "combat_menu", config.screen_width-combat_edge-66)
    hbox:
        id "combat_turn_order"
        xalign 0.5
        ypos 28
        spacing 10
        for index, (portrait, name) in enumerate(order):
            $ tile_size = 108 if index == 0 else 92
            fixed:
                yalign .5
                xysize (tile_size, tile_size)
                if index == 0:
                    add Solid(combat_turn_colors[turn_side]) pos (-4,-4) xysize (116,116)
                use combat_portrait_tile(portrait, name, tile_size, active=index == 0)
                if index == 0:
                    add combat_turn_icons[turn_side] xysize (78,66) xcenter -27 ycenter 54
                if turn_actions:
                    button:
                        xysize (tile_size,tile_size)
                        padding (0,0)
                        background None
                        hover_background Solid("#FFFFFF20")
                        alt name
                        action turn_actions[index]
                if index in warnings:
                    text "!" align (1.0,0.0) size 40 color "#FFBD59" outlines [(3,"#5B161B",0,0)]
        text "…" size 40 yalign 0.5 color combat_muted

screen combat_vitals(hp, maximum, mp=0, max_mp=0, damage=0, ally=False, width=168):
    $ hp_fill = max(0, min(width, width * hp // max(1, maximum)))
    $ safe_hp = max(0, hp - damage)
    $ after_fill = max(0, min(width, width * safe_hp // max(1, maximum)))
    vbox:
        spacing 5
        fixed:
            xysize (width, 14)
            add Solid("#221A2A")
            if hp_fill:
                add Solid("#77C99E" if ally else "#DB737D") xysize (hp_fill, 14)
            if after_fill < hp_fill:
                add Solid("#FFD48C") xpos after_fill xysize (hp_fill - after_fill, 14)
        if max_mp:
            fixed:
                xysize (width, 8)
                add Solid("#221A2A")
                if mp:
                    add Solid("#82BDF2") xysize (max(1, width * mp // max_mp), 8)

screen combat_actor_card(battle, hero, hp, mp, before, controlling):
    $ portrait = combat_portrait("ally", hero["entity"])
    $ heading = renpy.translate_string(_("{name} · ур. {level}")).format(name=hero["name"], level=hero["level"])
    fixed:
        pos (combat_edge, 1120)
        xysize (896, 294)
        add (radial_dir + "actor_card.svg")
        if portrait:
            $ face = AlphaMask(Transform(portrait, xysize=(116,116), fit="cover"), radial_dir+"inspect_mask.svg")
            add face xysize (134,134) xcenter 114 ycenter 101
        else:
            text hero["name"][:2].upper() xcenter 114 ycenter 101 size 44 color combat_gold substitute False
        text heading xpos 218 ycenter 50 size min(37, 750 // max(1,len(heading))) color combat_gold layout "nobreak" substitute False
        for i, (kind, amount, tint) in enumerate((("hp",hp,"#70e2ae"), ("mp",mp,"#81c7ff"))):
            $ cap = hero["max_"+kind]
            if cap or kind=="hp":
                $ row_y = 106 + 44*i if hero["max_mp"] else 128
                $ amount_text = "{} / {}".format(amount,cap)
                add combat_symbol("effects",kind) xysize (42,42) xpos 212 ycenter row_y
                text kind.upper() xpos 262 ycenter row_y size 26 color tint
                add Solid("#776481") xpos 321 ycenter row_y xysize (340,24)
                bar:
                    xpos 323 ycenter row_y xysize (336,20)
                    value AnimatedValue(amount, max(1,cap), delay=battle_visual_timing["resource"], old_value=before[i])
                    left_bar Solid(tint)
                    right_bar Solid("#382d47")
                    thumb None
                    left_gutter 0
                    right_gutter 0
                add Solid("#ffffff35") pos (323,row_y-10) xysize (336,4)
                text amount_text xpos 849 xanchor 1.0 ycenter row_y size min(29, 292//len(amount_text)) color combat_ink layout "nobreak"
        if controlling:
            use squad_action_budget(battle)
        else:
            $ current = battle.units.get(battle.actor) or hero
            hbox:
                xcenter 448 ycenter 215 spacing 14
                add combat_turn_icons[current["side"]] xysize (42,42)
                text current["name"] yalign .5 size 29 color combat_turn_colors[current["side"]] substitute False

screen combat_command_button(group, caption, button_action, widget_id, selected=False, enabled=True):
    $ touch = renpy.variant("touch")
    button:
        id widget_id
        at combat_lift
        style "combat_command"
        xysize ((190, 188) if touch else (180, 146))
        action button_action
        selected selected
        sensitive enabled
        alt caption
        vbox:
            align (0.5, 0.5)
            spacing 7
            add Transform(combat_action_icons[group], xysize=((84, 84) if touch else (68, 68)), fit="contain") xalign 0.5
            text caption size (33 if touch else 31) color (combat_gold if selected else combat_ink if enabled else combat_muted) xalign 0.5
            if selected:
                add Solid(combat_gold, xysize=(42, 3)) xalign 0.5

screen combat_item_row(item_id, amount, button_action, widget_id, available):
    $ item = item_database[item_id]
    button:
        id widget_id
        at combat_lift
        style "combat_command"
        action button_action
        sensitive available
        xfill True
        yminimum 88
        hbox:
            spacing 16
            add Transform(equipment_icon(item_id), xysize=(92, 92), fit="contain") yalign 0.5
            vbox:
                spacing 2
                text "{}  ×{}".format(renpy.translate_string(item["name"]), amount) size 30 color combat_ink substitute False
                if available:
                    text item.get("effect",item.get("description","")) size 24 color combat_muted xmaximum 900
                else:
                    text _("Нет подходящей цели") size 24 color combat_muted

screen combat_log_lines(lines):
    viewport:
        ymaximum 350
        mousewheel True
        draggable True
        scrollbars "vertical"
        vbox:
            spacing 9
            for entry in reversed(lines):
                text entry size 30 color combat_ink substitute False
            if not lines:
                text _("Журнал пуст") size 30 color combat_muted

screen combat_known_monster_facts(monster_id):
    $ facts = encyclopedia_monsters.get(monster_id, {}).get("facts", {})
    $ revealed = [key for key in encyclopedia_knowledge.get(monster_id, ()) if key in facts and facts[key][1] and (key in ("ice","lightning") or (key=="basic" and monster_id in ("sewer_weaver","vishap","forest_queen","silk_spider","cave_mimic")))]
    for fact in revealed:
        text encyclopedia_fact_text(monster_id, fact) size 26 color combat_muted substitute False
