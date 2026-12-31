default rescue_due = {}
default rescue_map = False

define cave_event_chances = (("wounded",5),("trader",3),("altar",5),("vault",3),("packs",4),("elite",5),("student",3),("gold",2),("floor",1))

init python:
    def cave_seed_events(rooms):
        candidates = [r for r in rooms.values() if "route_risk" in r and not r.get("boss") and not r.get("vault")]
        renpy.random.shuffle(candidates)
        placed = set()
        for room in candidates:
            if len(placed)>=2:
                break
            roll = renpy.random.randrange(100)
            for key, chance in cave_event_chances:
                roll -= chance
                if roll < 0:
                    if key not in placed and key not in rescue_due and not (key=="wounded" and rescue_map):
                        room["encounter"] = key
                        placed.add(key)
                    break

    def cave_present_event(room_id):
        room = starter_cave_current_rooms()[room_id]
        if starter_cave_room_enemy(room_id) or starter_cave_state.get("ambush"):
            return None
        return room.pop("encounter", None)

    def cave_bonus(key, n=1):
        if inventory_add(key,n,allow_overflow=True):
            renpy.notify("{} ×{}".format(forge_item_name(key),n))

label cave_incident(kind):
    window auto
    if kind == "wounded":
        "Из-под балки торчит рука. Пальцы нащупывают не рукоять меча, а маленький медный свисток."
        "Авантюрист" "Сломал ногу. Дунул в свисток, а на зов пришли только крысы."
        menu:
            "Дать зелье здоровья" if inventory_has("health_potion"):
                $ inventory_remove("health_potion")
                $ rescue_due[kind] = calendar_elapsed_days()+2
                "Авантюрист" "Уже могу встать. Встретимся в академии, у меня там кое-что для тебя."
            "Проводить до выхода и вернуться за час" if game_calendar["hour"]<23:
                $ calendar_advance_hour()
                $ rescue_due[kind] = calendar_elapsed_days()+2
                "До выхода он храбрится. У самой двери всё-таки берёт Найру под руку."
            "Оставить его":
                nyra "Спрячь свисток. Они уже знают дорогу."
    elif kind == "student":
        "Студентка" "Я метила каждый поворот мелом. Тут уже три моих стрелки. Все смотрят друг на друга."
        menu:
            "Сверить карты и проводить её за час" if game_calendar["hour"]<23:
                $ calendar_advance_hour()
                $ rescue_due[kind] = calendar_elapsed_days()+1
                nyra "Стрелки оставь. Следующая группа хотя бы посмеётся."
            "Указать дорогу и идти дальше":
                nyra "Держись за левую стену до фонаря."
    elif kind == "trader":
        "Торговка" "Поменяю шёлк на хитин. У меня вон колесо развалилось, а зашить его не выходит."
        menu:
            "Обменять два хитина на паучий шёлк" if inventory_has("chitin",2):
                $ inventory_remove("chitin",2)
                $ cave_bonus("spider_silk")
            "Оставить материалы себе":
                pass
    elif kind == "altar":
        "Камень тёплый. На нём выбита цена силы."
        menu:
            "Отдать 5 HP за +3 к атаке Найры до конца вылазки" if player["hp"]>5:
                $ change_player_hp(-5)
                $ starter_cave_run["altar"] = 3
            "Отойти":
                pass
    elif kind == "vault":
        "За решёткой блестит кошель. Пружина у замка подозрительно натянута."
        menu:
            "Потратить отмычку и забрать 24 золотых" if inventory_has("lockpick"):
                $ inventory_remove("lockpick")
                $ inventory_gain_gold(24)
            "Рвануть решётку за 24 золотых. Риск потерять 6 HP — 50%" if player["hp"]>6:
                if renpy.random.randrange(2):
                    $ change_player_hp(-6)
                    nyra "Ай! Так и знала."
                $ inventory_gain_gold(24)
            "Оставить кошель":
                pass
    elif kind == "gold":
        "Под лапами крысы звенят монеты. Ещё миг, и она юркнет в нору."
        call screen cave_gold_dash
        if _return:
            $ inventory_gain_gold(30)
            nyra "Ты свободна. А вы, тридцать блестящих, со мной!"
        else:
            "Последняя монетка со звоном исчезает в щели."
    elif kind == "packs":
        "Крысы теснят летучих мышей к провалу."
        menu:
            "Вмешаться и забрать добычу обеих стай":
                call cave_extra_fight("cave_rat",("cave_bat",)) from cave_pack_duel
            "Дождаться, пока останется один противник":
                call cave_extra_fight("cave_rat",(),10) from cave_pack_survivor
        return _return
    elif kind == "elite":
        "За стеной слышен скрежет. В паутине застрял свёрток с ремесленными материалами."
        menu:
            "Вызвать вожака и его свиту ради шёлка и хитина":
                call cave_extra_fight("venom_spider",("cave_moth","cave_rat")) from cave_elite_duel
                if _return != "victory":
                    return _return
                $ cave_bonus("spider_silk",2)
                $ cave_bonus("chitin",2)
            "Обойти логово":
                pass
    elif kind == "floor":
        "Плита под ногами сдвигается. Под ней целый этаж старых штолен."
        menu:
            "Спуститься в штольни":
                call cave_extra_fight("moss_slug") from cave_hidden_step
                if _return != "victory":
                    return _return
                $ cave_bonus("iron_ore",2)
                menu:
                    "Пройти к нижнему складу":
                        call cave_extra_fight("ember_lizard",("cave_bat",)) from cave_hidden_store
                        if _return != "victory":
                            return _return
                        $ inventory_gain_gold(35)
                        $ cave_bonus("bronze_ingot",2)
                    "Вернуться по лестнице":
                        pass
            "Закрыть плиту":
                pass
    return None

label cave_extra_fight(enemy, escorts=(), initial=None):
    hide nyra
    call dungeon_combat(enemy, starting_hp=initial, difficulty=starter_cave_difficulty(), support=escorts, background_kind="cave", reward_kind="cave") from cave_incident_combat
    return _return

screen cave_gold_dash():
    modal True
    zorder 181
    timer 4.0 action Return(False)
    text _("Поймай крысу, пока она не сбежала!") xalign .5 ypos 140 size 48
    button:
        at cave_rat_dash
        xysize (400,380)
        background Solid("#bc8a1844")
        action Return(True)
        add Transform(enemy_combat_art("cave_rat"),xysize=(370,330),fit="contain",matrixcolor=TintMatrix("#ffdc67"))
        text _("+30 зол.") align (.5,1.0) size 34

transform cave_rat_dash:
    pos (120,720)
    ease 1.4 pos (1120,450)
    ease 1.2 pos (750,900)
    linear 1.4 pos (2480,690)

label rescue_reunion:
    if rescue_due.get("wounded",999999)<=calendar_elapsed_days():
        $ rescue_due.pop("wounded")
        $ rescue_map = True
        "Авантюрист" "Узнала свисток? Держи карту. У входа в Начальную пещеру за третьим камнем я оставил запас руды."
    if rescue_due.get("student",999999)<=calendar_elapsed_days():
        $ rescue_due.pop("student")
        "Студентка" "Сегодня дошла без карты! Вот, купила тебе завтрак. Столовую-то я всегда найду."
        $ cave_bonus("baked_apple")
    return
