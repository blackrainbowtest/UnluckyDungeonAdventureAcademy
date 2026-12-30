init 30 python:
    after_class_scenes["six"] = ("academy_guild", 14, _("Вейла · Шестой след"), lambda: True)

label after_six:
    show orren neutral at partner_position
    orren "Один конец верёвки нашёл у пролома. На втором кто-то завязал узел из моих уроков."
    hide orren
    show sorenna neutral at partner_position
    sorenna "Шестой не провалился. Шаги обратно глубже на два пальца."
    veyla "Он кого-то несёт. Оррен, сними защиту с ворот!"
    orren "Уже. Двое на носилках. Один всю дорогу извинялся, что опоздал на зачёт."
    sorenna "Пусть зайдёт, когда встанет. Будет показывать младшим, как идти с грузом."
    veyla "А мне как раз нужен помощник. Он на ходу удержал щит над раненым."
    return

