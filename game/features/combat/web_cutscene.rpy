default nyra_web_seen = False

init python:
    def nyra_new_web(battle):
        prior = battle.visual.get("before_pose", {}).get("nyra")
        hero = battle.units.get("nyra")
        return bool(prior and hero and hero["hp"] > 0
                    and "web" not in prior["effects"] and "web" in hero["effects"])

    class WebSilk(renpy.Displayable):
        def render(self, width, height, st, at):
            import math
            rv = renpy.Render(1280,720)
            c = rv.canvas()
            # Front strands converge on the raised glove, then tug to the right.
            t = min(1., st / .28)
            pull = min(1., max(0., (st-3.4)/.22))
            x = 1350 - 700*t + 85*pull
            y = 135 + 265*t - 43*pull
            for i, (a,b) in enumerate(((1320,-30),(1320,125),(1320,600),(930,765),(390,770),(-40,660))):
                sag = 42 + 32*math.sin(3*st+i) + 65*math.exp(-4*st)*math.sin(32*st)
                sag += 38*math.sin(21*(st-3.4))*math.exp(-3*max(0,st-3.4))*pull
                pts = []
                for j in range(21):
                    u = j/20.
                    pts.append((int(x+(a-x)*u),int(y+(b-y)*u+sag*4*u*(1-u))))
                c.lines("#b6dfff65",False,pts,3)
                c.lines("#ffffffdc",False,pts,1)
                c.circle("#f3fdff",pts[int((st*8+i*4)%20)],2)
            renpy.redraw(self,1./30)
            return rv

transform silk_room:
    align (.5,.5)
    blur 6
    zoom 1.18
    linear 6.2 zoom 1.04

transform silk_pose:
    anchor (.5,1.)
    pos (.33,1.03)
    zoom 1.12
    easeout .24 xoffset -105 zoom 1.01
    ease .16 xoffset 10
    ease 3.0 xoffset -22 zoom 1.06
    easeout .16 xoffset 54 zoom 1.13
    ease .17 xoffset 0
    linear 2.47 zoom 1.18

transform silk_cels:
    Transform("images/cg/web/reaction.webp", crop=(10,0,867,860))
    pause 3.4
    Transform("images/cg/web/reaction.webp", crop=(897,0,867,860))

transform silk_line(delay, length):
    alpha 0.
    xoffset 65
    pause delay
    easeout .16 alpha 1. xoffset 0
    pause length
    linear .12 alpha 0.

screen nyra_web_panel(backdrop, momo_here):
    modal True
    zorder 350
    add Transform(game_art(backdrop), xysize=(2560,1440)) at silk_room
    add Solid("#0b102291")
    add Transform(silk_cels, xysize=(1452,1440)) at silk_pose
    add WebSilk() zoom 2.
    $ middle = _("Момо") if momo_here else _("Найра")
    $ reply = _("Не дёргайся! Он на движение идёт!") if momo_here else _("Ой. Он ещё и вилку достанет?")
    $ last = _("Тогда объясни ему, что я не завтрак!") if momo_here else _("Всё, восьмилапый. Обед отменяется.")
    for delay, length, speaker, line in ((.15,1.18,_("Найра"),_("Фу! Липкая! И в ухо попала!")), (1.66,1.44,middle,reply), (3.46,2.36,_("Найра"),last)):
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
    timer 3.4 action Play("status_fx", "audio/cues/web2.ogg", relative_volume=.38)
    timer 6.2 action Return()
    key ["dismiss","game_menu"] action Return()

transform silk_flash:
    alpha .78
    linear .23 alpha 0.
    pause 3.12
    linear .05 alpha .56
    linear .13 alpha 0.

label nyra_web_first(battle):
    $ nyra_web_seen = True
    if not renpy.is_skipping():
        call screen nyra_web_panel(battle.background_file or squad_battle_backgrounds.get(battle.background_kind), any(u["key"] == "momo" for u in battle.living("ally")))
    return
