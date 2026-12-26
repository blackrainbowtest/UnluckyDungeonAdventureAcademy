init python:
    import pygame_sdl2 as pygame
    from time import monotonic as craft_clock

    def craft_sprite(rv,name,x,y,st,at,size=None):
        art = Image(forge_art+name+".webp")
        if size:
            art = Transform(art,xysize=size)
        rv.blit(renpy.render(art,1580,780,st,at),(int(x),int(y)))

    class CraftGesture(renpy.Displayable):
        def __init__(self,job):
            super(CraftGesture,self).__init__()
            d = job.plan["difficulty"]
            self.sew = job.item_id in sewing_recipes
            self.width = max(7,12-d*2)
            self.cooling = 4+2*d
            self.heat = 20.
            self.elapsed = self.good = self.penalty = 0.
            self.last = None
            self.stroke = -1
            self.armed = self.dragging = self.paused = False
            self.errors = self.index = 0
            self.radius = max(64,90-int(7*d))
            self.accuracy = 0.
            self.pointer = None
            self.points = []
            if self.sew:
                count = min(24,max(6,round(6*d)))
                self.grace = max(1.15, 2.15-.25*d)
                rows = math.ceil(count/8)
                columns = math.ceil(count/rows)
                reverse = renpy.random.choice((True,False))
                for i in range(count):
                    row,col = divmod(i,columns)
                    x = (col-(columns-1)/2)*184
                    y = (row-(rows-1)/2)*238
                    y += (-1 if col%2 else 1)*renpy.random.randint(34,57)
                    self.points.append((790+(-x if bool(row%2)^reverse else x)+renpy.random.randint(-13,13),390+y))

        def point(self,i):
            return self.points[i]

        def stitch_delay(self):
            return min(1.,max(0.,(self.elapsed-self.grace)/2.))

        def render(self,w,h,st,at):
            rv = renpy.Render(1580,780)
            craft_sprite(rv,"seam_board" if self.sew else "hearth",0,0,st,at)
            canvas = rv.canvas()
            if self.sew:
                for i in range(self.index):
                    if i:
                        canvas.line("#21152A",self.point(i-1),self.point(i),13)
                        canvas.line("#A67E99" if i%2==0 else "#FFE1A6",self.point(i-1),self.point(i),7)
                    canvas.circle("#FFD897",self.point(i),10)
                if self.index >= len(self.points):
                    return rv
                tx,ty = self.point(self.index)
                px,py = self.pointer or (self.point(self.index-1) if self.index else (tx,ty))
                px,py = max(0,min(1579,px)), max(0,min(779,py))
                nx,ny = max(5,px-165),max(0,min(742,py-19))
                if self.index:
                    canvas.line("#ffda92",self.point(self.index-1),(nx+12,ny+19),5)
                t = self.stitch_delay()
                color = "#%02x%02x%02x" % (min(255,90+int(t*330)),235-int(160*max(0,2*t-1)),166-int(80*t))
                target = self.point(self.index)
                canvas.circle(color,target,self.radius,7)
                canvas.circle(color,target,17)
                canvas.circle("#27172F",target,8)
                craft_sprite(rv,"seam_needle",nx,ny,st,at)
            else:
                pulse = max(0.,1.-(self.elapsed-self.stroke)/.38)
                flame = round(65+3.6*self.heat+60*pulse+9*math.sin(self.elapsed*17))
                if self.heat>0:
                    craft_sprite(rv,"coals_flame",251,575-flame,st,at,(448,flame))
                craft_sprite(rv,"embers",266,522,st,at)
                height = round(346+125*self.armed-165*pulse)
                craft_sprite(rv,"bellows",740,485-height*.53,st,at,(710,height))
                if pulse:
                    craft_sprite(rv,"hit_sparks",344,258+int(90*pulse),st,at,(290,260))
                # Match the existing activation bands y<240 and y>530.
                overlay = renpy.Render(1580,780)
                c = overlay.canvas()
                h = int(self.heat*6.2)
                if h:
                    c.rect("#ff7238",(127,700-h,52,h))
                    c.rect("#ffdd87",(136,700-h,10,h))
                c.rect("#80ffbd",(101,700-round((65+self.width)*6.2),104,round(12.4*self.width)),8)
                for y in (150,620):
                    active = self.armed==(y==620)
                    color = "#ffdd94" if active else "#967690"
                    c.circle("#2d192f",(1150,y),65)
                    c.circle(color,(1150,y),65,5)
                    sign = 1 if y==620 else -1
                    c.polygon(color,[(1114,y-18*sign),(1150,y+22*sign),(1186,y-18*sign)],7)
                if self.pointer:
                    c.circle("#ffefbb",self.pointer,34,5)
                rv.blit(overlay,(0,0))
            return rv

        def pause(self):
            self.paused = not self.paused
            self.last = self.pointer = None
            self.dragging = self.armed = False

        def tick(self):
            now = craft_clock()
            dt = 0 if self.last is None else now-self.last
            self.last = now
            if self.paused or dt<0 or dt>.5 or not pygame.key.get_focused():
                return
            if self.sew:
                if self.index:
                    self.elapsed += dt
                    renpy.redraw(self,0)
                return
            self.elapsed += dt
            self.heat = max(0,self.heat-self.cooling*dt)
            if self.elapsed>3:
                if abs(self.heat-65)<=self.width:
                    self.good += dt
                if self.heat>90 or self.heat<=0:
                    self.penalty += dt*4
            renpy.redraw(self,0)
            if self.elapsed>=15:
                return craft_stage(100*self.good/12-self.penalty,True,self.errors,"time")

        def pump(self,up):
            if self.paused or self.sew:
                return
            if up:
                self.armed = True
            elif self.armed and self.elapsed-self.stroke>=.28:
                self.armed = False
                forge_fx("air")
                self.stroke = self.elapsed
                self.heat = min(100,self.heat+10)
                self.errors += int(self.heat>90)
            renpy.redraw(self,0)

        def stitch(self,x,y,down):
            tx,ty = self.point(self.index)
            if math.hypot(tx-x,ty-y)>self.radius:
                if down:
                    self.errors += 1
                return
            forge_fx("thread")
            self.accuracy += 1-self.stitch_delay()
            self.elapsed = 0.
            self.last = craft_clock()
            self.index += 1
            if self.index==len(self.points):
                return craft_stage(60+40*self.accuracy/self.index-3*self.errors,True,self.errors)

        def event(self,ev,x,y,st):
            if self.paused:
                return
            if self.sew and ev.type==pygame.KEYDOWN and ev.key in (pygame.K_SPACE,pygame.K_RETURN):
                result = self.stitch(*self.point(self.index),True)
                renpy.restart_interaction()
                renpy.redraw(self,0)
                if result:
                    return result
                raise renpy.IgnoreEvent()
            down = ev.type==pygame.MOUSEBUTTONDOWN and ev.button==1
            up = ev.type==pygame.MOUSEBUTTONUP and ev.button==1
            if down and 0<=x<1580 and 0<=y<780:
                self.dragging = True
            if not self.dragging or ev.type not in (pygame.MOUSEMOTION,pygame.MOUSEBUTTONDOWN,pygame.MOUSEBUTTONUP):
                return
            if up:
                self.dragging = False
                self.pointer = None
            else:
                if self.sew:
                    before = (self.index,self.errors)
                    result = self.stitch(x,y,down)
                    if before != (self.index,self.errors):
                        renpy.restart_interaction()
                    if result:
                        return result
                elif y<240 or y>530:
                    self.pump(y<240)
                self.pointer = (int(x),int(y))
            renpy.redraw(self,0)
            raise renpy.IgnoreEvent()

