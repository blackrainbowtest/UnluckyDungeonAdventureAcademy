# Shared faces. Frame stretches only the centre of the rectangular buttons.
# A zero border scales the whole medallion inside the button's square bounds.
init -10 python:
    def academy_button_faces():
        purple = Transform("gui/choice/choice_button_idle.webp", xysize=(360, 64))
        blue = Transform("gui/character_creation/modal/modal_button_primary.webp", xysize=(344, 64))
        faces = {
            "primary": Frame(purple, 29, 16),
            "secondary": Frame(blue, 32, 16),
            "danger": Frame(Transform(purple, matrixcolor=ColorizeMatrix("#530916", "#ffd395")), 29, 16),
            "round": Frame("images/ui/combat/radial/base.webp", 0, 0),
            "square": Frame("gui/file_slots/page_button_idle.webp", 0, 0),
        }

        def states(face):
            return dict(
                background=face,
                hover_background=Transform(face, matrixcolor=BrightnessMatrix(.14)),
                selected_background=Transform(face, matrixcolor=BrightnessMatrix(.22)),
                selected_hover_background=Transform(face, matrixcolor=BrightnessMatrix(.30)),
                insensitive_background=Transform(face, matrixcolor=SaturationMatrix(0.), alpha=.58),
            )

        return {key: states(face) for key, face in faces.items()}

define -5 academy_faces = academy_button_faces()

style academy_primary is button:
    properties academy_faces["primary"]

style academy_secondary is button:
    properties academy_faces["secondary"]

style academy_danger is button:
    properties academy_faces["danger"]
    padding (0, 0)

style academy_square is button:
    properties academy_faces["square"]
    padding (0, 0)
