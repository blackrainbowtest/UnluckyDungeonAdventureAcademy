transform c7_reveal:
    alpha 0.0
    yoffset 24
    ease 0.65 alpha 1.0 yoffset 0

transform c7_mote(delay):
    alpha 0.0
    pause delay
    parallel:
        linear 2.1 yoffset -145 xoffset 32
    parallel:
        linear 0.6 alpha 0.8
        linear 1.5 alpha 0.0

screen c7_title(heading):
    add Solid("#090916dc")
    for i in range(17):
        add Solid("#ffe1a1", xysize=(5, 5)) xpos (350 + i * 113) ypos (530 + i * 137 % 540) at c7_mote(i * .085)
    vbox:
        align (.5, .5)
        spacing 26
        at c7_reveal
        text heading size 68 color "#e7be77" xalign .5
        hbox:
            xalign .5
            spacing 24
            add Solid("#bd9155", xysize=(325, 3)) yalign .5
            add Solid("#fff1b9", xysize=(22, 22)) rotate 45
            add Solid("#bd9155", xysize=(325, 3)) yalign .5
        text _("Последний рейс") size 122 color "#fff4d7" xalign .5

# A normal pause accepts dismiss (touch, click, Space, Enter) and native skip.
# The transient screen expires at the end of the interaction, including load.
label chapter1_intro:
    $ bus_title_chime()
    if not renpy.is_skipping():
        $ renpy.show_screen("c7_title", _("Глава I"), _transient=True)
        $ renpy.pause(3.5)
    $ bus_title_end()
    return
