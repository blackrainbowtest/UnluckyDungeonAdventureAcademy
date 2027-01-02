default league_points = {}
default league_scores = {}
default league_archive = {}
default league_day = -1
default league_duel_day = -1
default league_news = []
default league_levels = {}
default league_jobs = {}
default league_runs = {}
default league_gear = {}
default league_xp = {}
default freshman_archive = {}
define campus_start = dict(velta=6,tessa=1,lita=3,fina=18,yuta=21,odelle=31,maris=34,roka=42,vesna=38,saira=52)
define campus_kits = (_("Ученик"),_("Следопыт"),_("Серебряный дозор"),_("Стальной рассвет"),_("Золотой грифон"))
define league_rules = {"dungeon":(_("Зачистки"),4,20),"boss":(_("Боссы"),5,15),"quest":(_("Задания"),2,16),"lesson":(_("Учёба"),2,20),"duel":(_("Турнир"),3,15)}
define league_rooms = ("academy_hall","academy_courtyard","library","dining_hall","training_grounds")

init python:
    def league_add(kind):
        if day_01_completed and kind in league_rules:
            previous = league_order().index("nyra")
            title,step,cap = league_rules[kind]
            league_points[kind] = min(cap,league_points.get(kind,0)+step)

            place = league_order().index("nyra")
            if place < previous:
                league_news.insert(0,("nyra",previous+1,place+1,False))
                del league_news[6:]

    def campus_level(key):
        if key=="nyra":
            return player["level"]
        return max(campus_start.get(key,1),league_levels.get(key,1))

    def league_order(fresh=False):
        keys = [k for k in campus_cast if not fresh or campus_start.get(k,1)<=10]
        keys.append("nyra")
        scores = dict(league_scores,nyra=sum(league_points.values()))
        return sorted(keys,key=lambda k:(-scores.get(k,0),-campus_level(k),k))

    def league_table(fresh=False):
        return [((_("Найра") if k=="nyra" else campus_cast[k][0]),
                 sum(league_points.values()) if k=="nyra" else league_scores.get(k,0))
                 for k in league_order(fresh)]

    def campus_equipment(key):
        tier = league_gear.get(key,min(4,campus_start.get(key,1)//12))
        return renpy.translate_string(campus_kits[tier])

    def rival_line():
        order = league_order(True)
        if order.index("tessa") < order.index("nyra"):
            return _("Найра, я оставила тебе конфету на первой строчке. Дотянешься?")
        return _("Обошла меня? Вот зря я вчера показала тебе свой выпад.")

    def league_tick(day):
        global league_day
        if day<=league_day:
            return
        if day and day%7==0:
            league_archive[day//7] = league_table()
            freshman_archive[day//7] = league_table(True)
            league_points.clear()
            league_scores.clear()
        league_day = day
        before = league_order()
        reports = []
        for k,row in campus_cast.items():
            level = campus_level(k)
            kit = league_gear.setdefault(k,min(4,campus_start.get(k,1)//12))
            # Velta studies instead of entering caves. Gear helps on longer runs.
            runs = 0 if k=="velta" else renpy.random.randint(0,min(3,1+(level+kit*3)//18))
            jobs = renpy.random.randint(1,2)
            gain = runs*league_rules["dungeon"][1]+jobs*league_rules["quest"][1]
            league_scores[k] = league_scores.get(k,0)+gain
            xp = league_xp.get(k,0)+jobs*22+runs*35
            while xp >= 50+10*level:
                xp -= 50+10*level
                level += 1
            league_xp[k] = xp
            league_levels[k] = level
            league_jobs[k] = league_jobs.get(k,0)+jobs
            league_runs[k] = league_runs.get(k,0)+runs
            upgrade = kit<4 and league_jobs[k]+league_runs[k]>=6*(kit+1)
            if upgrade:
                league_gear[k] = kit+1
            reports.append((k,runs,jobs,upgrade))
        renpy.random.shuffle(reports)
        after = league_order()
        if before.index("nyra")<before.index("tessa") and after.index("nyra")>after.index("tessa"):
            reports.sort(key=lambda event:event[0]!="tessa")
        league_news[:0] = reports[:2]
        del league_news[6:]

    def campus_report(event):
        if isinstance(event,str):
            return event
        key,runs,jobs,upgrade = event
        if key=="nyra":
            return _("Найра поднялась с {}-го на {}-е место!").format(runs,jobs)
        name = renpy.translate_string(campus_cast[key][0])
        if upgrade:
            return _("{} сменила снаряжение. Теперь у неё комплект «{}».").format(name,campus_equipment(key))
        return _("{} · зачисток за день — {}, контрактов — {}.").format(name,runs,jobs)

    def campus_place(k):
        return league_rooms[(tuple(campus_cast).index(k)+calendar_elapsed_days()+game_calendar["hour"]//4)%len(league_rooms)]

screen campus_board():
    default fresh = False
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
                hbox:
                    spacing 24
                    textbutton _("Вся академия") id "league_all" style "modal_action_button" selected (not fresh) action SetScreenVariable("fresh",False)
                    textbutton _("Первый курс") id "league_fresh" style "modal_action_button" selected fresh action SetScreenVariable("fresh",True)
                text _("Место Найры за неделю · {} из {}").format(league_order(fresh).index("nyra")+1,len(league_order(fresh))) size 38 color "#ffce68"
                text _("Тесса · {}").format(rival_line()) size 32 color "#ffadca"
                $ weekly_rows = league_table(fresh)
                for i,key in enumerate(league_order(fresh)):
                    $ entry = weekly_rows[i]
                    text _("{}. {}  ·  ур. {}  ·  {} очк.").format(i+1,entry[0],campus_level(key),entry[1]) size 34 color ("#ffce68" if key=="nyra" else "#ffadca" if key=="tessa" else "#eddfff")
                text _("Подготовка к вылазкам") size 40 color "#ffdc8e"
                for hint in chapter_preparation:
                    text renpy.translate_string(hint) size 31 color "#edddff"
                text _("Новости и знакомые") size 42 color "#ffdc8e"
                for line in league_news:
                    text campus_report(line) size 30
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
                            text "{} · {} · ур. {} · {}".format(row[0],row[1],campus_level(key),location_database[campus_place(key)]["name"]) size 34 color "#a8ddff"
                            text (row[2]+" · "+row[3]) size 30
                for week,table in sorted((freshman_archive if fresh else league_archive).items(),reverse=True):
                    text _("Неделя [week]") size 40 color "#ffdc8e"
                    for i,entry in enumerate(table):
                        text "{}. {} · {}".format(i+1,*entry) size 28

label campus_duel:
    if league_duel_day == calendar_elapsed_days() or not squad_editable():
        jump academy_location
    $ league_duel_day = calendar_elapsed_days()
    $ rival = ("velta","roka","tessa")[league_duel_day%3]
    $ rival_name = campus_cast[rival][0]
    show expression character_sprite(rival) as campus_rival at partner_position, sprite_idle
    if rival=="tessa":
        show nyra deadpan at nyra_courtyard_position, sprite_idle
        $ taunt = rival_line()
        "[rival_name]" "[taunt]" (show_portrait=character_portrait(rival))
        show nyra ready
    $ rival_move = renpy.random.randrange(3)
    $ rival_hint = (_("Соперница низко опускает щит."),_("Соперница заносит меч над головой."),_("Соперница поднимает щит к лицу."))[rival_move]
    "[rival_name]" "Давай до первого касания. Кто проиграет, тот завтра просит реванш!" (show_portrait=character_portrait(rival))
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
        "[rival_name]" "Ладно, это было красиво. Только не показывай остальным, как ты это сделала!" (show_portrait=character_portrait(rival))
    else:
        $ league_scores[rival] = league_scores.get(rival,0)+3
        "[rival_name]" "Ты следила за клинком, а надо было за руками. Завтра ещё раз?" (show_portrait=character_portrait(rival))
    if rival=="tessa":
        hide nyra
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
            text _("Комплект · {}").format(campus_equipment(student)) size 32 color "#ffdc8e"
            text _("Зачистки · {}   Контракты · {}").format(league_runs.get(student,0),league_jobs.get(student,0)) size 30
            if student=="tessa":
                text rival_line() size 30 color "#ffadca"
            textbutton _("Сменить позу") style "modal_action_button" action ToggleScreenVariable("focused")

translate english strings:
    old "Сменить позу"
    new "Change pose"

define chapter_preparation = (
    _("Ур. 1–3 · Обучение — стартовое снаряжение"),
    _("Ур. 3–5 · Начальная пещера — обычная броня"),
    _("Ур. 5–7 · Каменный страж — полный обычный комплект"),
    _("Ур. 7–10 · Паучье гнездо — необычный комплект"),
    _("Ур. 10–13 · Чёрный хвост — улучшенная необычная броня"),
    _("Ур. 14–17 · Вишап — редкий комплект. Рейс можно отложить."),
)

translate english strings:
    old "Серебряный дозор"
    new "Silver Watch"
    old "Стальной рассвет"
    new "Steel Dawn"
    old "Золотой грифон"
    new "Golden Griffin"
    old "Найра, я оставила тебе конфету на первой строчке. Дотянешься?"
    new "Nyra, I left you a sweet at the top of the board. Can you reach it?"
    old "Обошла меня? Вот зря я вчера показала тебе свой выпад."
    new "You passed me? I knew I shouldn't have shown you that lunge yesterday."
    old "{} сменила снаряжение. Теперь у неё комплект «{}»."
    new "{} switched to the {} set."
    old "{} · зачисток за день — {}, контрактов — {}."
    new "{} · Dungeons cleared today — {}, contracts — {}."
    old "Найра поднялась с {}-го на {}-е место!"
    new "Nyra climbed from #{} to #{}!"
    old "Вся академия"
    new "Academy"
    old "Первый курс"
    new "First years"
    old "Место Найры за неделю · {} из {}"
    new "Nyra’s weekly rank · {} of {}"
    old "Тесса · {}"
    new "Tessa · {}"
    old "{}. {}  ·  ур. {}  ·  {} очк."
    new "{}. {}  ·  Lv. {}  ·  {} pts"
    old "Комплект · {}"
    new "Gear set · {}"
    old "Зачистки · {}   Контракты · {}"
    new "Clears · {}   Contracts · {}"
    old "Подготовка к вылазкам"
    new "Expedition guide"
    old "Ур. 1–3 · Обучение — стартовое снаряжение"
    new "Lv. 1–3 · Training — starting gear"
    old "Ур. 3–5 · Начальная пещера — обычная броня"
    new "Lv. 3–5 · Starter cave — common armor"
    old "Ур. 5–7 · Каменный страж — полный обычный комплект"
    new "Lv. 5–7 · Stone Guardian — full common set"
    old "Ур. 7–10 · Паучье гнездо — необычный комплект"
    new "Lv. 7–10 · Spider nest — uncommon set"
    old "Ур. 10–13 · Чёрный хвост — улучшенная необычная броня"
    new "Lv. 10–13 · Blacktail — upgraded uncommon armor"
    old "Ур. 14–17 · Вишап — редкий комплект. Рейс можно отложить."
    new "Lv. 14–17 · Vishap — rare set. You can take a later bus."
