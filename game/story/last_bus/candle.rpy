define shelter_art = "images/ui/shelter/"
define shelter_spots = {
    "bucket": (.045,.42,.205,.90,.126,.755),
    "wire": (.59,.29,.76,.46,.685,.378),
    "bell": (.765,.20,.89,.44,.829,.34),
    "key": (.685,.67,.93,.84,.805,.766),
}

init python:
    import pygame_sdl2 as shelter_input

    # Hit rectangle followed by the glint position on the workshop artwork.
    def shelter_clue(x,y):
        for name, (left,top,right,bottom,_,_) in shelter_spots.items():
            if left<=x<=right and top<=y<=bottom:
                return name

    def shelter_menu_result(choice, candle):
        # Return the live position, including movement since screen evaluation.
        return (choice,candle.point)

    class ShelterCandle(renpy.Displayable):
        def __init__(self, interactive=True):
            super(ShelterCandle,self).__init__()
            self.point = shelter.get("light",(.5,.5))
            self.mask = renpy.displayable("images/ui/candle_mask.svg")
            self.dark = Solid("#000")
            self.press = None
            self.interactive = interactive

        def visit(self):
            return [self.mask,self.dark]

        def render(self,width,height,st,at):
            w,h = config.screen_width, config.screen_height
            out = renpy.Render(w,h)
            x,y = self.point
            wave = math.sin(5*st) + .6*math.sin(13*st)
            r = int(h*(.28+.007*wave))
            left,top = int(x*w)-r,int(y*h)-r
            size = r*2
            glow = Transform(self.mask,xysize=(size,size))
            out.blit(renpy.render(glow,size,size,st,at),(left,top))
            for a,b,c,d in ((0,0,w,top),(0,top+size,w,h-top-size),
                            (0,top,left,size),(left+size,top,w-left-size,size)):
                if c>0 and d>0:
                    out.blit(renpy.render(self.dark,c,d,st,at),(a,b))

            # Keep the sparkle inside the light. It does not reveal distant clues.
            fx = renpy.Render(size,size)
            pen = fx.canvas()
            for i in range(14):
                t = (st*.31+i*.618)%1
                px = int(r*(1+.49*math.sin(i*17)+.04*math.sin(st+i)))
                py = int(r*(1.46-t*.92))
                pen.circle((255,211,124,int(175*math.sin(math.pi*t))), (px,py), 2+i%3)
            for name, spot in shelter_spots.items():
                dx,dy = (spot[4]-x)*w,(spot[5]-y)*h
                if dx*dx+dy*dy > (.78*r)**2:
                    continue
                cx,cy = int(r+dx),int(r+dy)
                if shelter.get(name):
                    pen.polygon("#a6fad0",[(cx-17,cy),(cx-12,cy-5),(cx-3,cy+5),(cx+16,cy-17),(cx+22,cy-12),(cx-3,cy+16)])
                else:
                    ray = int(22+7*math.sin(4*st))
                    pen.circle("#ffb03655",(cx,cy),ray+5)
                    pen.polygon("#fff5bc",[(cx,cy-ray),(cx+5,cy-5),(cx+ray,cy),(cx+5,cy+5),
                        (cx,cy+ray),(cx-5,cy+5),(cx-ray,cy),(cx-5,cy-5)])
            out.blit(fx,(left,top))
            renpy.redraw(self,.04)
            return out

        def event(self,ev,x,y,st):
            if not self.interactive:
                return
            if ev.type not in (shelter_input.MOUSEMOTION,shelter_input.MOUSEBUTTONDOWN,shelter_input.MOUSEBUTTONUP):
                return
            if ev.type != shelter_input.MOUSEMOTION and ev.button != 1:
                return
            # The header has no evidence. Keep the light still while using its controls.
            if y < 220:
                self.press = None
                return
            self.point = (x/config.screen_width,y/config.screen_height)
            renpy.redraw(self,0)
            if ev.type == shelter_input.MOUSEBUTTONDOWN:
                self.press = (x,y)
            if self.press and math.hypot(x-self.press[0],y-self.press[1]) > (52 if renpy.variant("touch") else 24):
                self.press = None
            if ev.type == shelter_input.MOUSEBUTTONUP and self.press:
                self.press = None
                clue = shelter_clue(*self.point)
                if clue:
                    return (clue,self.point)

transform shelter_flame:
    ease 1.1 matrixcolor BrightnessMatrix(.14)
    ease .9 matrixcolor IdentityMatrix()
    repeat

