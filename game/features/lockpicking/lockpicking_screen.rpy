init python:
    import renpy.pygame as lockpicking_events

    class LockpickingDrag(renpy.Displayable):
        def __init__(self, session):
            super(LockpickingDrag, self).__init__()
            self.session = session
            self.drag_start = None
            self.angle_start = 0.0

        def render(self, width, height, st, at):
            return renpy.Render(width, height)

        def event(self, ev, x, y, st):
            events = lockpicking_events
            if self.session.phase != "searching":
                self.drag_start = None
                return None
            if ev.type == events.MOUSEBUTTONDOWN and ev.button == 1:
                width, height = lockpicking_geometry["board"]
                if 0 <= x < width and 0 <= y < height:
                    self.drag_start = x
                    self.angle_start = self.session.angle
                    raise renpy.IgnoreEvent()
            if self.drag_start is not None and (ev.type == events.MOUSEMOTION
                                                 or (ev.type == events.MOUSEBUTTONUP and ev.button == 1)):
                delta = (x - self.drag_start) * lockpicking_tuning["drag_degrees_per_pixel"]
                self.session.set_angle(self.angle_start + delta)
                if ev.type == events.MOUSEBUTTONUP:
                    self.drag_start = None
                raise renpy.IgnoreEvent()

screen lockpicking_screen(session, chest_name, is_door=False):
    on "show" action SetField(config, "skipping", None)
    key "skip" action NullAction()
    key "toggle_skip" action NullAction()
    key "fast_skip" action NullAction()
    modal True
    zorder 150
    default drag_input = LockpickingDrag(session)

    $ touch = renpy.variant("touch")
    $ panel = lockpicking_geometry["touch_panel" if touch else "panel"]
    $ completed = session.record["completed_stages"]
    $ required = session.record["required_stages"]
    $ picks = inventory_count("lockpick")
    $ can_turn = session.phase == "searching" and picks > 0
    $ status = {
        "stage_success": _("Этап пройден"),
        "pick_breaking": _("Отмычка сломалась"),
        "no_lockpicks": _("Нет отмычек"),
        "completed": _("Замок открыт"),
    }.get(session.phase)

    on "hide" action Function(lockpicking_stop_audio, _update_screens=False)
    key ["game_menu", "K_AC_BACK"] action Function(session.stop)
    if can_turn:
        key ["K_a", "K_LEFT", "repeat_K_a", "repeat_K_LEFT"] action Function(session.step, -1, _update_screens=False)
        key ["K_d", "K_RIGHT", "repeat_K_d", "repeat_K_RIGHT"] action Function(session.step, 1, _update_screens=False)
        key ["K_SPACE", "K_RETURN", "K_KP_ENTER"] action Function(session.confirm)
    timer lockpicking_tuning["timer_interval"] repeat True action Function(session.tick, _update_screens=False)

    if is_door:
        add (lockpicking_art + "door.webp")
    else:
        add (lockpicking_art + ("chest_open.webp" if session.phase == "completed" else "chest_closed.webp"))
    add Solid("#160E18A8", xysize=(config.screen_width, 290)) yalign 0.0
    add Solid("#160E18C0", xysize=(config.screen_width, 420)) yalign 1.0
    fixed:
        align (0.5, 0.5)
        xysize panel

        vbox:
            xalign 0.5
            ypos 48
            spacing 9
            text "{} · {}".format(renpy.translate_string(_("Взлом замка")), renpy.translate_string(chest_name)):
                id "lockpicking_title"
                size 51
                color "#FFF1C1"
                xalign 0.5
            text session.difficulty["name"] size 34 color "#E9B2FF" xalign 0.5
            text _("Прогресс: [completed]/[required]") id "lockpicking_progress" size 37 color "#FFF1C1" xalign 0.5
            hbox:
                xalign 0.5
                spacing 16
                for stage in range(required):
                    text ("●" if stage < completed else "○") size 34 color ("#FFD891" if stage < completed else "#C9AFD6")

        if session.phase != "completed":
            fixed:
                xalign 0.5
                ypos 235
                xysize lockpicking_geometry["board"]
                add (lockpicking_art + lockpicking_geometry["core"]["file"]) at lockpicking_piece("core", session, session.phase)
                add (lockpicking_art + lockpicking_geometry["body"]["file"]) at lockpicking_piece("body", session, None)
                add (lockpicking_art + lockpicking_geometry["wrench"]["file"]) at lockpicking_piece("wrench", session, session.phase)
                add (lockpicking_art + lockpicking_geometry["pick"]["file"]) at lockpicking_piece("pick", session, session.phase)
                add drag_input

        vbox:
            xalign 0.5
            ypos 984
            spacing 12
            if status:
                text status id "lockpicking_status" size 38 color "#FFD891" xalign 0.5
            else:
                text _("Ищи положение, в котором отмычка дрожит меньше.") size 34 color "#FFF1C1" xalign 0.5
            text _("Отмычек в инвентаре: [picks]") id "lockpicking_supplies" size 32 color "#E9DCEF" xalign 0.5

        hbox:
            xalign 0.5
            ypos 1110
            spacing 26
            textbutton _("Повернуть"):
                id "lockpicking_turn"
                style "inventory_action_button"
                text_style "inventory_action_button_text"
                text_size (45 if touch else 38)
                xysize (468, 112 if touch else 94)
                sensitive can_turn
                action Function(session.confirm)
            textbutton _("Прекратить взлом"):
                id "lockpicking_stop"
                style "inventory_action_button"
                text_style "inventory_action_button_text"
                text_size (45 if touch else 38)
                xysize (548, 112 if touch else 94)
                sensitive session.can_stop
                action Function(session.stop)

        text (_("Перетаскивай отмычку пальцем влево или вправо.") if touch else _("Перетаскивай отмычку или используй A/D и стрелки. Поворот — пробел или Enter.")):
            xalign 0.5
            ypos (1238 if touch else 1221)
            size (30 if touch else 29)
            color "#E9DCEF"
