init python:
    import math as wheel_math
    import functools as wheel_cache
    import pygame_sdl2 as wheel_pg

    def spell_polar(angle,radius):
        return round(radius*wheel_math.sin(angle)), -round(radius*wheel_math.cos(angle))

    @wheel_cache.lru_cache(maxsize=100)
    def spell_slice(count,n,lit):
        angle = 2*wheel_math.pi/count
        # A one-spell school uses the whole annulus.
        a,b = angle*(n-.5)+.012, angle*(n+.5)-.012
        pts = [spell_polar(t,r) for t,r in ((a,310),(b,310),(b,111),(a,111))]
        outer = int(b-a>wheel_math.pi)
        path = 'M %d %d A310 310 0 %d 1 %d %d L%d %d A111 111 0 %d 0 %d %d Z' % (
            *pts[0],outer,*pts[1],*pts[2],outer,*pts[3])
        svg = """<svg xmlns="http://www.w3.org/2000/svg" width="630" height="630" viewBox="-315 -315 630 630">
        <defs><radialGradient id="a"><stop stop-color="%s"/><stop offset="1" stop-color="#210f3c"/></radialGradient></defs>
        <path d="%s" fill="url(#a)" stroke="%s" stroke-width="4"/></svg>""" % (
            "#bc5bcb" if lit else "#533271",path,"#fff2af" if lit else "#d6a652")
        return im.Data(svg.encode("ascii"),"wheel.svg")

    def spell_arc_xy(f,side):
        angle = (f-.5)*2.25
        return 420+round(side*365*wheel_math.cos(angle)),420-round(365*wheel_math.sin(angle))

    class ChargeArc(renpy.Displayable):
        def __init__(self,battle,minimum,mp,limit,risk,total,**kwargs):
            super().__init__(**kwargs)
            self.battle, self.minimum, self.mp = battle,minimum,mp
            self.limit, self.risk, self.total = limit,risk,total

        def render(self,width,height,st,at):
            rv = renpy.Render(840,840)
            canvas = rv.canvas()
            for side in (-1,1):
                pts = [spell_arc_xy(k/100.,side) for k in range(101)]
                canvas.lines("#f6c672",False,pts,26)
                canvas.lines("#130e2c",False,pts,20)
                fraction = self.risk/100. if side<0 else self.mp/max(1,self.total)
                for k in range(100):
                    if side<0:
                        rgb = (min(255,74+4*k),min(232,366-3*k),92)
                        color = tuple(round(c*(1 if k<self.risk else .46)) for c in rgb)
                    elif self.total < self.minimum:
                        color = "#514363"
                    else:
                        color = "#70dcff" if k<100*fraction else "#364778"
                    canvas.line(color,pts[k],pts[k+1],14)
                if side>0 and self.total>=self.minimum>0:
                    x,y = spell_arc_xy(self.minimum/self.total,1)
                    tip = (x+round((x-420)*.058),y+round((y-420)*.058))
                    canvas.line("#fff5ce",(x,y),tip,5)
                if side>0 and self.total>=self.limit>0:
                    canvas.circle("#80ffad",spell_arc_xy(self.limit/self.total,1),11)
                xy = spell_arc_xy(min(1.,fraction),side)
                if side < 0:
                    # Passive indicator, with no draggable thumb.
                    canvas.line("#fff6cc",pts[max(0,self.risk-1)],xy,16)
                elif self.total>=self.minimum:
                    x,y = xy
                    for radius,color in ((48,"#18204f"),(44,"#ffdc94"),(40,"#096ab8"),(34,"#138fda")):
                        canvas.circle(color,xy,radius)
                    for direction in (-1,1):
                        canvas.lines("#ffffff",False,[(x-17,y+direction*7),
                            (x,y+direction*22),(x+17,y+direction*7)],6)
            return rv

        def event(self,ev,x,y,st):
            if self.total < self.minimum:
                return
            drag = getattr(self.battle,"mana_drag",False)
            if ev.type==wheel_pg.MOUSEBUTTONDOWN and ev.button==1:
                hx,hy = spell_arc_xy(self.mp/max(1,self.total),1)
                grabbed = wheel_math.hypot(x-hx,y-hy)<=68
                if not grabbed and (x<520 or not 314<=wheel_math.hypot(x-420,y-420)<=438):
                    return
                self.battle.mana_offset = y-hy if grabbed else 0
                self.battle.mana_drag = True
            elif drag and ev.type==wheel_pg.MOUSEBUTTONUP and ev.button==1:
                self.battle.mana_drag = False
            elif not (drag and ev.type==wheel_pg.MOUSEMOTION):
                return
            # Invert only the vertical component so a straight swipe spans the arc.
            vertical = (420-y+self.battle.mana_offset)/365.
            angle = wheel_math.asin(max(-1.,min(1.,vertical)))
            self.battle.charge_mp = max(self.minimum,min(self.total,round(self.total*(.5+angle/2.25))))
            renpy.restart_interaction()
            raise renpy.IgnoreEvent()

    def spell_prediction(battle,actor,target):
        kind = battle.support_kind("spell")
        if not target:
            return renpy.translate_string(_("Нет подходящей цели"))
        if kind:
            if kind in spell_buff_stats:
                amount,turns = spell_blessing(battle,actor,kind)
                preview = dict(target,blessings=dict(target.get("blessings",{})))
                preview["blessings"][kind] = (amount,turns)
                before,after = battle.stat(target,kind),battle.stat(preview,kind)
                label = "{} +{} ({} → {}) · ".format(support_title(actor["key"],kind),amount,before,after)
                label += renpy.translate_string(_("Ходов: {}")).format(turns)
                if kind=="spd":
                    label += renpy.translate_string(_(" · Интервал {} → {}")).format(
                        battle.gap(target),battle.gap(preview))
                return label
            amount = support_amount(battle,actor,kind)
            recipients = battle.targets("spell") if party_support(actor["key"],kind) else [target]
            if kind!="barrier":
                amount = sum(min(amount,u["max_hp"]-u["hp"]) for u in recipients)
            return "{} +{} · ×{}".format(support_title(actor["key"],kind),amount,len(recipients))
        forecast = squad_battle_forecast(battle,"spell",target)
        status,chance,turns = spell_affliction(battle,actor,target)
        label = combat_forecast_text(forecast) or ""
        if chance:
            label += " · {} {}% · ".format(renpy.translate_string(dungeon_effect_specs[status][0]).split(" · ")[0],chance)
            label += renpy.translate_string(_("Ходов: {}")).format(turns)
        return label

