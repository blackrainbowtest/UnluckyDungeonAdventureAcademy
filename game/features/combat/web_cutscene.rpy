default nyra_web_seen = False

init python:
    def nyra_new_web(battle):
        prior = battle.visual.get("before_pose", {}).get("nyra")
        hero = battle.units.get("nyra")
        return bool(prior and hero and hero["hp"] > 0
                    and "web" not in prior["effects"] and "web" in hero["effects"])

    # Shared motion for Nyra and the centre of the net, in half-resolution pixels.
    def silk_pull(st):
        import math
        def tug(start):
            t = max(0., st-start)
            return math.sin(10*t)*math.exp(-4*t)
        return 158*(tug(4.27)-tug(5.16))

    def silk_struggle(trans, st, at):
        dx = silk_pull(st)
        trans.xoffset = int(2*dx)
        trans.yoffset = -int(abs(dx)*.55)
        trans.rotate = dx*.095
        return 1./60

    class WebSilk(renpy.Displayable):
        def render(self, width, height, st, at):
            import math
            rv = renpy.Render(1280,720)
            if st < 1.65:
                renpy.redraw(self,1.65-st)
                return rv
            if 2.15 <= st < 4.1:
                renpy.redraw(self,4.1-st)
                return rv
            if st >= 6.4:
                return rv
            c = rv.canvas()
            flight = st < 2.15
            t = min(1.,(st-1.65)*2)
            x = 840-536*t if flight else 417+silk_pull(st)
            y = 445-100*math.sin(t*3.14) if flight else 370-abs(silk_pull(st))*.275
            radius = 20+335*t*t if flight else 900
            points = []
            for i in range(13):
                angle = math.pi*i/6 + (.6*t if flight else .21)
                a,b = math.cos(angle),math.sin(angle)
                pts = []
                for j in range(13):
                    u = j/12.
                    # The outer anchors remain fixed as the silk stretches.
                    sway = 0 if flight else (417-x)*u + 24*math.sin(18*st+i)*u*(1-u)
                    pts.append((int(x+radius*a*u+sway),int(y+(radius*b+370-y)*u if not flight else y+radius*b*u)))
                points.append(pts)
                if flight:
                    c.line("#e6fbffac",pts[0],(850,445+i*2),3)
                c.lines("#b6dfff65",False,pts if flight else pts[2:],4)
                c.lines("#ffffffdc",False,pts if flight else pts[2:],1)
            for j in ((3,6,9,12) if flight else (4,6,9)):
                for i in range(12):
                    a,b = points[i][j],points[i+1][j]
                    mid = (int(.45*(a[0]+b[0])+.1*x),int(.45*(a[1]+b[1])+.1*y))
                    c.lines("#e1edffcc",False,[a,mid,b],2)
                    c.circle("#f3fdff",a,3)
            renpy.redraw(self,1./30)
            return rv

transform silk_room:
    align (.5,.5)
    blur 4
    zoom 1.16
    linear 2.15 zoom 1.04
    zoom 1.28
    linear 1.95 zoom 1.2
    zoom 1.04
    linear 2.3 zoom 1.12
    zoom 1.3
    linear 2.6 zoom 1.2

transform silk_spider_entry:
    anchor (.5,.5)
    pos (3060,800)
    xzoom -1.
    parallel:
        easeout .85 xpos 1920
        ease .55 xpos 1990
        easeout .25 xpos 1720
        pause .5
        alpha 0.
    parallel:
        block:
            ease .11 ypos 748
            ease .11 ypos 800
            repeat 4
        ease .52 ypos 820
        easeout .25 ypos 735

transform silk_spider_cels(monster):
    enemy_combat_art(monster)
    pause 1.4
    enemy_combat_art(monster,"combat_attack")

transform silk_ready:
    anchor (.5,1.)
    pos (570,1350)
    pause .87
    alpha 0.

transform silk_surprise:
    pos (-1290,50)
    pause .87
    easeout .15 xpos -20
    linear .62 xpos 10
    easein .14 xpos -1290

