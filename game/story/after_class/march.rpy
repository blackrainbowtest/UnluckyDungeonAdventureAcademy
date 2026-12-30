init 30 python:
    after_class_scenes["march"] = ("academy_courtyard", 7, _("Каэл · Шаг назад"), lambda: True)

label after_march:
    show cael map at partner_position
    cael "Здесь проходила наша линия. Сотри её."
    nyra "Почему? Это же карта победы."
    cael "Картограф провёл черту прямо через наш лазарет."
    hide cael
    show tideborn command at partner_position
    tideborn "Я тогда велел отступить на двадцать шагов. Каэл отказался."
    nyra "И что вы сделали?"
    show tideborn approving
    tideborn "Пересчитал носилки. Приказал отступить на сорок."
    cael "Тогда впервые за войну он попросил меня проверить расчёты."
    return

