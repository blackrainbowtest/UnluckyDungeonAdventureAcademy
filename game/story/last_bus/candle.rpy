init python:
    import pygame_sdl2 as shelter_input

    # Coordinates are fractions of the stretched workshop background.
    def shelter_clue(x,y):
        for name,left,top,right,bottom in (
            ("bucket",.045,.42,.205,.90), ("wire",.59,.29,.76,.46),
            ("bell",.765,.20,.89,.44), ("key",.685,.67,.93,.84)):
            if left<=x<=right and top<=y<=bottom:
                return name

    class ShelterCandle(renpy.Displayable):
        def __init__(self):
            super(ShelterCandle,self).__init__()
            self.point = shelter.get("light",(.5,.5))
            self.mask = renpy.displayable("images/ui/candle_mask.svg")
            self.dark = Solid("#000")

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
            renpy.redraw(self,.04)
            return out

        def event(self,ev,x,y,st):
            if ev.type in (shelter_input.MOUSEMOTION,shelter_input.MOUSEBUTTONDOWN,shelter_input.MOUSEBUTTONUP):
                self.point = (x/config.screen_width,y/config.screen_height)
                renpy.redraw(self,0)
                if ev.type==shelter_input.MOUSEBUTTONUP and ev.button==1:
                    clue = shelter_clue(*self.point)
                    if clue:
                        return (clue,self.point)

screen shelter_search():
    modal True
    default candle = ShelterCandle()
    add "images/locations/sewer_workshop.webp" xysize (config.screen_width,config.screen_height) fit "fill"
    add candle
    frame:
        background "#100d0bea"
        padding (28,18)
        xpos 40 ypos 32
        vbox:
            $ found = sum(bool(shelter.get(k)) for k in ("wire","bell","bucket","key"))
            text _("Звон под полом   ·   [found]/4") size 42 color "#ffda8a"
            text _("Веди свет мышью или пальцем. Нажми на улику.") size 31
    hbox:
        align (.97,.035)
        spacing 24
        for caption,choice in ((_("Подсказка"),"hint"),(_("К лестнице"),"exit")):
            textbutton caption action Return((choice,candle.point)) background "#33251f" hover_background "#71492a" padding (28,20) text_size 40 text_color "#fff2ce"
    key "game_menu" action Return(("exit",candle.point))

label shelter_mystery:
    if not shelter.get("heard"):
        lunetta "Под моей кроватью кто-то звонит. Марта сказала, это трубы. А вчера я переставила кровать. Звон остался на месте."
        nami "Внизу старая мастерская. Сторож ходил туда перекрывать воду. Теперь ключ от решётки пропал."
        "Под половицей протянута тонкая медная проволока. Найра берёт свечу и спускается в коллектор."
        $ shelter["heard"] = True
    scene black
    while not all(shelter.get(k) for k in ("wire","bucket","bell","key")):
        window hide
        call screen shelter_search
        $ clue, shelter["light"] = _return
        if clue=="exit":
            return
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
            $ shelter[clue] = True
            if clue=="bucket":
                "Ведро стоит на качающейся доске. Под тяжестью воды один край медленно опускается. В боку ведра дырочка."
            elif clue=="wire":
                "От мотка тянется проволока. Один конец привязан к доске под ведром. Другой уходит под стол."
            elif clue=="bell":
                "Вместо язычка внутри колокольчика привязана гайка. Найра слегка тянет проволоку. Сверху радостно топают."
            else:
                "В нижнем ящике ключ от решётки. На бородке свежий мел. Такой же остался на пальцах у Нами."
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
