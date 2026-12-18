screen nyra_contacts_content(panel_width, panel_height):
    $ known = tuple(npc_id for npc_id in character_profiles
                    if npc_id in player_contacts or nyra_character_has_met(npc_id))
    viewport:
        pos (118, 246)
        xysize (panel_width - 236, panel_height - 300)
        draggable True
        mousewheel True
        vbox:
            xfill True
            spacing 18
            if not known:
                text _("Здесь появятся знакомые Найры.") size 38 color "#E9DCEF"
            for npc_id in known:
                $ contact = character_profiles[npc_id]
                $ portrait = character_profile_portrait(npc_id)
                button:
                    id ("nyra_contact_" + npc_id)
                    xfill True
                    padding (28, 22)
                    background Solid("#302039")
                    hover_background Solid("#503454")
                    alt renpy.translate_string(contact["name"])
                    action Show("character_profile", npc_id=npc_id, from_contacts=True)
                    hbox:
                        spacing 24
                        fixed:
                            xysize (146, 146)
                            add Solid("#503454")
                            if portrait:
                                add Transform(portrait, xysize=(146, 146), fit="contain") align (0.5, 0.5)
                            else:
                                text renpy.translate_string(contact["name"])[0] align (0.5, 0.5) size 72 color "#E9B2FF"
                        vbox:
                            xsize 990
                            spacing 8
                            text renpy.translate_string(contact["name"]) size 42 color "#FFF1DA"
                            text renpy.translate_string(contact["description"]) size 32 color "#E9DCEF"
                        fixed:
                            xysize (370, 146)
                            use character_relationship_meter(npc_id, compact=True)
