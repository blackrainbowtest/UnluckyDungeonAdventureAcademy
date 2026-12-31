default web_stage = None
default web_day = -1
default web_reminded = False
default web_book_received = False
default web_equipment = {}
default web_joined = ()

label web_invitation:
    $ world_state["current_location"] = "academy_guild"
    $ web_stage = "board"
    liriel "Найра, ты на карте три креста поставила. Мне троих искать?" id web_invitation_8860b2fd
    nyra "Три узла. Дёрнешь за нижний — и вся паутина у тебя на голове." id web_invitation_373034cb
    liriel "Вот. А первый отряд уже точит топоры. Опережай их. На доске — «Нить за серебролистом»." id web_invitation_18ce9c06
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
    liriel "Смоляной факел. Если враг загорится, два хода будет терять здоровье и бить на десятую часть слабее." id web_accept_2c3e18d8
    "Выбери факел в основном оружии и нажми «Экипировать». Зелёная стрелка показывает прибавку, красная — потерю." id web_accept_1cdaf501
    call screen web_dressing("nyra","gear_guild_torch")
    liriel "Одна не пойдёшь. Момо и Аурелия уже у меня были. Встреть их после уроков в коридоре и приходите втроём." id web_accept_072a5065
    liriel "А теперь загляни в общежитие. Кажется, Аурелия несла туда половину библиотеки."
    jump academy_location

label web_book_gift:
    $ web_book_received = True
    $ web_stage = "books"
    show aurelia warm_smile at partner_position
    aurelia "Подержи! Я уже расставила тебе книги в комнате. А эту… можно я иногда буду за ней заходить?" id web_book_gift_b398d783
    nyra "«Чуткая нить». Здесь на полях крошечные паучки в сапогах!"
    aurelia "Я их в детстве рисовала. Поставь на полку у себя, ладно? А то я опять заберу её домой и так и не зайду." id web_book_gift_c2a74b42
    hide aurelia
    return

label web_brief:
    if not web_issue("gear_guild_guard") or not web_issue("gear_guild_fists"):
        liriel "Освободите место для щита и перчаток и подойдите ещё раз."
        jump academy_location
    $ web_stage = "hunt"
    $ inventory_gain_gold(beginner_forest_fare)
    liriel "Разрешение подписала. Двадцать монет на автобус. Аурелия, держи щит. Момо… ты хоть на минуту можешь разжать кулаки? Перчатки примерим." id web_brief_e2e62f45
    "Отряд → портрет → Экипировка. Аурелии дай щит в свободную руку, Момо — перчатки вместо основного оружия." id web_brief_9a4d6735
    call screen web_dressing("aurelia","gear_guild_guard")
    call screen web_dressing("momo","gear_guild_fists")
    "В «Развитии» попробуй усилить атаку и скорость Момо. До сохранения «−» отменяет «+». Очко навыка добавляет 2 п. п. к шансу." id web_brief_1a2b4438
    call screen member_growth("momo",lesson=True)
    liriel "За чьим щитом вы обе спрячетесь? Вот её и ставь впереди. Там защита выше на 3, магическая — на 1. В центре обе атаки сильнее на 2." id web_brief_f6b3c784
    "Выбери портрет, затем клетку. В тылу за ход возвращается по 3 HP и MP. Скорость и уклонение выше на 2." id web_brief_16204631
    call screen web_arrange
    liriel "За ручьём в Лесу новичков — логово. На остановку через главные ворота, рейсы с шести утра до десяти вечера. И верните мне всех троих." id web_brief_e5ed8896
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
    if spider_pact:
        liriel "За ночь по тропе прошли три каравана. Ни одной укушенной лошади. Можешь объяснить, почему у меня в журнале подпись паука?"
        nyra "Могу. А вы объясните, почему она звенит?"
    else:
        liriel "Тропа открыта. Трое ушли, трое вернулись… Найра, поднеси глаз королевы к свету. Видишь? Там весь зал." id web_report_89b65433
    nyra "Тогда я официально ухожу отмывать волосы."
    liriel "Официально разрешаю. Награда в сумке, а до конца дня никаких поручений."
    liriel "А если захочешь узнать, почему на нашей доске пять конвертов без адреса… Загляни в «Личные дела». Только по собственному желанию."
    jump academy_location
