init -2 python:
    def modal_list_art():
        def panel(name, fill, edge, border=2, dashed=False):
            dash = ' stroke-dasharray="10 8"' if dashed else ''
            svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="80" height="80">'
                   '<rect x="3" y="3" width="74" height="74" rx="14" fill="{}" stroke="{}" stroke-width="{}"{}/></svg>').format(fill, edge, border, dash)
            return Frame(im.Data(svg.encode("ascii"), "modal_list_"+name+".svg"), 20, 20, tile=dashed)
        return {
            "row": panel("row","#241d30","#52445f"),
            "empty": panel("empty","#211a2b","#5c4e69",2,True),
            "member": panel("member","#302539","#776281"),
            "focus": panel("focus","#453043","#f3c672",4),
            "hover": panel("hover","#43344e","#b399c5"),
            "action": panel("action","#362941","#90729f"),
            "growth": panel("growth","#25403f","#699e90"),
            "remove": panel("remove","#412431","#985562"),
        }

define -1 modal_list_panels = modal_list_art()

define opaque_panel = Frame(Composite((600,900),
    (32,32), Solid("#180e30", xysize=(536,836)),
    (0,0), "images/ui/inventory/inventory_panel.webp"), 85,85)

# Общая рамка действий в окнах. Перемещение по сцене оформлено в travel_ui.
init -10 python:
    def modal_surface(fill, border, highlight):
        return Frame(Composite((40, 40),
            (0, 0), Solid(border, xysize=(40, 40)),
            (3, 3), Solid(highlight, xysize=(34, 34)),
            (3, 6), Solid(fill, xysize=(34, 31)),
        ), 12, 12)

style modal_button is button:
    properties academy_faces["secondary"]
    padding (18, 10)

style modal_button_text is button_text:
    align (0.5, 0.5)
    text_align 0.5
    color "#FFF1DA"
    hover_color "#FFFFFF"
    selected_color "#FFE5A8"
    insensitive_color "#C6B6CC"
    size 36

style modal_action_button is modal_button:
    yminimum 96
    xminimum 118

style modal_action_button_text is modal_button_text:
    size 36

style modal_action_button:
    variant "touch"
    yminimum 152
    xminimum 152

style modal_action_button_text:
    variant "touch"
    size 43

style modal_primary_button is modal_action_button:
    properties academy_faces["primary"]

style modal_primary_button_text is modal_action_button_text:
    bold True

style modal_close_button is modal_button:
    properties academy_faces["round"]
    padding (0, 0)
    xysize (88, 88)

style modal_close_button:
    variant "touch"
    xysize (130, 130)

style modal_close_button_text is modal_button_text:
    size 62

# Secondary navigation within a sheet. Reserve the ornate faces for primary actions.
style modal_filter_button is button:
    background modal_list_panels["row"]
    hover_background modal_list_panels["hover"]
    selected_background modal_list_panels["focus"]
    insensitive_background modal_list_panels["empty"]
    padding (24, 10)
    yminimum 74

style modal_filter_button_text is modal_button_text:
    color "#e3d8ec"
    selected_color "#ffe0a6"
    size 30
