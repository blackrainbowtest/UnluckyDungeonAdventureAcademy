init python:
    import pygame_sdl2 as pygame

    def kitchen_steps(dish):
        ingredients = kitchen_recipes[dish]
        if dish in ("bread_with_jam","blueberry_toast"):
            return ("spread",)
        if dish in ("cheese_flatbread","tomato_flatbread"):
            return ("roll",)
        if "walnuts" in ingredients:
            return ("nuts", "milk" if "milk" in ingredients else "water") if dish=="walnut_porridge" else ("nuts",)
        if "lemon" in ingredients:
            return ("squeeze",)
        steps = []
        if any(k in ingredients for k in ("apple","pear","carrot","tomato","potato","cucumber","plum","onion")):
            steps.append("cut")
        if "milk" in ingredients:
            steps.append("milk")
        elif not steps or dish in ("vegetable_soup","mushroom_stew","chickpea_chowder","plum_compote"):
            steps.append("water" if "bread" not in ingredients else "cut")
        if dish in ("berry_oatmeal","honey_oatmeal","blueberry_curd","forest_cream_soup"):
            steps.append("stir")
        return steps

    prep_prompts = {
        "squeeze": _("Потяни лимон вниз к стакану и отпусти. Повтори трижды."),
        "nuts": _("Расколи четыре ореха. Нажимай на подсвеченный орех."),
        "roll": _("Води скалкой от края до края по стрелке."),
        "stir": _("Веди ложку по кругу по часовой стрелке. Сделай два оборота."),
    }

    class KitchenBoard(renpy.Displayable):
        def __init__(self, mode, dish):
            super(KitchenBoard,self).__init__()
            self.mode = mode
            self.apple = "apple" in kitchen_recipes[dish]
            self.paint = set()
            self.hold = None
            self.last = None
            self.level = 0
            self.passes = 0
            self.nuts = (0,3,1,2)
            self.presses, self.press = 0, 0
            self.turn = 0.0
            self.angle = None
            self.message = ""

        def progress(self, st):
            if self.mode == "squeeze":
                return self.presses*100//3
            elif self.mode == "nuts":
                return len(self.paint)*25
            elif self.mode == "roll":
                return self.passes*25
            elif self.mode == "stir":
                return min(100,int(self.turn*100/(4*math.pi)))
            if self.mode == "spread":
                return min(100, len(self.paint)*100//132)
            if self.mode == "cut":
                return len(self.paint)*100//3
            return min(100,int(40*(st-self.hold))) if self.hold is not None else self.level

        def render(self,width,height,st,at):
            r = renpy.Render(1100,850)
            c = r.canvas()
            def box(col,x,y,w,h):
                c.rect(col,(x,y,w,h))
            def rounded(col,x,y,w,h,radius):
                box(col,x+radius,y,w-2*radius,h)
                box(col,x,y+radius,w,h-2*radius)
                for i in (x+radius,x+w-radius):
                    for j in (y+radius,y+h-radius):
                        c.circle(col,(i,j),radius)
            rounded("#361c22",15,22,1070,745,68)
            rounded("#a45c36",15,6,1070,740,68)
            rounded("#da9557",32,21,1036,706,60)
            rounded("#814128",49,37,1002,674,44)
            rounded("#EDB873",55,43,990,662,40)
            for row in range(7):
                top = 53+row*92
                box(("#D99A58","#DFAB6D","#E8AF69")[row%3],78,top,944,89)
                box("#AC653D",78,top+89,944,3)
                for n in range(7):
                    x = 95+(row*179+n*257)%642
                    y = top+10+n*11
                    c.lines("#CC864B" if n%2 else "#F1C386",False,[(x+j*28,y+round(3*math.sin(j+row))) for j in range(10)],2)
            for x in (48,1052):
                for y in (49,690):
                    c.circle("#56312B",(x,y),17)
                    c.circle("#FFDD8C",(x,y-2),12)
                    c.line("#955133",(x-5,y+3),(x+5,y-7),4)
            value = self.progress(st)
            if self.mode == "squeeze":
                rounded("#483348",396,450,308,240,44)
                rounded("#a4d3ed",410,461,280,213,35)
                height = 48*self.presses + self.press//4
                if height:
                    box("#ffeb65",430,649-height,240,height)
                rounded("#E7F9FF",426,488,12,130,6)
                rounded("#C5EFFF",656,502,8,100,4)
                for i in range(self.presses*5):
                    c.circle("#FFFFCD",(450+i*47%198,636-i*31%max(1,height-17)),4+i%4)
                if self.press>60:
                    c.line("#ffe358",(550,342),(550,623-height),14)
                cy = 190+self.press//2
                h = 142-self.press//3
                for scale,col in ((1,"#a46020"),(.95,"#fff3a6"),(.83,"#ffca21")):
                    c.polygon(col,[(550+round(195*scale*math.cos(i*math.pi/24)),cy+round(h*scale*math.sin(i*math.pi/24))) for i in range(48)])
                for i in range(8):
                    a = i*math.pi/4
                    c.line("#fff5ba",(550,cy),(550+round(160*math.cos(a)),cy+round(.83*h*math.sin(a))),8)
                    t = a+math.pi/8
                    c.circle("#FFFCE1",(550+round(105*math.cos(t)),cy+round(.5*h*math.sin(t))),6)
                c.polygon("#fff4c4",[(784,245),(828,245),(828,348),(855,348),(806,410),(757,348),(784,348)])
            elif self.mode == "nuts":
                for i,(cx,cy) in enumerate(((335,213),(765,213),(335,528),(765,528))):
                    if i in self.paint:
                        for side in (-1,1):
                            c.circle("#6e381e",(cx+side*81,cy),66)
                            c.circle("#ffe29a",(cx+side*81,cy),50)
                            c.circle("#ce8646",(cx+side*81,cy),22)
                    else:
                        if len(self.paint)<4 and self.nuts[len(self.paint)]==i:
                            c.circle("#fff491",(cx,cy),143)
                            c.circle("#86eab6",(cx,cy),135)
                        c.circle("#623221",(cx,cy),109)
                        c.circle("#b96831",(cx,cy),100)
                        c.circle("#DC914D",(cx-7,cy-13),83)
                        for dx in (-50,0,50):
                            c.line("#FFBE76",(cx+dx-15,cy-50),(cx+dx-24,cy-20),7)
                            c.lines("#70341b",False,[(cx+dx,cy-76),(cx+dx-18,cy-20),(cx+dx+10,cy+16),(cx+dx,cy+80)],10)
            elif self.mode == "roll":
                r0 = 148+35*self.passes
                for radius,col in ((r0+9,"#ac6638"),(r0,"#fce19d")):
                    c.circle(col,(550,368),radius)
                c.circle("#FFEEC1",(542,359),r0-15)
                for i in range(50):
                    a = i*2.4
                    d = (i*37)%(r0-30)
                    c.circle("#EBC386",(550+int(d*math.cos(a)),368+int(d*math.sin(a))),2+i%5)
                right = self.passes%2==0
                end = 866 if right else 234
                sign = 1 if right else -1
                c.line("#875434",(550,368),(end,368),15)
                c.polygon("#875434",[(end,335),(end,401),(end+sign*42,368)])
                x = int(self.last[0]) if self.last else (234 if right else 866)
                x = max(200,min(x,900))
                rounded("#613524",x-18,63,36,602,16)
                rounded("#914623",x-71,167,142,405,36)
                rounded("#e9af63",x-59,171,118,395,32)
                for y in (197,525):
                    box("#A96232",x-55,y,110,9)
                    box("#FFD889",x-55,y+9,110,4)
                box("#ffdb92",x-37,202,17,326)
            elif self.mode == "stir":
                for radius,col in ((315,"#302338"),(300,"#e6b768"),(285,"#493444"),(263,"#ffda95")):
                    c.circle(col,(550,370),radius)
                for arm in (0,math.pi):
                    c.lines("#FFF0BF",False,[(550+int((30+i*3)*math.cos(arm+self.turn+i*.06)),370+int((30+i*3)*math.sin(arm+self.turn+i*.06))) for i in range(70)],10)
                for n in range(24):
                    a = n*math.pi/12
                    c.circle("#9f5835",(550+int(191*math.cos(a)),370+int(191*math.sin(a))),6)
                    b = a+self.turn
                    radius = 65+(n*79)%164
                    c.circle("#c88044",(550+int(radius*math.cos(b)),370+int(radius*math.sin(b))),10)
                c.polygon("#7c4629",[(716,356),(766,356),(741,401)])
                angle = self.angle if self.angle is not None else self.turn
                x,y = 550+int(191*math.cos(angle)),370+int(191*math.sin(angle))
                c.line("#714127",(x,y),(x+102,y-135),34)
                c.line("#DE995C",(x,y),(x+98,y-137),12)
                c.circle("#79442c",(x,y),51)
                c.circle("#ba7239",(x,y),39)
            elif self.mode == "spread":
                for col,pad in (("#863f20",0),("#d47c30",15),("#ffdc94",36)):
                    rounded(col,216+pad,43+pad,668-2*pad,654-2*pad,76)
                for i in range(25):
                    c.circle("#e5ae66",(290+i*133%521,105+i*73%516),6+i%6)
                c.rect("#ad5f38",(280,100,540,540),4)
                for i,j in self.paint:
                    c.circle("#921742",(302+i*45,122+j*45),33)
                for i,j in self.paint:
                    x,y = 302+i*45,122+j*45
                    c.circle("#c62a53",(x,y),29)
                    c.circle("#D93D60",(x-3,y-3),20)
                    c.circle("#FFCF89",(x+8,y+6),3)
                    if (i*3+j)%5==0:
                        c.line("#ff90a1",(x-11,y-10),(x+4,y-15),6)
            elif self.mode == "cut":
                for i,x in enumerate((240,550,860)):
                    color = "#bd3132" if self.apple else "#679137"
                    for sign in (-1,1):
                        cx = x+sign*(75 if i in self.paint else 36)
                        c.circle(color,(cx,370),103)
                        c.circle("#ffe69c" if i in self.paint else "#f06343" if self.apple else "#a8ca56",(cx,370),90)
                        c.circle("#663427" if i in self.paint else "#fff0ba",(cx-16,345),10)
                    if i not in self.paint:
                        c.line("#653320",(x,300),(x-22,224),14)
                        c.polygon("#457632",[(x-12,251),(x+28,206),(x+83,210),(x+46,248)])
                        c.line("#BCE579",(x,245),(x+62,216),5)
                        c.line("#FFF1AA",(x-97,338),(x-81,314),12)
                        for y in range(177,553,33):
                            box("#fff9d6",x-4,y,8,22)
                        c.polygon("#fff9d6",[(x-24,550),(x+24,550),(x,581)])
            else:
                rounded("#30283d",132,221,836,86,37)
                rounded("#50475e",224,126,652,521,75)
                rounded("#231e38",245,145,610,482,56)
                rounded("#A49CAF",266,134,568,10,5)
                for y in range(192,590,40):
                    box("#FFE6BB",248,y,16,4)
                if value:
                    h = int(value*4.3)
                    box("#fff3d1" if self.mode=="milk" else "#53c5ef",270,590-h,560,h)
                    box("#ffffff",270,590-h,560,5)
                    if h>32:
                        for i in range(17):
                            c.circle("#FFFFFF" if self.mode=="milk" else "#ADEFFF",(289+i*67%515,577-(i*29+int(st*65))%(h-24)),4+i%6,2)
                c.rect("#83ff9f",(255,194,590,86),9)
                if self.hold is not None:
                    box("#fff4d9" if self.mode=="milk" else "#a8edff",537,32,26,558-int(value*4.3))
                    renpy.redraw(self,.02)
            rounded("#261830",114,783,872,48,22)
            if value:
                box("#ffc34d" if value<=92 or self.mode not in ("water","milk") else "#ed4749",135,793,round(8.3*value),28)
                box("#FFE8AA",135,795,round(8.3*value),5)
                c.circle("#FFF5CE",(135+round(8.3*value),807),11)
            if self.message:
                msg = renpy.render(Text(self.message,size=36,color="#ffffff",outlines=[(3,"#25162b",0,0)]),1000,80,st,at)
                r.blit(msg,((1100-msg.get_size()[0])//2,669))
            return r

        def event(self,ev,x,y,st):
            if ev.type == pygame.MOUSEBUTTONDOWN and ev.button == 1 and 0<=x<1100 and 0<=y<850:
                self.hold = st
                self.last = (x,y)
                self.message = ""
            if self.hold is None or ev.type not in (pygame.MOUSEMOTION,pygame.MOUSEBUTTONDOWN,pygame.MOUSEBUTTONUP):
                return
            release = ev.type == pygame.MOUSEBUTTONUP and ev.button == 1
            if self.mode == "squeeze":
                ox,oy = self.last
                if 325<=ox<=775 and 35<=oy<=345:
                    self.press = max(0,min(192,int(y-oy)))
                if release:
                    if self.press>=150:
                        self.presses += 1
                    self.press = 0
            elif self.mode == "nuts":
                if release and len(self.paint)<4:
                    i = self.nuts[len(self.paint)]
                    cx,cy = (335+430*(i%2),213+315*(i//2))
                    if math.hypot(x-cx,y-cy)<150:
                        self.paint.add(i)
            elif self.mode == "roll":
                if ev.type == pygame.MOUSEMOTION and 75<y<670:
                    self.last = (x,y)
                    if self.passes<4 and (x>=825 if self.passes%2==0 else x<=275):
                        self.passes += 1
                if release:
                    self.last = None
            elif self.mode == "stir":
                a = math.atan2(y-370,x-550)
                if 85 <= math.hypot(x-550,y-370) <= 318:
                    if self.angle is not None:
                        delta = (a-self.angle+math.pi)%(2*math.pi)-math.pi
                        if abs(delta)<1.6:
                            self.turn = max(0,self.turn+delta)
                    self.angle = a
                else:
                    self.angle = None
                if release:
                    self.angle = None
            elif self.mode == "spread":
                ox,oy = self.last
                steps = min(100,1+int(max(abs(x-ox),abs(y-oy))//20))
                for k in range(1,steps+1):
                    a = int((ox+(x-ox)*k/steps-280)//45)
                    b = int((oy+(y-oy)*k/steps-100)//45)
                    for i in range(a-1,a+2):
                        for j in range(b-1,b+2):
                            if 0<=i<12 and 0<=j<12:
                                self.paint.add((i,j))
                self.last = (x,y)
            elif self.mode == "cut":
                ox,oy = self.last
                for i,cx in enumerate((240,550,860)):
                    if abs(ox-cx)<135 and abs(x-cx)<135 and min(oy,y)<296 and max(oy,y)>450:
                        self.paint.add(i)
            elif release:
                self.level = self.progress(st)
                if 72<=self.level<=92:
                    return True
                self.message = _("Маловато! Попробуй ещё.") if self.level<72 else _("Перелив! Ещё раз.")
            if (self.mode in ("spread","cut") or self.mode in prep_prompts) and self.progress(st)>=100 and release:
                return True
            if release:
                self.hold = None
            if ev.type in (pygame.MOUSEMOTION,pygame.MOUSEBUTTONDOWN,pygame.MOUSEBUTTONUP):
                renpy.redraw(self,0)
                raise renpy.IgnoreEvent()

screen kitchen_prep(mode,dish):
    modal True
    zorder 181
    on "show" action SetField(config,"skipping",None)
    key "game_menu" action NullAction()
    key "skip" action NullAction()
    key "toggle_skip" action NullAction()
    key "fast_skip" action NullAction()
    default board = KitchenBoard(mode,dish)
    add kitchen_minigame_art + "station.webp"
    add Solid("#150e23aa")
    $ prep_name = renpy.translate_string(item_database[dish]["name"])
    $ instruction = prep_prompts[mode] if mode in prep_prompts else {"spread": _("Размажь джем по всему квадрату на хлебе."), "cut": _("Проведи по каждой линии сверху вниз."), "milk": _("Удерживай кастрюлю, чтобы налить молоко."), "water": _("Удерживай кастрюлю, чтобы налить воду.")}[mode]
    text prep_name xalign .5 ypos 70 size 58 color "#ffdc94"
    text instruction xalign .5 ypos 170 size 43 color "#ffffff"
    vbox:
        align (.16,.49)
        spacing 20
        for ingredient in list(kitchen_recipes[dish])[:5]:
            use kitchen_item_picture(ingredient,146,(.5,.5))
    vbox:
        align (.88,.5)
        spacing 24
        use kitchen_item_picture(dish,280,(.5,.5))
        use kitchen_mastery_stars(dish)
    add board pos (730,280)
    text (_("Отпусти, когда жидкость достигнет зелёной зоны.") if mode in ("milk","water") else _("Заполни шкалу и отпусти палец.")) xalign .5 ypos 1200 size 38 color "#fff1c1"

label kitchen_manual(dish, timing):
    $ prep_queue = kitchen_steps(dish)
    $ prep_index = 0
    while prep_index < len(prep_queue):
        call screen kitchen_prep(prep_queue[prep_index],dish)
        $ prep_index += 1
    if "spread" in prep_queue:
        return 100
    call screen kitchen_timing(timing, dish)
    return _return
