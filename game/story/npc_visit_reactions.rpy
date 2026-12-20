define character_profile_reactions = {
    "momo": _("Эй, ты чего застыла? У меня варенье на носу?"),
    "aurelia": _("Найра, ты так внимательно смотришь. Ты хотела что-то спросить?"),
    "ironclad": _("Эй, Найра, очнись. Над моим плечом рецепт сам собой не появится."),
}

define character_busy_reactions = {
    "momo": (_("Извини, я уже занята. Давай поболтаем позже?"),
             _("Ты опять здесь? Дай мне хоть допить чай."),
             _("Я уже взялась за свои дела. Загляни потом, ладно?")),
    "aurelia": (_("Прости, Найра. Мне уже нужно идти."),
                _("Давай продолжим в другой раз. Я обещала кое-кому помочь."),
                _("Извини, сейчас не получится поговорить. Увидимся позже.")),
    "ironclad": (_("Поговорили, теперь дай мне закончить работу."),
                 _("Потом, Найра. Заготовка уже остывает."),
                 _("Извини, сегодня я занята у горна.")),
}

label character_visit_profile(npc_id):
    call screen character_profile(npc_id, in_visit=True)
    $ profile_visit_result = _return
    if character_visit_count(npc_id, "profile", advance=True) % 3 == 0:
        call character_visit_remark(npc_id, character_profile_reactions[npc_id]) from character_after_profile_remark
    return profile_visit_result

label character_visit_busy(npc_id):
    $ busy_options = character_busy_reactions[npc_id]
    $ busy_index = character_visit_count(npc_id, "busy", advance=True) - 1
    call character_visit_remark(npc_id, busy_options[busy_index % len(busy_options)]) from character_after_busy_remark
    return

label character_visit_remark(npc_id, remark):
    window auto
    if npc_id == "momo":
        day01_momo "[remark!t]"
    elif npc_id == "aurelia":
        day_02_aurelia "[remark!t]"
    else:
        ironclad "[remark!t]"
    return
