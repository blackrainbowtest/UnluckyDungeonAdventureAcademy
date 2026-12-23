define story_monitor_art = "images/ui/computer/monitor.webp"
define story_phone_frame_art = "images/ui/phone/frame.png"

screen story_television(channel):
    zorder -10
    add Solid("#141D2C")
    if renpy.loadable(story_monitor_art):
        add Transform(story_monitor_art, xysize=(2560, 1440)) id "story_tv_monitor"

    fixed:
        pos (290, 160)
        xysize (1980, 1120)
        $ broadcast = "images/tv/day01_{}.png".format(channel)
        if renpy.loadable(broadcast):
            add Transform(broadcast, xysize=(1980, 1120), fit="contain", align=(0.5, 0.5)) id "story_tv_frame"
        elif channel == "ad":
            add Solid("#35264F")
            text _("Магический компас"):
                xalign 0.5
                ypos 410
                size 98
                bold True
                color "#FFE6AC"
        else:
            add Solid("#253C57" if channel == "weather" else "#1C3451")
            add Transform(character_sprite_path("tv_presenter") or character_sprite("tv_presenter"),
                          xysize=(1040, 1040), fit="contain", xalign=0.5, yalign=1.0) id "story_tv_presenter"

screen story_phone_chat(contact, avatar, messages, replies=(), finished=False):
    modal True
    zorder 150
    if not replies:
        key "dismiss" action Return()

    add Solid("#080C18B8")
    fixed:
        align (0.5, 0.5)
        xysize (850, 1240)
        add Solid("#151928") id "story_phone"
        add Solid("#252C43") pos (16, 16) xysize (818, 116)

        if avatar and renpy.loadable(avatar):
            add Transform(avatar, xysize=(74, 74), fit="contain") pos (44, 38)
        text contact pos (143, 50) size 47 bold True color "#FFF1DB"

        viewport:
            pos (38, 155)
            xysize (774, 710 if replies else 916)
            mousewheel True
            draggable True
            yinitial 1.0
            vbox:
                xfill True
                spacing 17
                for outgoing, message in messages:
                    frame:
                        xalign (1.0 if outgoing else 0.0)
                        xmaximum 664
                        padding (21, 15)
                        background Solid("#41336A" if outgoing else "#303952")
                        text renpy.translate_string(message):
                            size 37
                            color "#FFF2DF"
                            substitute False

        if renpy.loadable(story_phone_frame_art):
            add Transform(story_phone_frame_art, xysize=(850, 1240))

        vbox:
            xpos 38
            ypos (891 if replies else 1100)
            xsize 774
            spacing 11
            if replies:
                for option, message in replies:
                    textbutton renpy.translate_string(message):
                        id ("story_phone_reply_" + option)
                        style "inventory_action_button"
                        background Solid("#28334D")
                        hover_background Solid("#4C3D75")
                        xfill True
                        yminimum 84
                        text_size 32
                        action Return(option)
            else:
                textbutton (_("Убрать телефон") if finished else _("Дальше")):
                    id "story_phone_next"
                    style "inventory_action_button"
                    background Solid("#41336A")
                    hover_background Solid("#564485")
                    xfill True
                    yminimum 84
                    text_size 36
                    action Return()
