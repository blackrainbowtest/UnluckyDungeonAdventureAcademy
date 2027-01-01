define 6 bus_packs = dict(bus_enemy_packs, vishap=("vishap",))
define -1 bus_episodes = {
    5: ("director_office", _("Пассажир без билета"), _("Наутро после отчёта о пауках зайди к директору в правом корпусе.")),
    6: ("beginner_forest", _("Ветка с видом на заговор"), _("На следующий день после встречи с директором доберись до опушки до закрытия ворот. В засаде можно дождаться 20:00.")),
    7: ("academy_guild", _("Жила под молотом"), _("На следующий день встреть Айронклад у входа в шахту гильдии. Кирка откроет обход.")),
    8: ("academy_guild", _("Плохая работа"), _("Завтра выбери один из двух срочных заказов Лириэль.")),
    9: ("academy_guild", _("Чёрный хвост"), _("На следующий день встреть Риот у стойки гильдии.")),
    10: ("academy_guild", _("Тринадцать минут"), _("Завтра помоги Сильвиэль допросить автобус в гильдии.")),
    11: ("academy_guild", _("Цена зачистки"), _("На следующий день проверь объявление о приюте в гильдии.")),
    12: ("academy_guild", _("Последняя смена"), _("На следующий день отправляйся из гильдии в депо. Вспомни, что удалось узнать в лесу.")),
    13: ("academy_guild", _("Кого ты ждёшь?"), _("На следующий день собери друзей в гильдии. До выезда хватит времени на два дела.")),
    14: ("bus_stop", _("Последний пассажир"), _("Завтра с 06:00 до 22:00 садись в особый рейс на остановке. Подготовься к бою с Вишапом.")),
}

define -1 bus_quests = {"last_bus_"+str(day):dict(title=title,description=desc,category="main",source="story",hidden=True,story_turn_in=True,waypoint=room,waypoint_button="last_bus",objectives=(("episode",room,1),),rewards={"gold":10+day,"xp":day*13}) for day,(room,title,desc) in bus_episodes.items()}

define -1 bus_repair_order = dict(title=_("После звона"), description=_("В гильдии помоги бригаде восстановить повреждённое здание. Принеси медную руду или поработай час."), category="side", source="story", hidden=True, story_turn_in=True, waypoint="academy_guild", waypoint_button="bus_repair", objectives=(("episode","bus_repair",1),), rewards={"gold":20,"xp":25})
init -1 python:
    bus_quests["bus_repair"] = bus_repair_order
    for _sid,_stitle,_sdesc in (
        ("shelter_seats",_("Три пассажира"),_("Рассади игрушечных пассажиров Тиля в приюте напротив гильдии.")),
        ("shelter_bell",_("Звон под полом"),_("Из гильдии зайди в приют. Исследуй мастерскую под спальней и объясни ночной звон.")),
        ("shelter_flower",_("С левой стороны"),_("На остановке выбери лесной рейс с цветком с 06:00 до 22:00. Потом вернись к Люнетте через гильдию.")),
        ("shelter_tools",_("Пустая петля"),_("В гильдии выбери визит в приют и передай Нами сумку Айронклад."))):
        bus_quests[_sid] = dict(title=_stitle,description=_sdesc,category="side",source="story",hidden=True,story_turn_in=True,waypoint="academy_guild",waypoint_button="shelter_visit",objectives=(("episode",_sid,1),),rewards={})

default bus_day = 5
default bus_due = 0
default bus_flags = {}
default bus_loot = []
default bus_training = None
default bus_shower_day = -1

init python:
    def bus_id():
        return "last_bus_"+str(bus_day)

    def bus_queue():
        global bus_due
        bus_due = calendar_elapsed_days() + (0 if bus_flags.pop("dawn",False) else 1)
        if bus_day in bus_episodes:
            quest_begin_story(bus_id())

    def bus_ready():
        return web_stage=="done" and bus_day in bus_episodes and calendar_elapsed_days()>=bus_due

    def director_waiting(key):
        return (key == "last_bus_5" and bus_day == 5 and web_stage == "done"
                and calendar_elapsed_days() < bus_due and bus_flags.get("director_return") == bus_due)

    def bus_damaged_room():
        return "observatory" if bus_flags.get("garden") else "greenhouse"

    def bus_actions(location, activities):
        if "garden" in bus_flags:
            if location == "academy_guild" and not quest_completed("bus_repair"):
                activities.append(("bus_repair", _("Помочь с ремонтом"), Jump("bus_repair")))
            if location in ("greenhouse", "observatory") and academy_location_available(location) and not bus_flags.get("supplies_" + location):
                activities.append(("bus_supplies", _("Забрать материалы"), Jump("bus_supplies")))
        if bus_ready() and location==bus_episodes[bus_day][0] and (bus_day!=14 or forest_bus_running()):
            activities.insert(0,("last_bus",bus_episodes[bus_day][1],Jump("last_bus")))
        if bus_loot and location=="academy_guild":
            activities.append(("bus_loot",_("Забрать добычу"),Function(bus_collect)))
        if location=="gym" and bus_day>5:
            activities.append(("bus_train",_("Тренировка с Риот"),Jump("bus_train")))

    def bus_collect():
        while bus_loot:
            entry = bus_loot[0]
            if isinstance(entry,dict):
                taken = inventory_add(entry["template_id"],instance=entry)
            else:
                taken = inventory_add(entry)
            if not taken:
                renpy.notify(_("Остаток добычи ждёт в гильдии."))
                return
            bus_loot.pop(0)

    def bus_party(guest=None, replacement=None):
        # Only an explicit scene companion can occupy a temporary slot.
        if guest is None:
            return tuple(squad_members)
        return squad_guest_roster(guest, replacement)
