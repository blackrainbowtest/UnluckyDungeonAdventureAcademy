init 30 python:
    after_class_scenes["ice"] = ("academy_hall", 5, _("Лирисса · Сдать лёд"), lambda: True)

label after_ice:
    show lirissa thinking at partner_position
    lirissa "Я просила заморозить каплю. С какой целью вы прихватили и стол?"
    nyra "Чтобы капля не убежала."
    "Найра вынимает изо льда тонкую полую сферу. Внутри перекатывается вода."
    show lirissa smile
    lirissa "Дайте сюда. Так я охлаждаю чай, когда не хочу разбавлять его водой."
    nyra "Ставите зачёт?"
    lirissa "Ставлю чайник. А вы покажете мне, как сделали шов."
    return

