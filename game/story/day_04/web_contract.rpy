default web_stage = None
default web_day = -1
default web_reminded = False
default web_book_received = False
default web_equipment = {}
default web_joined = ()

label web_invitation:
    $ world_state["current_location"] = "academy_guild"
    $ web_stage = "board"
    liriel "Когда ты вернулась с серебролистом, я заметила на карте три маленьких крестика. Это где паутина?"
    nyra "Где её крепления. Если срезать нижнюю нить, вся сеть свалится прямо на тропу."
    liriel "Вот за эту смекалку я и хочу поручить тебе зачистку. На доске ищи «Нить за серебролистом»."
    nyra "Не то чтобы я горела желанием отмывать паутину с волос…"
    liriel "Гореть будет кое-что другое. Бери контракт, покажу."
    hide liriel
    show screen academy_quests(board="guild_board")
    jump academy_location

init python:
    def web_issue(key):
        if key not in web_equipment:
            data = power_generate(key,"quest",quality=80)
            if not data or not inventory_add(key,instance=data):
                return False
            web_equipment[key] = equipment_serial
        return True

    def web_invite():
        global squad_members, web_joined
        members = list(squad_members)
        for key in ("momo","aurelia"):
            if key not in members:
                members[members.index(None)] = key
                if key not in web_joined:
                    web_joined += (key,)
        squad_members = tuple(members)

    def web_release():
        global squad_members, web_joined
        for key in web_joined:
            if character_friendship(key)<60:
                squad_equipped.pop(key,None)
        squad_members = tuple(None if key in web_joined and character_friendship(key)<60 else key for key in squad_members)
        web_joined = ()

screen web_dressing(owner,key):
    modal True
    zorder 155
    default sheet = {"equipment_slot":item_database[key]["slot"],"equipment_selected":web_equipment[key]}
    $ equipped = equipment_loadout(owner).get(item_database[key]["slot"]) == web_equipment[key]
    $ tip = _("Готово") if equipped else _("Выбери предмет и нажми «Экипировать»")
    key "game_menu" action Return()
    use nyra_player_panel(squad_display_name(owner)+" · "+forge_item_name(key),_("Закрыть"),Return(),(2100,1240)):
        text tip xalign .5 ypos 138 size 32 color "#FFD992"
        use nyra_equipment_contents(sheet,2100,1240,owner)

label web_accept:
    if not quest_can_accept("guild_web_nest"):
        jump academy_location
    if not web_issue("gear_guild_torch"):
        nyra "Нужно освободить место под факел и вернуться к доске."
        jump academy_location
    $ quest_accept("guild_web_nest")
    $ quest_track("guild_web_nest")
    $ web_stage = "evening"
    $ web_day = calendar_elapsed_days()
    show liriel greeting at partner_position
    liriel "Держи смоляной факел. Обычный, зато при удачном ударе поджигает цель. Два хода она теряет здоровье и бьёт на десятую часть слабее."
    liriel "В экипировке открой основное оружие. Выбери факел справа и надень. Зелёная стрелка покажет, что выиграешь, красная — что потеряешь."
    call screen web_dressing("nyra","gear_guild_torch")
    liriel "Момо и Аурелия уже согласились помочь. После занятий встретьтесь в коридоре и все вместе зайдите ко мне."
    liriel "А теперь загляни в общежитие. Кажется, Аурелия несла туда половину библиотеки."
    jump academy_location

label web_book_gift:
    $ web_book_received = True
    $ web_stage = "books"
    show aurelia warm_smile at partner_position
    aurelia "Лови! Я оставила тебе на полке несколько книг. А эту чуть не унесла обратно."
    nyra "«Чуткая нить». Здесь на полях крошечные паучки в сапогах!"
    aurelia "Чтобы не забыть, сколько пар им понадобится. Поставь книгу на полку в комнате, когда будет минутка."
    hide aurelia
    return

label web_brief:
    if not web_issue("gear_guild_guard") or not web_issue("gear_guild_fists"):
        liriel "Освободите место для щита и перчаток и подойдите ещё раз."
        jump academy_location
    $ web_stage = "hunt"
    $ inventory_gain_gold(beginner_forest_fare)
    liriel "Разрешение подписано. Вот двадцать монет на автобус. Аурелии — щит, Момо — боевые перчатки."
    liriel "Открой «Отряд», выбери портрет и «Экипировка». Щит идёт в дополнительную руку. Боевые перчатки занимают слот основного оружия."
    call screen web_dressing("aurelia","gear_guild_guard")
    call screen web_dressing("momo","gear_guild_fists")
    liriel "В «Развитии» плюс добавляет очко, минус отменяет выбор до сохранения. Для Момо полезны атака и скорость. На вкладке навыков каждое очко даёт два процентных пункта к шансу."
    call screen member_growth("momo",lesson=True)
    liriel "Поставь бойца со щитом впереди. Там +3 к защите и +1 к магической защите. В середине обе атаки сильнее на 2."
    liriel "На задней линии лекарь восстанавливает по 3 HP и MP за ход. Там же +2 к скорости и уклонению. Выбери портрет, потом клетку."
    call screen web_arrange
    liriel "Через главные ворота на остановку. Автобус ходит с шести утра до десяти вечера. В Лесу новичков ищите логово за ручьём."
    jump academy_location

screen web_arrange():
    modal True
    zorder 150
    key "game_menu" action Return()
    use nyra_player_panel(_("Отряд · расстановка"),_("Готово"),Return(),(2100,1240)):
        use nyra_squad_contents(2100,1240)

label web_report:
    $ quest_claim("guild_web_nest")
    if not quest_completed("guild_web_nest"):
        liriel "Освободи в сумке место для зелий. Я придержу награду."
        jump academy_location
    $ web_stage = "done"
    $ bus_queue()
    $ liriel_farewell_pending = False
    $ web_bond = min(5,100-character_friendship("liriel"))
    $ player_contacts.setdefault("liriel",{})["friendship"] = character_friendship("liriel")+web_bond
    $ achievement_event("friendship","liriel")
    show screen character_relationship_change(web_bond)
    liriel "Глаз королевы… Смотри, в нём отражается весь зал. А для меня главное, что на тропе больше нет ловушек. Спасибо, Найра."
    nyra "Тогда я официально ухожу отмывать волосы."
    liriel "Официально разрешаю. Награда в сумке, а до конца дня никаких поручений."
    liriel "А если захочешь узнать, почему на нашей доске пять конвертов без адреса… Загляни в «Личные дела». Только по собственному желанию."
    jump academy_location
