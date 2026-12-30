init 30 python:
    after_class_scenes["key"] = ("dormitory_5_kitchen", 6, _("Момо · Полночь"), lambda: "promise" in after_class_seen)

label after_key:
    show momo worried at partner_position
    if after_class_memory["key"] == "joke":
        momo "Обыск закончен. Нашла две крошки. Третью оставила тебе."
    elif after_class_memory["key"] == "kind":
        "Момо дважды стучит ложкой по чашке. Найра отвечает. Хвост Момо перестаёт дрожать."
        momo "Работает даже днём."
    else:
        momo "Ключ теперь у дежурной. Если пропадёшь, я приду вместе с ней."
        nyra "Тогда записывай. Ей чай с сахаром?"
    return

