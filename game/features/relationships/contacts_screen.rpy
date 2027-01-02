screen nyra_contacts_content(panel_width, panel_height):
    $ known = tuple(npc_id for npc_id in character_profiles
                    if npc_id in player_contacts or nyra_character_has_met(npc_id))
    text renpy.translate_string(_("Ваш уровень · {}")).format(player["level"]) xpos (panel_width-550) ypos 60 size 30 color "#ffd990"
    viewport:
        id "contacts_view"
        pos (118, 246)
        xysize (panel_width - 236, panel_height - 300)
        draggable True
        mousewheel True
        $ contact_rows = (len(character_profiles)+1)//2
        grid 2 contact_rows:
            allow_underfull True
            spacing 18
            for npc_id in known + tuple(k for k in character_profiles if k not in known):
                $ revealed = npc_id in known
                $ display_name = character_name(npc_id) if revealed else _("Нет данных")
                $ contact = character_profiles[npc_id]
                $ portrait = character_portrait(npc_id) if revealed else missing_art
                button:
                    id ("nyra_contact_" + npc_id if revealed else "unknown_contact_" + npc_id)
                    sensitive revealed
                    style "modal_filter_button"
                    background modal_list_panels["member"]
                    xysize ((panel_width-254)//2,210)
                    padding (24, 22)
                    alt display_name
                    action Show("character_profile", npc_id=npc_id, from_contacts=True)
                    hbox:
                        spacing 24
                        fixed:
                            xysize (146, 146)
                            add Solid("#503454")
                            if portrait:
                                add Transform(portrait, xysize=(146, 146), fit="contain") align (0.5, 0.5)
                            else:
                                text character_name(npc_id)[0] align (0.5, 0.5) size 72 color "#E9B2FF"
                        if revealed and npc_id in arcana_native:
                            use school_badge(magic_type(npc_id))
                        vbox:
                            xsize 620
                            spacing 10
                            text display_name size 39 color "#FFF1DA"
                            if revealed:
                                $ bond = character_friendship(npc_id)
                                $ stage = next(title for threshold,title in character_relationship_levels if bond >= threshold)
                                hbox:
                                    spacing 18
                                    if npc_id in companion_progress:
                                        text renpy.translate_string(_("Ур. {}")).format(member_level(npc_id)) size 28 color "#ffd990"
                                    add game_art(character_heart) xysize (36,36)
                                    text "[bond]%" size 29 color "#ff9eca"
                                    text renpy.translate_string(stage) size 28 color "#dec3ff"
                                bar:
                                    value StaticValue(bond,100)
                                    xysize (590,12)
                                    left_bar Solid("#ff89bc")
                                    right_bar Solid("#32203a")
                                    thumb None
                            else:
                                text _("Нет данных") size 28 color "#b49bbd"
    vbar:
        style "nyra_inventory_scrollbar"
        pos (panel_width - 100, 246)
        xysize (32, panel_height - 300)
        value YScrollValue("contacts_view")
        unscrollable "hide"
