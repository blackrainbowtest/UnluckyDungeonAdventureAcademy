init 30 python:
    after_class_scenes["ink"] = ("academy_hall", 8, _("Директор · Чернила"), lambda: True)

label after_ink:
    show director neutral at partner_position
    academy_director "В старом отчёте смена числится уволенной. Так их семьям не полагалось ни монеты."
    liriel "И каждый год мы брали с них пошлину за розыск. Вот квитанции."
    academy_director "Кто подписал продление?"
    liriel "В этом году я. В прошлом — вы."
    "Директор поднимает перо. Лириэль пододвигает к ней второй стул."
    academy_director "Начнём с самой первой семьи. Ты пишешь, я иду к ним лично."
    if bus_day > 14:
        liriel "Первый ответ пришёл сегодня. Они просят вписать ещё одного человека. Кондуктора."
    return

