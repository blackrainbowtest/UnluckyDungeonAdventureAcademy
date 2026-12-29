default flight_best = 0

init python:
    import random as patrol_random
    import pygame_sdl2 as patrol_input

    class SkyPatrol(renpy.Displayable):
        width, height = 1840, 920
        def __init__(self):
            super(SkyPatrol,self).__init__()
            self.x = self.goal = 920.
            self.last = None
            self.elapsed = self.spawn = self.fire = 0.
            self.score = 0
            self.hull = 3
            self.drag = self.left = self.right = False
            self.shots, self.enemies, self.bursts = [], [], []
            self.ship = Transform("images/ui/computer/flight.svg", xysize=(100,100))

        def visit(self):
            return [self.ship]

        def step(self, dt):
            self.elapsed += dt
            self.spawn -= dt
            self.fire -= dt
            if self.left or self.right:
                self.goal = self.x + (self.right-self.left)*1150*dt
            self.goal = min(1785,max(55,self.goal))
            self.x += max(-1500*dt,min(1500*dt,self.goal-self.x))
            if self.fire <= 0:
                self.shots.append((self.x,772))
                self.fire += .155
            if self.spawn <= 0:
                self.enemies.append((patrol_random.randint(62,1778),-44))
                self.spawn += max(.36,1.28-self.elapsed*.019)
            self.shots = [(x,y-1140*dt) for x,y in self.shots if y>0]
            self.bursts = [(x,y,t+dt) for x,y,t in self.bursts if t < .25]
            survivors = []
            for x,y in self.enemies:
                y += dt*min(550,190+5*self.elapsed)
                shot = next((s for s in self.shots if abs(s[0]-x)<46 and abs(s[1]-y)<45),None)
                if shot:
                    self.shots.remove(shot)
                    self.score += 10
                elif y>=884 or (abs(y-828)<68 and abs(self.x-x)<72):
                    self.hull -= 1
                else:
                    survivors.append((x,y))
                    continue
                self.bursts.append((x,y,0.))
            self.enemies = survivors

        def event(self, ev, x, y, st):
            global flight_best
            if ev.type == patrol_input.MOUSEBUTTONDOWN and ev.button==1 and 0<=x<self.width and 0<=y<self.height:
                self.drag = True
                self.goal = x
            elif ev.type == patrol_input.MOUSEMOTION and self.drag:
                self.goal = x
            elif ev.type == patrol_input.MOUSEBUTTONUP:
                self.drag = False
            elif ev.type in (patrol_input.KEYDOWN,patrol_input.KEYUP):
                if ev.key in (patrol_input.K_LEFT,patrol_input.K_a):
                    self.left = ev.type == patrol_input.KEYDOWN
                if ev.key in (patrol_input.K_RIGHT,patrol_input.K_d):
                    self.right = ev.type == patrol_input.KEYDOWN
            dt = 0 if self.last is None else min(.07,max(0,st-self.last))
            self.last = st
            while dt>0 and self.hull>0:
                self.step(min(dt,.016))
                dt -= .016
            if self.hull<=0:
                flight_best = max(flight_best,self.score)
                renpy.set_screen_variable("last_score",self.score,screen="nyra_computer_desktop")
                renpy.set_screen_variable("flight",None,screen="nyra_computer_desktop")
                renpy.restart_interaction()
                return None
            renpy.redraw(self,0)
            renpy.timeout(.016)

        def render(self,width,height,st,at):
            rv = renpy.Render(self.width,self.height)
            c = rv.canvas()
            c.rect("#09152F",(0,0,self.width,self.height))
            for i in range(97):
                x = (i*683)%self.width
                y = int(i*163+self.elapsed*(65+i%4*52))%self.height
                c.line("#49668B",(x,y),(x,y+3+i%8),1+i%2)
            c.line("#466FA4",(0,884),(1840,884),3)
            for x,y in self.shots:
                c.line("#41DFFF",(int(x),int(y)),(int(x),int(y)+34),9)
                c.line("#F0FFFF",(int(x),int(y)),(int(x),int(y)+24),4)
            for x,y in self.enemies:
                y=int(y)
                c.polygon("#FF647F",[(x-48,y-29),(x,y-12),(x+48,y-29),(x+34,y+11),(x,y+39),(x-34,y+11)])
                c.circle("#6B245D",(x,y),16)
                c.circle("#FFE098",(x,y),9)
            for x,y,t in self.bursts:
                c.circle("#FFCE65",(x,int(y)),int(18+180*t),max(1,int(10-36*t)))
            rv.blit(renpy.render(self.ship,100,100,st,at),(int(self.x)-50,778))
            for i in range(max(0,self.hull)):
                c.rect("#5AF1C2",(36+65*i,35,54,20))
            rv.blit(renpy.render(Text("%06d"%self.score,size=40,color="#FFFFFF"),300,80,st,at),(1640,18))
            return rv

screen sky_patrol(flight,last_score,leave):
    if flight is not None:
        add flight pos (70,156)
    else:
        vbox:
            align (.5,.56)
            spacing 24
            add "images/ui/computer/flight.svg" xysize (210,210) xalign .5
            text (_("Звёздный патруль") if last_score is None else _("Патруль потерян")) size 72 bold True color "#76E3FF" xalign .5
            if last_score is not None:
                text _("Очки: [last_score]") size 48 color "#FFCB7B" xalign .5
            text _("Рекорд: [flight_best]") size 36 xalign .5 color "#FFE2B0"
            text _("Ведите самолёт пальцем, мышью или стрелками. Стрельба автоматическая.") size 34 xalign .5
            text _("Не пропускайте дроны за линию защиты. У вас три жизни.") size 32 xalign .5 color "#C1CFED"
            hbox:
                xalign .5
                spacing 24
                textbutton (_("Начать") if last_score is None else _("Ещё раз")):
                    id "flight_start"
                    style "modal_primary_button"
                    xysize (470,120)
                    action SetScreenVariable("flight", SkyPatrol())
                textbutton _("Выход") id "flight_exit" style "modal_action_button" xysize (470,120) action leave
