init 30 python:
    after_class_scenes["wheel"] = ("bus_stop", 11, _("Бранн · Запись из кабины"), lambda: True)

label after_wheel:
    show brann neutral at partner_position
    brann "Слышишь дребезг? Я эту монетку под рычаг сам подложил."
    "Бранн проворачивает медный валик. Из раструба вперемешку со скрежетом доносятся голоса."
    hide brann
    show bus_driver neutral at partner_position
    bus_driver "Кто мне в зеркало уши дорисовал? Опять дети с заднего ряда?" id after_wheel_f50461f8
    bus_conductor "Это я. Ты их с утра ни разу не пересчитал." id after_wheel_d3a8c750
    bus_driver "Семеро. Вон у седьмой коса из-под куртки торчит. Уснула?" id after_wheel_9181f33c
    hide bus_driver
    show bus_conductor neutral at partner_position
    bus_conductor "Пускай спит. На конечной разбужу. Обещал, что дам ей объявить остановку." id after_wheel_d2660e3f
    hide bus_conductor
    "Медь тихо щёлкает. Бранн убирает валик в футляр."
    brann "Четырнадцать лет искали последние слова. А мне бы ещё минуту вот этих."
    "Женщина из очереди" "У дочери была такая коса. Можно ещё раз?"
    "Она кладёт ладонь на крышку."
    "Женщина из очереди" "Только до щелчка. Дальше я сама знаю."
    return