screen shelter_workshop(candle):
    $ found = sum(bool(shelter.get(k)) for k in shelter_spots)
    add "images/locations/sewer_workshop.webp" xysize (config.screen_width,config.screen_height) fit "fill"
    add candle
    add "images/locations/sewer_workshop.webp" xysize (config.screen_width,config.screen_height) fit "fill" alpha .105
    fixed:
        pos (48,36)
        xysize (1540,174)
        add Frame(shelter_art+"brass.svg",44,42)
        add (shelter_art+"candle.svg") pos (48,14) xysize (102,142) at shelter_flame
        text _("Звон под полом") pos (178,29) size 48 bold True color "#FFE3A3"
        text (str(found)+" / "+str(len(shelter_spots))) pos (932,34) xanchor 1. size 42 bold True color "#FFD071"
        text _("Веди свет. Нажми на улику.") pos (180,100) size 31 color "#FFEAD0" xmaximum 815
        hbox:
            pos (1006,29)
            spacing 10
            for clue_id in shelter_spots:
                fixed:
                    xysize (116,116)
                    add "images/ui/combat/radial/base.webp" xysize (116,116)
                    if shelter.get(clue_id):
                        add (shelter_art+clue_id+".svg") align (.5,.5) xysize (80,80)
                    else:
                        text "?" align (.5,.5) size 49 color "#C09F86"
screen shelter_inspection():
    default lantern = ShelterCandle(interactive=False)
    use shelter_workshop(lantern)

screen shelter_search():
    modal True
    zorder 160
    default candle = ShelterCandle()
    use shelter_workshop(candle)
    hbox:
        pos (1632,51)
        spacing 24
        for caption,choice in ((_("Подсказка"),"hint"),(_("К лестнице"),"exit")):
            textbutton caption:
                id ("shelter_"+choice)
                style "modal_button"
                background Frame(shelter_art+"brass.svg",44,42)
                hover_background Transform(Frame(shelter_art+"brass.svg",44,42),matrixcolor=BrightnessMatrix(.16))
                xysize (428,144)
                text_size 40
                text_color "#FFDE96"
                action Function(shelter_menu_result,choice,candle)
    key "game_menu" action Function(shelter_menu_result,"exit",candle)

label shelter_mystery:
    if not shelter.get("heard"):
        lunetta "Под моей кроватью кто-то звонит. Марта сказала, это трубы. А вчера я переставила кровать. Звон остался на месте."
        nami "Внизу старая мастерская. Сторож ходил туда перекрывать воду. Теперь ключ от решётки пропал."
        "Под половицей протянута тонкая медная проволока. Найра берёт свечу и спускается в коллектор."
        $ shelter["heard"] = True
    scene black
    while not all(shelter.get(k) for k in shelter_spots):
        window hide
        call screen shelter_search
        $ clue, shelter["light"] = _return
        if clue=="exit":
            return
        if clue in shelter_spots and not shelter.get(clue):
            $ shelter[clue] = True
            $ action_cue("journal")
        show screen shelter_inspection
        if clue=="hint":
            if not shelter.get("bucket"):
                "Посвети под протекающую трубу слева."
            elif not shelter.get("wire"):
                "На столе лежит моток. Сравни его с проволокой под полом."
            elif not shelter.get("bell"):
                "Проверь, есть ли у настольного колокольчика язычок."
            else:
                "Загляни под столешницу. Внизу справа выдвинут ящик."
        else:
            if clue=="bucket":
                "Ведро стоит на качающейся доске. Под тяжестью воды один край медленно опускается. В боку ведра дырочка."
            elif clue=="wire":
                "От мотка тянется проволока. Один конец привязан к доске под ведром. Другой уходит под стол."
            elif clue=="bell":
                "Вместо язычка внутри колокольчика привязана гайка. Найра слегка тянет проволоку. Сверху радостно топают."
            else:
                "В нижнем ящике ключ от решётки. На бородке свежий мел. Такой же остался на пальцах у Нами."
        hide screen shelter_inspection
    scene expression location_backdrop("images/locations/sewer_workshop.webp", _("Подземная мастерская"))
    "За решёткой на стене три чёрточки. Вода уже по вторую. Кто-то зачеркнул надпись «кладовая» и написал «вахта»."
    menu shelter_deduction:
        "Почему звон раздаётся только в сильный дождь?"
        "Капли ударяют прямо по колокольчику":
            "Найра проводит по столешнице сухим рукавом. На ткани только пыль. Капли падают в ведро."
            jump shelter_deduction
        "Вода прибывает быстрее, чем уходит через дырочку":
            "Найра прижимает край доски. Звенит. Отпускает — гайка отходит от стенки. Если трубу прорвёт, наверху услышат сразу."
        "Сторож возвращается и дёргает проволоку":
            "Мокрый ил у решётки хранит только следы маленьких босых ног. И собственные сапоги Найры."
            jump shelter_deduction
        "Подумать позже":
            return
    scene expression location_backdrop("images/locations/orphanage.webp", _("Спальня приюта"))
    show nami neutral at child_left
    show lunetta neutral at child_right
    nyra "Чья сегодня вахта?"
    "Нами молча достаёт из-под подушки журнал. Последняя запись сделана в четыре утра."
    nami "Прошлой весной вода забралась до нижних коек. Я тогда Тиля на шкаф посадила. Он теперь каждый дождь туда лезет."
    nyra "А если провести звонок в комнату взрослых? Я подержу лестницу."
    lunetta "Можно у нас оставить маленький? Чтобы знать, что нас услышали."
    "К ночи у Марты над дверью висит колокол. У Люнетты под кроватью дважды тихонько звякает гайка. Дежурство принято."
    $ shelter["bell"] = True
    $ shelter_finish("shelter_bell")
    return
