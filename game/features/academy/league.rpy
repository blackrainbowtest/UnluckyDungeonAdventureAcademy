default league_points = {}
default league_scores = {}
default league_archive = {}
default league_day = -1
default league_duel_day = -1
default league_news = []
default league_levels = {}
define league_rules = {"dungeon":(_("Зачистки"),4,20),"boss":(_("Боссы"),5,15),"quest":(_("Задания"),2,16),"lesson":(_("Учёба"),2,20),"duel":(_("Турнир"),3,15)}
define league_rooms = ("academy_hall","academy_courtyard","library","dining_hall","training_grounds")

init python:
    def league_add(kind):
        if day_01_completed and kind in league_rules:
            title,step,cap = league_rules[kind]
            league_points[kind] = min(cap,league_points.get(kind,0)+step)

    def league_table():
        scores = [(row[0],league_scores.get(k,0)) for k,row in campus_cast.items()]
        scores.append((_("Найра"),sum(league_points.values())))
        return sorted(scores,key=lambda entry:-entry[1])

    def league_tick(day):
        global league_day
        if day<=league_day:
            return
        if day and day%7==0:
            league_archive[day//7] = league_table()
            league_points.clear()
            league_scores.clear()
        league_day = day
        for k,row in campus_cast.items():
            gain = renpy.random.randint(1,7)
            league_scores[k] = league_scores.get(k,0)+gain
            if gain>=6:
                league_levels[k] = league_levels.get(k,1)+1
        actor = renpy.random.choice(tuple(campus_cast))
        message = renpy.random.choice((_("зачистила пещеру и теперь показывает всем самый обычный камень."),_("принесла из леса меч и уже дважды пересказала историю находки."),_("помирилась с соседкой. Теперь они вместе охотятся за трофеями."),_("поссорилась с соседкой из-за последнего зелья.")))
        league_news.insert(0,campus_cast[actor][0]+" "+message)
        del league_news[5:]

    def campus_place(k):
        return league_rooms[(tuple(campus_cast).index(k)+calendar_elapsed_days()+game_calendar["hour"]//4)%len(league_rooms)]

screen campus_board():
    modal True
    zorder 190
    key "game_menu" action Hide("campus_board")
    add Solid("#130d21fc")
    use nyra_player_panel(_("Академия · зачёт недели"),_("Закрыть"),Hide("campus_board"),(2160,1260)):
        viewport:
            pos (92,165)
            xysize (1960,1000)
            draggable True
            mousewheel True
            scrollbars "vertical"
            vbox:
                spacing 17
                xsize 1880
                text " · ".join("{} {}/{}".format(row[0],league_points.get(k,0),row[2]) for k,row in league_rules.items()) size 30 color "#ffdc8e"
                textbutton _("Турнир · вызов дня") style "modal_action_button" sensitive (league_duel_day!=calendar_elapsed_days() and squad_editable()) action [Hide("campus_board"),Jump("campus_duel")]
                for i,entry in enumerate(league_table()):
                    text "{}. {}  ·  {}".format(i+1,*entry) size 34 color ("#ffce68" if entry[0]==_("Найра") else "#eddfff")
                text _("Новости и знакомые") size 42 color "#ffdc8e"
                for line in league_news:
                    text line size 30
                for key,row in campus_cast.items():
                    hbox:
                        spacing 20
                        imagebutton:
                            idle Transform(character_portrait(key),xysize=(106,106),fit="contain")
                            hover Transform(character_portrait(key),xysize=(106,106),fit="contain",matrixcolor=BrightnessMatrix(.16))
                            alt row[0]
                            action Show("campus_portrait",student=key)
                        vbox:
                            yalign .5
                            xsize 1700
                            text "{} · {} · ур. {} · {}".format(row[0],row[1],league_levels.get(key,1),location_database[campus_place(key)]["name"]) size 34 color "#a8ddff"
                            text (row[2]+" · "+row[3]) size 30
                for week,table in sorted(league_archive.items(),reverse=True):
                    text _("Неделя [week]") size 40 color "#ffdc8e"
                    for i,entry in enumerate(table):
                        text "{}. {} · {}".format(i+1,*entry) size 28

label campus_duel:
    if league_duel_day == calendar_elapsed_days() or not squad_editable():
        jump academy_location
    $ league_duel_day = calendar_elapsed_days()
    $ rival = ("velta","roka","tessa")[league_duel_day%3]
    $ rival_name = campus_cast[rival][0]
    $ rival_move = renpy.random.randrange(3)
    $ rival_hint = (_("Соперница низко опускает щит."),_("Соперница заносит меч над головой."),_("Соперница поднимает щит к лицу."))[rival_move]
    show expression character_sprite(rival) as campus_rival at partner_position, sprite_idle
    "[rival_name]" "Давай до первого касания. Кто проиграет, тот завтра просит реванш!"
    show expression character_sprite(rival,"focused") as campus_rival at partner_position, sprite_idle
    "[rival_hint]"
    menu:
        "Коснуться плеча":
            $ duel_choice = 0
        "Парировать и ответить":
            $ duel_choice = 1
        "Сделать подсечку":
            $ duel_choice = 2
    show expression character_sprite(rival) as campus_rival at partner_position, sprite_idle
    if duel_choice == rival_move:
        $ league_add("duel")
        "[rival_name]" "Ладно, это было красиво. Только не показывай остальным, как ты это сделала!"
    else:
        $ league_scores[rival] = league_scores.get(rival,0)+3
        "[rival_name]" "Ты следила за клинком, а надо было за руками. Завтра ещё раз?"
    hide campus_rival
    jump academy_location

screen campus_portrait(student):
    modal True
    zorder 191
    default focused = False
    key "game_menu" action Hide("campus_portrait")
    button:
        xfill True
        yfill True
        background Solid("#0c071adf")
        action Hide("campus_portrait")
    use nyra_player_panel(campus_cast[student][0],_("Закрыть"),Hide("campus_portrait"),(1760,1260)):
        add character_sprite(student,"focused" if focused else "neutral") xcenter 1200 yalign 1.
        vbox:
            pos (115,300)
            xsize 700
            spacing 36
            text campus_cast[student][1] size 46 color "#ffdc8e"
            text campus_cast[student][2] size 38 color "#a8ddff"
            text campus_cast[student][3] size 36
            textbutton _("Сменить позу") style "modal_action_button" action ToggleScreenVariable("focused")

translate english strings:
    old "Сменить позу"
    new "Change pose"