screen spell_wheel(battle,actor,target,back):
    $ schools = wheel_schools(actor,battle.support_filter)
    $ school = battle.school
    $ choices = schools.get(school,[]) if school else list(schools)
    $ cx = (1790 if battle.support_filter else 770) if school else 1280
    $ cy = 682
    $ picked = battle.target_mode=="spell" and school in schools
    $ legal = battle.targets("spell") if picked else []
    $ ready = picked and target in legal and battle.available("spell")
    button:
        xfill True
        yfill True
        background Solid("#10081d46")
        action back
    textbutton _("Назад") style "combat_command" xpos 2220 ypos 1180 xminimum 205 yminimum 96 action back
    if not picked:
        text (_("Выбери заклинание") if school else _("Выбери школу магии") if choices else _("Нет доступных школ")) xcenter cx ypos 248 size 40 color combat_gold outlines [(3,"#180e30",0,0)]
    if picked:
        # A tap on the read-only heat gauge must not dismiss the spell.
        button:
            pos (cx-420,cy-390)
            xysize (420,780)
            background None
            action NullAction()
    fixed:
        pos (cx-315,cy-315)
        xysize (630,630)
        for n,slot in enumerate(choices):
            $ element = school or slot
            $ selected = picked and battle.spell_index==slot
            $ label_name = arcana[element][2][slot] if school else arcana[element][0]
            $ price = spell_details(actor,school,slot)[0] if school else 0
            $ dx,dy = spell_polar(n*2*wheel_math.pi/len(choices),214)
            imagebutton:
                id ("spell_choice_"+str(slot) if school else "school_"+slot)
                idle spell_slice(len(choices),n,selected)
                hover spell_slice(len(choices),n,True)
                focus_mask True
                alt label_name
                action (Function(pick_spell,battle,slot) if school else SetField(battle,"school",slot))
            vbox:
                pos (315+dx,315+dy)
                anchor (.5,.5)
                xsize (146 if len(choices)>6 else 178)
                add ("images/ui/combat/"+element+".svg") xysize (48,48) xalign .5
                text label_name size 24 color combat_ink xalign .5 textalign .5
                if school:
                    text ("{} MP".format(price)) size 23 color ("#ff848c" if price>actor["mp"] else combat_gold) xalign .5
        if picked:
            use wheel_confirm(ready,Return(("spell",target["key"],False)) if ready else NullAction())
        else:
            imagebutton:
                align (.5,.5)
                idle Transform(radial_dir+"base.webp",xysize=(208,208))
                action back
            add (("images/ui/combat/"+school+".svg") if school else radial_dir+"arcane.webp") xysize (138,138) align (.5,.5)
    if picked:
        $ mp,power,limit,risk = charged_spell(battle,actor)
        $ total = actor["mp"]
        $ minimum = spell_details(actor,school,battle.spell_index)[0]
        $ regen = heat_recovery(actor,battle.turn_recovery(actor)[1]+battle_bonus(actor,"mp_regen"))
        add ChargeArc(battle,minimum,mp,limit,risk,total) pos (cx-420,cy-420)
        for sign,caption,value,tint in ((-1,_("Перегрев"),str(risk)+"%","#ff8a78" if risk else "#89efad"),(1,_("Расход MP"),"{}/{}".format(mp,total),"#8adfff")):
            frame:
                xcenter (cx+sign*534)
                ycenter cy
                xsize 228
                padding (10,18)
                background modal_surface("#200f36f5",combat_gold,"#694372")
                vbox:
                    xalign .5
                    text caption size 26 xalign .5 color combat_gold
                    text value size 39 color tint xalign .5
                    if sign>0 and total>=minimum:
                        text _("Тяни вверх или вниз") size 23 textalign .5 xalign .5 color "#c3edff"
        $ page = min(battle.spell_page,max(0,(len(legal)-1)//5))
        $ visible = legal[page*5:page*5+5]
        for n,u in enumerate(visible):
            $ delta = n-(len(visible)-1)/2.
            $ mark = u is target or party_support(actor["key"],battle.support_kind("spell"))
            button:
                id ("spell_target_"+u["key"])
                pos (cx+round(delta*166),205+round(11*delta*delta))
                anchor (.5,.5)
                xysize (150,168)
                padding (6,6)
                background modal_surface("#241537fa",combat_gold if mark else "#856ea3","#674878")
                hover_background modal_surface("#543768",combat_gold,"#674878")
                action Function(squad_select_on_field,battle,u["key"],True)
                vbox:
                    align (.5,.5)
                    add combat_portrait(u["side"],u["entity"]) xysize (108,108) fit "contain" xalign .5
                    bar value u["hp"] range max(1,u["max_hp"]) xysize (130,10) left_bar Solid("#82edba") right_bar Solid("#11091b")
                    text ("{}/{}".format(u["hp"],u["max_hp"])) size 23 xalign .5 color combat_ink
        if len(legal)>5:
            for step in (-1,1):
                textbutton ("‹" if step<0 else "›") style "combat_command" xcenter (cx+step*490) ycenter 240 action SetField(battle,"spell_page",(page+step)%((len(legal)+4)//5))
        hbox:
            xcenter cx
            ypos 1030
            spacing 12
            for caption,amount in ((_("Мин."),minimum),(_("Реген"),min(total,regen)),(_("Безопасно"),min(total,limit)),(_("Все MP"),total)):
                textbutton caption style "combat_command" xminimum 188 yminimum 80 sensitive (minimum<=amount<=total) action SetField(battle,"charge_mp",amount)
        frame:
            xcenter 1570
            ypos 1140
            xsize 1140
            padding (22,14)
            background modal_surface("#1f1034fa",combat_gold,"#684272")
            vbox:
                xalign .5
                spacing 4
                text (renpy.translate_string(_("{}  ·  {}  ·  Остаток {} MP")).format(renpy.translate_string(arcana[school][2][battle.spell_index]),target["name"] if target else "—",total-mp)) size 30 xalign .5 color combat_gold substitute False
                text (spell_prediction(battle,actor,target) if total>=minimum else renpy.translate_string(_("Не хватает {} MP")).format(minimum-total)) size 26 color combat_ink xalign .5
                text (renpy.translate_string(_("Безопасно до {} MP")).format(limit)+"  ·  "+(renpy.translate_string(_("Перегрев"))+" 100% · " if risk==100 else "")+heat_warning(mp,limit)) size 25 xalign .5 color ("#ffad85" if risk else "#90e4be")

translate english strings:
    old "Ходов: {}"
    new "Turns: {}"
    old " · Интервал {} → {}"
    new " · Interval {} → {}"
    old "−25% HP · оглушение · без регена MP ×2"
    new "−25% HP · stun · no MP regen ×2"
    old "−10% HP · шок на ход"
    new "−10% HP · shock for one turn"
    old "−50% регена MP ×2"
    new "−50% MP regen ×2"
    old "3 хода"
    new "3 turns"
    old "Выбери заклинание"
    new "Choose a spell"
    old "Нет доступных школ"
    new "No schools available"
    old "Расход MP"
    new "MP cost"
    old "Мин."
    new "Min."
    old "Реген"
    new "Regen"
    old "Безопасно"
    new "Safe"
    old "Все MP"
    new "All MP"
    old "{}  ·  {}  ·  Остаток {} MP"
    new "{}  ·  {}  ·  {} MP left"
    old "Не хватает {} MP"
    new "Need {} more MP"
    old "Безопасно до {} MP"
    new "Safe up to {} MP"
    old "Тяни вверх или вниз"
    new "Drag up or down"
