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

screen c7_title(heading, finished=False):
    add Solid("#090916dc")
    for i in range(17):
        add Solid("#ffe1a1", xysize=(5, 5)) xpos (350 + i * 113) ypos (530 + i * 137 % 540) at c7_mote(i * .085)
    vbox:
        align (.5, .30 if finished else .5)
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

# A single touch, click, Space or Enter still dismisses the card.
# The transient screen expires at the end of the interaction, including load.
label chapter1_intro:
    $ normal_scene_speed()
    $ bus_title_chime()
    $ renpy.show_screen("c7_title", _("Глава I"), _transient=True)
    $ renpy.pause(3.5)
    $ bus_title_end()
    return

transform c7_camera:
    align (.5, .5)
    zoom 1.01
    ease 4.0 zoom 1.065

transform c7_drift(distance):
    xoffset distance
    ease 4.0 xoffset 0

transform c7_frame:
    alpha 0.0
    linear .3 alpha 1.0
    pause 3.4
    linear .3 alpha 0.0

transform c7_arrival_gaze:
    parallel:
        xoffset -55
        ease 2.7 xoffset 0
    parallel:
        alpha 1.0
        pause 2.1
        ease .6 alpha 0.0

define c7_layers = {"d06_ambush": "ritual_tree"}

screen c7_picture(shot):
    fixed:
        at c7_frame
        $ root = "images/cg/chapter1/"
        if shot == "d01_arrival":
            add "images/locations/academy_main_square_day.webp" xysize (2560,1440) at c7_camera
            add "images/characters/nyra/sprites/Special/nyra_looking_up.webp" xysize (840,1260) align (.08,1.0) at c7_arrival_gaze
            add "images/cg/chapter1/layers/d01_front.webp" xysize (2712,904) align (.5,0.0) at c7_drift(72)
        elif shot in c7_layers:
            $ prefix = root + "layers/" + shot[:3]
            add ("images/locations/" + c7_layers[shot] + ".webp") xysize (2560,1440) at c7_camera
            add (prefix + "_nyra.webp") xysize (1570,1390) fit "contain" align (.04,1.0) at c7_drift(-55)
            add (prefix + "_front.webp") xysize (2712,904) xalign .5 yalign 1.0 at c7_drift(72)
            add (root + shot + ".webp") at c7_cut
        else:
            add (root + shot + ".webp") at c7_camera
        if shot == "d13_eve":
            $ guests = [who for who in squad_members if who in squad_roles]
            for i, who in enumerate(guests):
                add squad_sprite(who) xysize (660,990) fit "contain" xcenter (1920 + int((i-(len(guests)-1) / 2.0)*300)) yalign 1.0 at c7_drift(48)

transform c7_cut:
    alpha 0.0
    pause 2.1
    ease .6 alpha 1.0

label chapter1_cg(shot):
    $ normal_scene_speed()
    if shot == "d14_flight" and bus_flags.get("ending") != "flight":
        return
    if shot == "d01_arrival" or renpy.loadable("images/cg/chapter1/" + shot + ".webp"):
        $ campus_album.setdefault(shot,calendar_elapsed_days()+1)
        $ renpy.show_screen("c7_picture", shot, _transient=True)
        $ renpy.pause(4.0)
    return

screen c7_summary():
    modal True
    use c7_title(_("Глава I завершена"), True)
    $ claimed = sum(1 for runs in quest_runs.values() for run in runs if run["state"] == "claimed")
    hbox:
        xalign .5
        ypos 760
        spacing 64
        for caption, value in ((_("Дней прошло"), calendar_elapsed_days()), (_("Побеждено монстров"), total_monster_victories()), (_("Заданий сдано"), claimed)):
            vbox:
                xsize 620
                spacing 16
                text str(value) size 86 color "#ffe2a1" xalign .5
                text caption size 48 color "#fff4d7" xalign .5 text_align .5
    textbutton _("Продолжить"):
        align (.5, .88)
        xysize (700, 150)
        background Solid("#68492b")
        hover_background Solid("#906639")
        text_color "#fff4d7"
        text_size 58
        text_align (.5, .5)
        action Return()
    key "dismiss" action Return()

label chapter1_outro:
    $ normal_scene_speed()
    call screen c7_summary()
    return
