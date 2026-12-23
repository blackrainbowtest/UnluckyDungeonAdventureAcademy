screen nyra_player_panel(title, close_label, close_action, panel_size, close_id="player_panel_close"):
    key "game_menu" action close_action
    add "gui/overlay/confirm.png"

    fixed:
        align (0.5, 0.5)
        xysize panel_size
        add Frame(inventory_art + "inventory_panel.webp", 85, 85)

        text title:
            xalign 0.5
            ypos 48
            size 56
            color "#FFF1C1"

        textbutton "×":
            id close_id
            style "modal_close_button"
            pos (panel_size[0] - (166 if renpy.variant("touch") else 124), 28)
            alt close_label
            action close_action

        transclude


init python:
    class TutorialDot(renpy.Displayable):
        def __init__(self, color):
            super().__init__()
            self.color = color

        def render(self, width, height, st, at):
            dot = renpy.Render(32, 32)
            canvas = dot.canvas()
            canvas.circle("#63451E", (16, 16), 15)
            canvas.circle(self.color, (16, 16), 12)
            return dot

screen tutorial_marker(x=None, y=None, color="#FFDC56"):
    add TutorialDot(color):
        xpos (x if x is not None else 0.5)
        xanchor 0.5
        ypos (3 if y is None else y)
        yanchor (0.0 if y is None else 0.5)
        at tutorial_marker_pulse

transform tutorial_marker_pulse:
    alpha 1.0
    ease 0.55 alpha 0.60
    ease 0.55 alpha 1.0
    repeat
