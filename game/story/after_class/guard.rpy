init 30 python:
    after_class_scenes["guard"] = ("main_gate", 10, _("Ривен · Нарушители"), lambda: True)

label after_guard:
    show bus_riven neutral at partner_position
    gate_guard "Прыжок на крышу транспорта. Два нарушения. У каждой." id after_guard_6509667d
    riven "Старшая держала трос. Младшая не дала ему снести вам голову." id after_guard_a318e0dc
    gate_guard "Именно поэтому я пишу карандашом. Как фамилия?" id after_guard_cfa461cf
    riven "Моя? Впишите меня. Я отдал приказ." id after_guard_de228af2
    if bus_flags.get("trust"):
        gate_guard "А вести погоню младшей кто разрешил?" id after_guard_ac2dbb6c
        nyra "Я. И ещё раз разрешу."
    else:
        nyra "За срезанный поворот распишусь сама. Сестра там чуть не упала."
    "Стражник переворачивает лист. На обороте заявка на два страховочных пояса."
    return
