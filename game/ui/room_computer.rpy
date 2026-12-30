define computer_monitor_art = "images/ui/computer/monitor.webp"

screen computer_monitor():
    add "gui/overlay/confirm.png"
    add Transform(computer_monitor_art, xysize=(2560, 1440))

    fixed:
        align (0.5, 0.5)
        xysize (1980, 1120)
        transclude


default tester_enabled = False
default pc_claimed = set()
define pc_gifts = {"UDAA_GOLD500": 500, "UDAA_WELCOME": 100}

init python:
    def pc_redeem(raw):
        global tester_enabled
        code = raw.strip().upper()
        if code == "UDAA_TESTER" and renpy.has_screen("academy_cheat_menu"):
            tester_enabled = True
            return _("Чит-меню включено. Нажмите Home или кнопку на экране.")
        if code not in pc_gifts:
            return _("Код не найден. Проверьте написание.")
        if code in pc_claimed:
            return _("Этот подарок уже получен.")
        amount = pc_gifts[code]
        inventory_gain_gold(amount)
        pc_claimed.add(code)
        return renpy.translate_string(_("Получено золота: +{}")).format(amount)

    def pc_submit():
        message = pc_redeem(renpy.get_screen_variable("command"))
        renpy.set_screen_variable("feedback", message)
        renpy.set_screen_variable("command", "")

screen nyra_computer_desktop():
    modal True
    zorder 149
    default page = "desktop"
    default command = ""
    default feedback = ""
    default flight = None
    default last_score = None
    on "show" action Function(computer_start)
    on "hide" action Stop("pc_fan", fadeout=.4)
    $ leave_page = Hide("nyra_computer_desktop") if page == "desktop" else [SetScreenVariable("page","desktop"),SetScreenVariable("flight",None),SetScreenVariable("command",""),SetScreenVariable("feedback",""),SetScreenVariable("last_score",None)]
    use computer_monitor:
        add Solid("#111934")
        add Solid("#273458") pos (0,121) xysize (1980,3)
        text ("NYRA  /  " + renpy.translate_string({"desktop":_("Компьютер Найры"),"terminal":_("Терминал"),"flight":_("Звёздный патруль")}[page])):
            pos (50,36)
            size 43
            bold True
            color "#D5EAFF"
        textbutton (_("Закрыть компьютер") if page=="desktop" else _("На рабочий стол")):
            id "computer_back"
            align (1.,0.)
            offset (-42,20)
            style "encyclopedia_control"
            action leave_page
        if page == "desktop":
            hbox:
                align (.5,.52)
                spacing 42
                for app, icon, label_text, accent in (("game","flight",_("Звёздный патруль"),"#73E4FF"),("encyclopedia","monsters",_("Монстропедия"),"#FFCD79"),("terminal","terminal",_("Терминал"),"#78EDC4")):
                    button:
                        id ("computer_"+app)
                        xysize (512,440)
                        background modal_surface("#1C294A","#435679","#314365")
                        hover_background modal_surface("#293D60",accent,"#415677")
                        action (Show("monster_encyclopedia") if app=="encyclopedia" else SetScreenVariable("page",icon))
                        vbox:
                            align (.5,.5)
                            spacing 42
                            add ("images/ui/computer/"+icon+".svg") xysize (184,184) xalign .5
                            text label_text xalign .5 size 39 bold True color accent
        elif page == "terminal":
            $ prompt = ScreenVariableInputValue("command", default=False)
            frame:
                align (.5,.54)
                xysize (1720,760)
                padding (70,76)
                background modal_surface("#091723","#397D80","#22505C")
                vbox:
                    spacing 44
                    text "NYRA OS   /   TERMINAL   01" size 33 color "#74E5C5"
                    text _("Нажмите на строку и введите код.") size 42 color "#E5F5FF"
                    hbox:
                        spacing 26
                        button:
                            id "terminal_prompt"
                            background Solid("#172F41")
                            xysize (1190,112)
                            padding (26,18)
                            action prompt.Enable()
                            hbox:
                                yalign .5
                                spacing 20
                                text ">" size 48 color "#74E5C5"
                                input value prompt length 32 allow "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ_0123456789-" size 44 color "#F1FBFF" pixel_width 1070
                        textbutton _("Применить") id "terminal_submit" style "modal_primary_button" xysize (350,112) sensitive bool(command.strip()) action Function(pc_submit)
                    text feedback size 36 color "#95F3C9" substitute False
                    if tester_enabled and renpy.has_screen("academy_cheat_menu"):
                        textbutton _("Чит-меню") style "modal_action_button" action Show("academy_cheat_menu")
            key "K_RETURN" action Function(pc_submit)
            key "K_KP_ENTER" action Function(pc_submit)
        else:
            use sky_patrol(flight, last_score, leave_page)
    key "game_menu" action leave_page