transform silk_close(delay, length):
    anchor (.5,1.)
    pos (845,1480)
    alpha 0.
    pause delay
    alpha 1.
    zoom 1.14
    easeout .17 zoom 1.02 xoffset -58
    ease .15 xoffset 0
    linear (length-.32) zoom 1.09
    alpha 0.

transform silk_caught:
    anchor (.5,.5)
    pos (834,730)
    alpha 0.
    parallel:
        pause 4.1
        alpha 1.
        pause 2.3
        alpha 0.
    parallel:
        function silk_struggle

transform silk_line(delay, length):
    alpha 0.
    xoffset 65
    pause delay
    easeout .16 alpha 1. xoffset 0
    pause length
    linear .12 alpha 0.

screen nyra_web_panel(backdrop, momo_here, monster="silk_spider"):
    modal True
    zorder 350
    add Transform(game_art(backdrop), xysize=(2560,1440)) at silk_room
    add Solid("#0b102275")
    add Transform(silk_spider_cels(monster), xysize=(1410,1410), fit="contain") at silk_spider_entry
    add "images/characters/nyra/sprites/combat/nyra_combat.webp" xysize (1160,1160) at silk_ready
    add "images/characters/nyra/sprites/Comedy/nyra_shocked.webp" xysize (1280,1920) at silk_surprise
    add Transform("images/cg/web/reaction.webp", crop=(10,0,867,860), zoom=1.65) at silk_close(2.15,1.95)
    add "images/characters/nyra/sprites/combat/nyra_combat_webbed.webp" xysize (1330,1330) at silk_caught
    add WebSilk() zoom 2.
    add Transform("images/cg/web/reaction.webp", crop=(897,0,867,860), zoom=1.65) at silk_close(6.4,2.6)
    $ middle = _("Момо") if momo_here else _("Найра")
    $ reply = _("Не дёргайся! Он на движение идёт!") if momo_here else _("Ой. Он ещё и вилку достанет?")
    $ last = _("Тогда объясни ему, что я не завтрак!") if momo_here else _("Всё, восьмилапый. Обед отменяется.")
    for delay, length, speaker, line in ((2.24,1.55,_("Найра"),_("Фу! Липкая! И в ухо попала!")), (4.12,1.96,middle,reply), (6.45,2.22,_("Найра"),last)):
        frame:
            at silk_line(delay,length)
            pos (1540,820)
            xsize 952
            padding (67,60)
            background opaque_panel
            vbox:
                spacing 14
                text speaker size 44 color "#ffda87"
                text line size 52 color "#f6f4ff"
    add Solid("#e2f6ff") at silk_flash
    timer 1.4 action Play("status_fx", "audio/monsters/"+monster+"_attack.ogg", relative_volume=.6)
    timer 2.1 action Play("status_fx", "audio/cues/web.ogg", relative_volume=.65)
    timer 4.27 action Play("status_fx", "audio/cues/web2.ogg", relative_volume=.42)
    timer 5.16 action Play("status_fx", "audio/cues/web.ogg", relative_volume=.32)
    timer 9.0 action Return()
    key ["dismiss","game_menu"] action Return()

transform silk_flash:
    alpha 0.
    pause 2.1
    linear .05 alpha .97
    linear .23 alpha 0.
    pause 3.97
    linear .05 alpha .56
    linear .13 alpha 0.

label nyra_web_first(battle):
    $ nyra_web_seen = True
    $ silk_source = battle.units.get(battle.visual.get("actor"), {}).get("entity")
    if not renpy.is_skipping():
        call screen nyra_web_panel(battle.background_file or squad_battle_backgrounds.get(battle.background_kind), any(u["key"] == "momo" for u in battle.living("ally")), silk_source if silk_source in ("forest_queen", "silk_spider") else "silk_spider")
    call combat_reaction(battle, silk_source if silk_source in ("forest_queen", "silk_spider") else "silk_spider") from web_first_response
    return
