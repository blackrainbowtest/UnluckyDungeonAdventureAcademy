# Only peers with a relationship profile award friendship. Faculty without
# a profile have their own dialogue pool, never an implicit contact record.
default room_faculty_read = {}
default room_faculty_last = {}
default personal_stories_heard = set()

define room_faculty_topics = {
    "cael": (
        (_("Чужая подпись"), _("На полях карты кто-то написал «тут тепло». Стереть?"), _("Оставим. Вдруг там ночуют путники?"), _("Перепишем внизу, чтобы не мешало."), _("Там пекарня. Хозяйка до сих пор топит вторую печь для тех, кто приходит с перевала."), _("Попробуй. Только сохрани почерк. Это моя первая карта, и мне было шесть.")),
        (_("Дыра в щите"), _("На парадном щите у ворот отверстие. Кто его оставил?"), _("Лучник?"), _("Тот, кому пришлось в нём идти?"), _("Тоже так думал. Потом нашёл счёт от кузнеца за сверление."), _("Верно. Знаменосец был на голову ниже меня. Наконец-то он увидел, куда ведёт колонну.")),
        (_("Старый колокол"), _("В летописи день битвы начинается трижды. Как думаешь, почему?"), _("Три деревни вели записи?"), _("Кто-то уснул на посту?"), _("Да. И в каждой деревне был свой рассвет за горой. Пойдём, покажу на карте."), _("И такое бывало. Но на этот раз виноваты три звонаря и одна очень высокая гора.")),
    ),
    "tideborn": (
        (_("Первая команда"), _("Новобранец застыл посреди строя. Что крикнешь?"), _("Назову по имени."), _("«Шагом марш!»"), _("Правильно. Я однажды услышал своё имя сквозь грохот сотни щитов. До сих пор помню голос."), _("Уже кричали. Он решил, что приказ всем остальным. Сначала добейся, чтобы он тебя увидел.")),
        (_("Вмятина"), _("Оружейник третий год просит выправить край моего щита. Как думаешь, почему я отказываюсь?"), _("Так удобнее упирать в землю?"), _("Память о сражении?"), _("Теперь да. А появилась выемка, когда Серафина училась махать молотом."), _("О первом уроке Серафины в кузнице. Щит я тогда держал. Смелее поступка за мной не числится.")),
        (_("Тихий строй"), _("Слышишь, у кого звенит пряжка?"), _("У вас, капитан."), _("Можно пройти вдоль шеренги?"), _("Хороший слух. А теперь скажи, кто из вас привязал к ней колокольчик."), _("Разрешаю. Начни с меня. Я с утра пытаюсь понять, где звенит.")),
    ),
    "vyrazitha": (
        (_("Полевой дневник"), _("Лист вырвало ветром. На нём было «три минуты с каждой стороны». В какой дневник его вклеить?"), _("В кулинарный?"), _("А что на обороте?"), _("Вот и я так решила. А это время, за которое жук переворачивает кладку. Хорошо, что ты спросила!"), _("Рисунок кладки! Спасибо. Ещё немного, и у нас в меню появились бы яйца редкого жука.")),
        (_("Любимый монстр"), _("Я обожаю скаламандр! На гриле, запечённых, варёных, а ещё, а ещё… Ой. Простите, я забылась. На чём мы остановились?"), _("На особенностях питания."), _("На том, как от них спастись."), _("Точно! Записывай. Так, Найра, зачеркни «с розмарином». Это я себе."), _("Спрячься за мной. Судя по тому, как они от меня бегут, это работает.")),
        (_("Ассистент"), _("Пудинг отказывается ползти по учебному лотку. Чем его заманить?"), _("Поставим на финише блюдце компота."), _("Может, у него выходной?"), _("Смотри, как разогнался! Найра, лови блюдце!"), _("Ох. А ведь он единственный у нас преподаёт шесть дней подряд. Ладно, я сама покажу след.")),
    ),
}

init python:
    def room_chat_guests(room):
        if not day_01_completed or momo_morning_stage or squad_battle is not None:
            return []
        guests = []
        if 8 <= game_calendar["hour"] < 21:
            guests.extend(k for k in social_places.get(room,()) if k != "liriel")
            if room=="academy_guild" and web_stage=="done":
                guests.append("embertail")
        if room=="academy_classroom":
            if academy_current_lesson() or not 9 <= game_calendar["hour"] < 15:
                return []
            guests.extend(k for k,subject in (("vyrazitha","monsters"),("tideborn","combat"))
                          if subject in academy_completed_subjects)
        guests.extend(k for k in ("riot","sylviel") if character_current_room(k)==room)
        return [k for k in guests if nyra_character_has_met(k) and room_can_chat(k)]

    def room_can_chat(key):
        if squad_battle is not None or momo_morning_stage:
            return False
        if key in room_faculty_topics:
            return True
        return key in social_topics and character_can_act(key,"chat") and not character_visit_is_busy(key)

    def room_topic_indices(key):
        if key not in room_faculty_topics:
            return social_remaining(key)
        return [i for i in range(len(room_faculty_topics[key]))
                if i not in room_faculty_read.get(key, set()) and i != room_faculty_last.get(key)]

    def room_topic_answer(key,index,answer):
        if key in room_faculty_topics:
            used = room_faculty_read.get(key,set()) | {index}
            room_faculty_read[key] = set() if len(used)==len(room_faculty_topics[key]) else used
            room_faculty_last[key] = index
            return True
        state = dict(topic=index)
        social_answer(key,state,answer)
        return "bond" if state.get("bond") else bool(state.get("reply"))

label room_chat_choose:
    $ room_guests = room_chat_guests(world_state["current_location"])
    if room_guests:
        $ nearby_guest = renpy.display_menu([(character_name(k), k) for k in room_guests] + [(_("Назад"), "back")])
        if nearby_guest in room_guests:
            if character_has_sprite(nearby_guest,"neutral"):
                $ renpy.show((nearby_guest,"neutral"), at_list=[partner_position])
            call room_conversation(nearby_guest) from nearby_conversation
            $ renpy.hide(nearby_guest)
    jump academy_location

label room_conversation(who):
    if not room_can_chat(who):
        return False
    $ room_rows = room_faculty_topics[who] if who in room_faculty_topics else social_topics[who]
    $ room_index = renpy.display_menu([(renpy.translate_string(room_rows[i][0]),i) for i in reversed(room_topic_indices(who))] + [(_("Назад"), "back")])
    if room_index == "back":
        return False
    $ room_line = room_rows[room_index]
    $ room_speaker = character_registry[who]["character"]
    window auto
    room_speaker "[room_line[1]!t]"
    $ room_order = renpy.random.choice(((0,1),(1,0)))
    $ room_first,room_second = (room_line[2+i] for i in room_order)
    menu (question=renpy.translate_string(room_line[1]), question_speaker=character_name(who), question_portrait=character_portrait(who)):
        "[room_first!t]":
            $ room_answer = room_order[0]
        "[room_second!t]":
            $ room_answer = room_order[1]
    $ room_done = room_topic_answer(who,room_index,room_answer)
    $ room_reply = room_line[4+room_answer]
    room_speaker "[room_reply!t]"
    return room_done

translate english strings:
    old "Кто рядом"
    new "Who's here"
    old "Выбрать тему разговора"
    new "Choose a conversation topic"
    old "Спросить о допуске"
    new "Ask about clearance"
