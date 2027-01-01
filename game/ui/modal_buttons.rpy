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
