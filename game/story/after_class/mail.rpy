init 30 python:
    after_class_scenes["mail"] = ("academy_guild", 12, _("Марта · Почтовая сумка"), lambda: True)

label after_mail:
    show marta warm at partner_position
    marta "Я попросила детей написать вам спасибо. У меня теперь три письма и одна официальная жалоба."
    nyra "На кого?"
    marta "На меня. Я отказываюсь зачислить пса в старшую группу."
    hide marta
    "Из коридора выкатывается игрушечный автобус. Водительское место занято шерстью."
    show til neutral at child_left
    til "Я его пустил за руль. Он знает дорогу домой."
    show nella neutral at child_right
    nella "Он знает дорогу к котлетам. Дом просто по пути."
    til "Когда потолок упал, он побежал за мной. Котлеты на столе были."
    nella "Ладно. Тогда пусть будет старостой."
    hide til
    hide nella
    show nami neutral at child_left
    nami "У него теперь тормоза на всех четырёх колёсах. Покажи, Люнетта."
    show lunetta neutral at child_right
    lunetta "Тормоза покажем потом. Зажмурься."
    "Лиловые фары рисуют на потолке волны."
    nami "Мы ещё до моря не доехали. Я подумала, вдруг ты уедешь раньше."
    lunetta "А теперь ты его тоже видела. Только не говори Тилю, что оно на самом деле синее."
    return

