define treasure_art = "images/ui/treasure/"

init python:
    def prize_icon(key):
        return treasure_art+"coin.svg" if key=="gold" else equipment_icon(key)

    def prize_name(key):
        return _("Золото") if key=="gold" else forge_item_name(key)

    def prize_layout(items):
        n = len(items)
        cols = min(7,max(1,n))
        rows = (n+cols-1)//cols
        pitch = 232 if rows==1 else min(208,650//max(1,rows))
        result = []
        for i,(key,amount) in enumerate(items.items()):
            row,col = divmod(i,cols)
            width = min(cols,n-row*cols)
            result.append((key,amount,1280+(2*col-width+1)*pitch//2,(657 if rows==1 else 692)+(2*row-rows+1)*pitch//2,min(194,pitch-14)))
        return result

transform treasure_pulse(delay):
    anchor (.5,.5)
    pause delay
    easeout .08 xzoom 1.21 yzoom .82 xoffset -7
    easeout .09 xzoom .91 yzoom 1.19 xoffset 6
    ease .07 xzoom 1.06 yzoom .96 xoffset -3
    ease .08 xzoom 1. yzoom 1. xoffset 0

transform treasure_drop(x,y,side,delay):
    anchor (.5,.5)
    pos (x,y-164)
    subpixel True
    alpha 0.
    pause delay
    alpha 1.
    parallel:
        linear .38 xpos (x+side)
    parallel:
        easeout .09 ypos (y-206)
        easein .14 ypos (y-25)
        easeout .075 ypos (y-82)
        easein .075 ypos (y-25)
    parallel:
        easein .37 xpos 1280
    parallel:
        easein .37 ypos 106 zoom .29
    linear .035 alpha 0.

screen room_small_chest(delay):
    fixed:
        pos (1280,106)
        xysize (144,118)
        at treasure_pulse(delay)
        add treasure_art+"lid.svg" xysize (144,53)
        add treasure_art+"base.svg" ypos 50 xysize (144,67)
        add treasure_art+"lock.svg" pos (55,28) xysize (33,42)

screen room_fall(drops):
    zorder 152
    modal True
    key "game_menu" action NullAction()
    for i,(key,x,y) in enumerate(drops):
        add Transform(prize_icon(key),xysize=(104,104),fit="contain") at treasure_drop(x,y,(-1 if i%2 else 1)*(65+28*(i%3)),min(i,8)*.025)
    use room_small_chest(.75)
    timer 1.08 action Return()

transform treasure_windup:
    anchor (.5,1.)
    pos (1280,938)
    subpixel True
    zoom .48
    easeout .16 zoom 1.04
    ease .07 zoom 1.
    parallel:
        block:
            linear .027 xoffset -9
            linear .027 xoffset 9
            repeat 5
        xoffset 0
    parallel:
        easein .27 xzoom 1.13 yzoom .76
    easeout .085 xzoom .92 yzoom 1.13 yoffset -41
    easein .105 xzoom 1.08 yzoom .93 yoffset 0
    ease .12 xzoom 1. yzoom 1.

transform treasure_hinge:
    anchor (.5,1.)
    pos (240,174)
    pause .49
    easein .10 yzoom .045 xzoom .89 yoffset -26
    alpha 0.

transform treasure_inner:
    anchor (.5,1.)
    pos (240,181)
    alpha 0.
    yzoom .045
    pause .58
    alpha 1.
    easeout .145 yzoom 1.18 xzoom 1.04
    easein .09 yzoom .87 xzoom .97
    easeout .075 yzoom 1.04 xzoom 1.
    ease .105 yzoom 1.

transform treasure_latch:
    anchor (.5,.5)
    pos (240,158)
    pause .48
    parallel:
        linear .65 xpos 670 rotate 495
    parallel:
        easeout .22 ypos -185
        easein .43 ypos 465 zoom .48 alpha 0.

transform treasure_flash:
    anchor (.5,.5)
    alpha 0.
    zoom .12
    pause .52
    easeout .13 alpha 1. zoom 1.23
    ease .37 zoom .97 alpha .78
    ease .68 zoom .6 alpha .35

transform treasure_rays:
    anchor (.5,.5)
    alpha 0.
    pause .52
    parallel:
        linear 1.25 rotate 42
    parallel:
        easeout .19 zoom 1.56 alpha 1.
        linear 1.06 zoom 1.16 alpha 0.

transform treasure_spark(dx,dy,delay,scale):
    anchor (.5,.5)
    pos (1280,700)
    alpha 0.
    pause delay
    alpha 1.
    zoom scale
    easeout .48 xoffset dx yoffset dy rotate 115
    easein .57 yoffset (dy+190) rotate 225 zoom .03 alpha 0.

transform treasure_scatter(dx,high,ground,wait,spin):
    anchor (.5,.5)
    pos (1280,689)
    alpha 0.
    subpixel True
    pause wait
    alpha 1.
    parallel:
        easeout .87 xoffset dx rotate spin
    parallel:
        easeout .235 ypos high
        easein .30 ypos ground
        easeout .10 ypos (ground-94)
        easein .10 ypos ground
        easeout .062 ypos (ground-34)
        easein .062 ypos ground

screen treasure_burst(items):
    modal True
    zorder 204
    key "game_menu" action NullAction()
    add Solid("#100a20f6")
    add treasure_art+"rays.svg" pos (1280,699) at treasure_rays
    fixed:
        xysize (480,394)
        at treasure_windup
        add treasure_art+"inside.svg" at treasure_inner
        add treasure_art+"lid.svg" at treasure_hinge
        add treasure_art+"base.svg" ypos 170
        add treasure_art+"lock.svg" at treasure_latch
    add Transform(treasure_art+"glow.svg",xysize=(1100,850)) pos (1280,690) at treasure_flash
    for i in range(38):
        $ angle = i*2.39996
        $ radius = 250+(i*173)%590
        add treasure_art+"star.svg" at treasure_spark(int(math.cos(angle)*radius),int(math.sin(angle)*radius*.65)-124,.54+(i%9)*.021,.22+(i%5)*.12)
    for i in range(19):
        $ trinket = "gem.svg" if i%5==1 else "coin.svg"
        $ side = 48+(i*13)%35
        add Transform(treasure_art+trinket,xysize=(side,side),fit="contain") at treasure_scatter((i-9)*97,210+(i*83)%350,941+(i*59)%177,.56+(i%7)*.038,360 if i%2 else -360)
    for i,key in enumerate(items):
        $ dx = int((i-(len(items)-1)*.5)*min(155,1750/max(1,len(items))))
        add Transform(prize_icon(key),xysize=(128,128),fit="contain") at treasure_scatter(dx,166+(i*113)%255,1100+(i%2)*73,.60+(i%5)*.046,0)
    timer 1.83 action Return()

transform treasure_magnet(x,y,bx,by,delay):
    anchor (.5,.5)
    pos (x,y)
    subpixel True
    pause delay
    easeout .09 xoffset 24 zoom 1.08
    parallel:
        easein .49 xpos bx xoffset 0 zoom .23
    parallel:
        easeout .23 ypos (min(y,by)-135)
        easein .26 ypos by
    linear .04 alpha 0.

screen treasure_summary(items):
    modal True
    zorder 205
    default focus_item = None
    key "game_menu" action NullAction()
    key "dismiss" action Return(True)
    button:
        xfill True
        yfill True
        background Solid("#10091ed9")
        action NullAction()
    frame:
        background opaque_panel
        xysize (max(1000,min(7,len(items))*232+150), 760 if len(items)<=7 else (922 if len(items)<=14 else 1140))
        align (.5,.5)
        padding (0,0)
        text _("Добыча") xalign .5 ypos 51 size 59 color "#ffe4a0" bold True
        text _("Одинаковые предметы объединены") xalign .5 ypos 134 size 28 color "#dbcaec"
        if focus_item and len(items)>7:
            text prize_name(focus_item) xalign .5 ypos (726 if len(items)<=14 else 939) size 32 color "#ffdf9a"
        textbutton _("Забрать всё") id "room_claim" style "modal_primary_button" xalign .5 yalign .94 xminimum 425 text_xalign .5 action Return(True)
    for key,amount,x,y,size in prize_layout(items):
        if len(items)<=7:
            text prize_name(key) xcenter x ypos (y+109) xsize 221 text_align .5 size 26 color "#ffe4b8"
        button:
            xcenter x
            ycenter y
            xysize (size,size)
            padding (0,0)
            background Solid("#513953")
            hover_background Solid("#e8b567")
            action (Show("item_inspection",key=key) if key in item_database else SetScreenVariable("focus_item",key))
            hovered SetScreenVariable("focus_item",key)
            alt prize_name(key)
            fixed:
                add Solid("#251c35") align (.5,.5) xysize (size-6,size-6)
                add Transform(prize_icon(key),xysize=(size-26,size-26),fit="contain") align (.5,.42)
                text str(amount) align (.94,.97) size 36 bold True color "#fff0be" outlines [(4,"#170e23",0,0)]

screen treasure_collect(items,received):
    modal True
    zorder 206
    key "game_menu" action NullAction()
    $ bx,by = (256,352) if renpy.variant("touch") else (244,348)
    add Solid("#10091edc")
    for i,(key,amount,x,y,size) in enumerate(prize_layout(items)):
        if received.get(key):
            add Transform(prize_icon(key),xysize=(size-26,size-26),fit="contain") at treasure_magnet(x,y,bx,by,min(i,8)*.032)
    fixed:
        pos (bx,by)
        xysize (144,144)
        at treasure_pulse(.58)
        add Transform("images/ui/hud/hud_button_idle.webp",xysize=(144,144))
        add Transform("images/ui/hud/hud_icon_inventory.webp",xysize=(106,106),fit="contain") align (.5,.5)
    timer 1. action Return()

label room_open(items):
    if items:
        window hide None
        play sound "audio/sfx/treasure_burst.wav"
        call screen treasure_burst(items)
        $ best_drop_rank = max((power_rank(item) for item in items if item in item_database), default=0)
        $ action_cue(power_ranks[best_drop_rank], "item_fx")
        call screen treasure_summary(items)
    return

label room_absorb(items,received,kind):
    if received:
        play sound "audio/sfx/treasure_collect.wav"
        call screen treasure_collect(items,received)
    if received!=items:
        if kind=="chest":
            $ renpy.notify(_("Не всё поместилось. Остаток ждёт в сундуке."))
        elif kind=="web":
            $ renpy.notify(_("Остаток добычи ждёт у входа в логово."))
        elif kind in ("training","cave"):
            $ renpy.notify(_("Остаток добычи ждёт у инструктора."))
        else:
            $ renpy.notify(_("Остаток добычи ждёт в гильдии."))
    return
