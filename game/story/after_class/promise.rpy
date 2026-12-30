init 30 python:
    after_class_scenes["promise"] = ("dormitory_5_corridor", 5, _("Момо · Запасной ключ"), lambda: True)

label after_promise:
    show momo worried at partner_position
    momo "Если тебя к полуночи нет, я открываю комнату запасным ключом. Договорились?"
    menu:
        "А тайник с печеньем тоже обыщешь?":
            $ after_class_memory["key"] = "joke"
            momo "С особой тщательностью. Вдруг тебя там держат."
        "Тебе страшно одной? Давай я постучу, как вернусь.":
            $ after_class_memory["key"] = "kind"
            momo "Дважды. Один раз у меня по ночам стучит батарея."
        "Откуда у тебя ключ от моей комнаты?":
            $ after_class_memory["key"] = "doubt"
            "Момо кладёт ключ на пол между ними."
            momo "Сама дала. В ту ночь, когда боялась проспать первый урок."
    return