screen craft_gesture(job):
    modal True
    zorder 180
    default gesture = CraftGesture(job)
    key "game_menu" action Function(gesture.pause)
    key "K_UP" action Function(gesture.pump,True)
    key "K_DOWN" action Function(gesture.pump,False)
    timer .045 repeat True action Function(gesture.tick, _update_screens=not gesture.sew)
    use nyra_player_panel(_("Шитьё") if gesture.sew else _("Нагрев"),_("Отмена"),Return(False),(2100,1300)):
        vbox:
            pos (260,165)
            spacing 15
            if gesture.sew:
                text _("Веди нить к новой точке или нажми на неё, пока она зелёная.") size 36
                $ total = len(gesture.points)
                text _("Стежки [gesture.index] / [total]    Промахи [gesture.errors]") size 33 color "#FFD992"
            else:
                text _("Проведи вверх и вниз или нажимай ↑ ↓. Удерживай жар в зелёной зоне.") size 34
                $ state = _("Холодно") if gesture.heat<65-gesture.width else _("Перегрев") if gesture.heat>65+gesture.width else _("В норме")
                text "{} · {:.0f}° · {:.0f}–{:.0f}° · {:.1f} s".format(renpy.translate_string(state),gesture.heat,65-gesture.width,65+gesture.width,15-gesture.elapsed) size 33 color "#FFD992"
            add gesture
            textbutton (_("Продолжить") if gesture.paused else _("Пауза")) style "modal_action_button" xsize 500 action Function(gesture.pause)
