init 30 python:
    after_class_scenes["orders"] = ("academy_guild", 12, _("Аурелия · Чья подпись"), lambda: True)

label after_orders:
    show aurelia warm_smile at partner_position
    aurelia "Марта узнала почерк на списке семей. Одна из них платила за моё обучение."
    nyra "Ты ей должна?"
    aurelia "Я думала, что да. Пока не увидела заказ на гончих."
    if bus_flags.get("cult"):
        aurelia "У тебя на руке их нить. Скажи им, что я готова лечить каждого. Даже того, кто отдавал приказ. Но подписывать его не стану."
    else:
        aurelia "Сегодня я отправила ей письмо. Подписалась своим именем. Раньше писала «Ваша благодарная воспитанница»."
    return

