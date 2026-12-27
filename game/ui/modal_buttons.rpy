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
    background modal_surface("#49294F", "#976B94", "#704470")
    hover_background modal_surface("#6A3C69", "#FFCF85", "#965783")
    selected_background modal_surface("#753D64", "#FFD990", "#AC647F")
    selected_hover_background modal_surface("#884A77", "#FFF0C6", "#BC7797")
    insensitive_background modal_surface("#302635", "#5B4960", "#423449")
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
    insensitive_background modal_surface("#302635", "#5B4960", "#423449")
    background modal_surface("#793950", "#F3BE74", "#AC5E69")
    hover_background modal_surface("#99495F", "#FFE5A8", "#C77370")

style modal_primary_button_text is modal_action_button_text:
    bold True

style modal_close_button is modal_button:
    padding (0, 0)
    xysize (88, 88)

style modal_close_button:
    variant "touch"
    xysize (130, 130)

style modal_close_button_text is modal_button_text:
    size 62
