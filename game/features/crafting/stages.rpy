init python:
    import pygame_sdl2 as pygame
    from time import monotonic as craft_clock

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
            self.missed = False
            self.outside = self.distance = 0.
            count = min(24,max(6,round(6*d)))
            self.points = []
            for i in range(count):
                row,col = divmod(i,8)
                self.points.append((.08+.12*(7-col if row%2 else col),.17+.32*row+.05*math.sin(i*d)))

        def point(self,i):
            x,y = self.points[i]
            return round(1580*x),round(780*y)

        def render(self,w,h,st,at):
            rv = renpy.Render(1580,780)
            canvas = rv.canvas()
            canvas.rect("#27172F",(0,0,1580,780))
            if self.sew:
                for i in range(1,len(self.points)):
                    canvas.line("#86EAC7" if i<self.index else "#795875",self.point(i-1),self.point(i),10)
                for i in range(len(self.points)):
                    color = "#86EAC7" if i<self.index else "#FFD381" if i==self.index else "#795875"
                    canvas.circle(color,self.point(i),self.radius,7)
                    canvas.circle(color,self.point(i),14)
                if self.pointer and self.index:
                    canvas.line("#FBE2A4",self.point(self.index-1),self.pointer,6)
            else:
                canvas.rect("#844558",(200,80,500,620))
                canvas.rect("#F48B4A",(200,700-int(self.heat*6.2),500,int(self.heat*6.2)))
                canvas.rect("#92FFD0",(195,700-round((65+self.width)*6.2),510,round(12.4*self.width)),9)
                for y in (150,620):
                    canvas.circle("#FFDC97" if self.armed==(y==620) else "#845776",(1150,y),100,12)
                canvas.line("#FFE2BB",(1150,150),(1150,620),12)
                if self.pointer:
                    canvas.circle("#FFE2BB",self.pointer,42)
            return rv

        def pause(self):
            self.paused = not self.paused
            self.last = None
            self.dragging = self.armed = False

        def tick(self):
            now = craft_clock()
            dt = 0 if self.last is None else now-self.last
            self.last = now
            if self.paused or self.sew or dt<0 or dt>.5 or not pygame.key.get_focused():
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
                self.stroke = self.elapsed
                self.heat = min(100,self.heat+10)
                self.errors += int(self.heat>90)
            renpy.redraw(self,0)

        def stitch(self,x,y,down):
            tx,ty = self.point(self.index)
            dist = math.hypot(tx-x,ty-y)
            if dist<=self.radius:
                self.accuracy += 1-dist/self.radius
                self.index += 1
                self.missed = False
                if self.index==len(self.points):
                    consistency = 1-self.outside/max(1,self.distance)
                    return craft_stage(60+30*self.accuracy/self.index+10*consistency-3*self.errors,True,self.errors)
            else:
                outside = True
                if self.index:
                    a,b = self.point(self.index-1)
                    dx,dy = tx-a,ty-b
                    t = max(0,min(1,((x-a)*dx+(y-b)*dy)/(dx*dx+dy*dy)))
                    outside = math.hypot(x-a-t*dx,y-b-t*dy)>self.radius
                if self.pointer:
                    step = math.hypot(x-self.pointer[0],y-self.pointer[1])
                    self.distance += step
                    if outside:
                        self.outside += step
                if (down or outside) and not self.missed:
                    self.errors += 1
                    self.missed = True

        def event(self,ev,x,y,st):
            if self.paused:
                return
            if self.sew and ev.type==pygame.KEYDOWN and ev.key in (pygame.K_SPACE,pygame.K_RETURN):
                result = self.stitch(*self.point(self.index),True)
                renpy.redraw(self,0)
                if result:
                    return result
                raise renpy.IgnoreEvent()
            down = ev.type==pygame.MOUSEBUTTONDOWN and ev.button==1
            up = ev.type==pygame.MOUSEBUTTONUP and ev.button==1
            if down and 0<=x<1580 and 0<=y<780:
                self.dragging = True
                self.missed = False
            if not self.dragging or ev.type not in (pygame.MOUSEMOTION,pygame.MOUSEBUTTONDOWN,pygame.MOUSEBUTTONUP):
                return
            if up:
                self.dragging = False
                self.pointer = None
            else:
                if self.sew:
                    result = self.stitch(x,y,down)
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
    if not gesture.sew:
        timer .045 repeat True action Function(gesture.tick)
    use nyra_player_panel(_("Шитьё") if gesture.sew else _("Нагрев"),_("Отмена"),Return(False),(2100,1300)):
        vbox:
            pos (240,165)
            spacing 15
            if gesture.sew:
                text _("Веди нить по золотым точкам или нажимай их по очереди.") size 36
                text "{}/{}   × {}".format(gesture.index,len(gesture.points),gesture.errors) size 33
            else:
                text _("Проведи вверх и вниз или нажимай ↑ ↓. Удерживай жар в зелёной зоне.") size 34
                $ state = _("Холодно") if gesture.heat<65-gesture.width else _("Перегрев") if gesture.heat>65+gesture.width else _("В норме")
                text "{} · {:.0f}° · {:.0f}–{:.0f}° · {:.1f} s".format(renpy.translate_string(state),gesture.heat,65-gesture.width,65+gesture.width,15-gesture.elapsed) size 33 color "#FFD992"
            add gesture
            textbutton (_("Продолжить") if gesture.paused else _("Пауза")) style "modal_action_button" xsize 500 action Function(gesture.pause)
