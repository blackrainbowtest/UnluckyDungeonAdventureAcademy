screen world_map(story_mode=False):
    modal True
    zorder 150

    default blocked_location = False
    key "game_menu" action (Function(tutorial_focus_miss, "world_map", "map_main_gate") if guild_gate_tutorial else Hide("world_map"))

    add "gui/overlay/confirm.png"

    fixed:
        xysize (1672, 941)
        at Transform(zoom=1.5, align=(0.5, 0.5))

        add "images/maps/academy_map.webp"

        $ mapped_locations = [(key, info) for key, info in location_database.items() if "map_plaque" in info]
        $ guided_location = quest_next_step(world_state["current_location"])
        for location_id, location in mapped_locations:
            $ x, y, width, height, icon_inset = location["map_plaque"]
            $ available = not forest_map_blocked() and academy_location_available(location_id)
            $ target_id = location_id if story_mode else location.get("map_destination", location_id)
            $ location_name = renpy.translate_string(location["name"])
            $ name_center = (width + icon_inset) // 2

            button:
                id ("map_" + location_id)
                pos (x, y)
                xysize (width, height)
                padding (0, 0)
                background (Solid("#52967677") if available and target_id == guided_location else None)
                hover_background Solid("#E9B2FF30")
                alt (location_name if available else renpy.translate_string(_("{name} (закрыто)")).format(name=location_name))
                if guild_gate_tutorial and target_id != "main_gate":
                    action Function(tutorial_focus_miss, "world_map", "map_main_gate")
                elif target_id == world_state["current_location"]:
                    action Hide("world_map")
                elif available and story_mode:
                    # Travel must not interrupt the scripted sequence.
                    action NullAction()
                elif available and academy_refusal(target_id):
                    action [Hide("world_map"), SetVariable("academy_stay_reason", academy_refusal(target_id)), Jump("academy_stay")]
                elif available:
                    action [
                        Hide("world_map"),
                        SetDict(world_state, "current_location", target_id),
                        SetVariable("guild_gate_tutorial", False) if target_id == "main_gate" else NullAction(),
                        Jump("academy_location")
                    ]
                else:
                    action SetScreenVariable("blocked_location", True)

                text location_name:
                    xcenter name_center
                    yalign 0.5
                    xsize (width - icon_inset - 8)
                    textalign 0.5
                    size (19 if location_id == "academy_hall" else 14 if width - icon_inset < 125 else 16)
                    color ("#FFF1C1" if available else "#E0C9EB")
                    outlines [(1, "#140A21", 0, 0)]

            if available and guild_gate_tutorial and target_id == "main_gate":
                fixed:
                    pos (x, y)
                    xysize (width, height)
                    use tutorial_marker(icon_inset // 2, height // 2)

            if not available:
                add Transform("images/ui/hud/ui_lock.webp", xysize=(36, 36)):
                    id ("map_lock_" + location_id)
                    xcenter (x + name_center)
                    ycenter (y + height // 2)

        textbutton "X":
            style "page_button"
            text_style "page_button_text"
            align (1.0, 0.0)
            offset (-12, 12)
            xysize (56, 56)
            idle_background Transform("gui/file_slots/page_button_idle.webp", xysize=(56, 56))
            hover_background Transform("gui/file_slots/page_button_hover.webp", xysize=(56, 56))
            text_size 30
            alt _("Закрыть карту")
            action (Function(tutorial_focus_miss, "world_map", "map_main_gate") if guild_gate_tutorial else Hide("world_map"))

    if guild_gate_tutorial:
        use tutorial_focus("world_map", "map_main_gate", "aurelia")

    if blocked_location:
        use dialogue_panel(
            player["name"], (_("До шести утра автобусов нет. Можно переночевать на дереве у опушки.") if forest_map_blocked() and not forest_bus_running() else _("Сначала закончим сбор серебролиста.") if forest_map_blocked() else _("Мне пока туда нельзя.")),
            is_nyra=True, on_dismiss=SetScreenVariable("blocked_location", False)
        )
