init 30 python:
    after_class_scenes["duel"] = ("academy_guild", 5, _("Эмбертейл · До первой искры"), lambda: nyra_character_has_met("embertail") and not quest_current("ember_revenge"))

label after_duel:
    show embertail neutral at partner_position
    if not embertail_joined:
        embertail "Ты меня пока не берёшь. А на один поединок пустишь?"
    else:
        embertail "Спорим, выбью клинок за три удара?"
    menu:
        "Позже":
            return "later"
        "Уйти под замах":
            "Клинок вспарывает мешок с мукой. Из белого облака торчит красный бант."
            $ after_class_memory["duel"] = "duck"
        "Принять на гарду":
            "У Найры звенит в ушах. Под ногами вертится отлетевший кусок стали."
            $ after_class_memory["duel"] = "guard"
    show embertail pouting
    embertail "У гарды трещина. Я думала, ещё сезон продержится."
    aurelia "Продержалась. Только сезон, похоже, был мучной."
    embertail "Можешь хоть раз не читать мне нотации?"
    aurelia "Могу. Завтра принесу фартук."
    $ quest_begin_story("ember_revenge", track=False)
    embertail "Найди два куска меди для гарды. В кузне соберём пару мечей. Второй тебе. Надо же мне с кем-то брать реванш."
    return

