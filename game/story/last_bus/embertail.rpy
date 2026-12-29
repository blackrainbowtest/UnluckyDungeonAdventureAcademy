default embertail_joined = False

label embertail_visit:
    if world_state["current_location"] != "academy_guild" or web_stage != "done" or embertail_joined or not squad_editable():
        jump academy_location
    $ exit_scene_sprites()
    show nyra neutral at nyra_courtyard_position
    show embertail neutral at partner_position
    window auto
    if not nyra_character_has_met("embertail"):
        $ nyra_meet_character("embertail")
        embertail "Ты Найра? Скажи, что у той паучихи была сестра." id ember_sister
        nyra "А ты, прости, из родни?" id ember_relative
        show embertail pouting
        embertail "Я три дня точила меч! Прихожу, а на доске — «Выполнено»!" id ember_late
        nyra "Там ещё жуки у сторожки…" id ember_beetles
        embertail "Сама иди к жукам!" id ember_flare
        "На конце хвоста вспыхивает искра. Найра машинально прикрывает ладонью розовый бант." id ember_bow
        show embertail neutral
        embertail "…Спасибо. Я Эмбертейл. Слушай, если попадётся кто покрупнее, возьмёшь меня?" id ember_offer
    else:
        embertail "Ну? Нашла кого-нибудь, кто даст мне сдачи?" id ember_again
    menu:
        "Взять Эмбертейл. Первый удар по моему сигналу.":
            embertail "А если он на нас бросится?" id ember_rush
            nyra "Считай, что это сигнал." id ember_signal
            $ embertail_joined = True
            $ companion_progress.setdefault("embertail", dict(level=1, exp=0, free_points=6, assigned={}))
            $ character_skill_points.setdefault("embertail", 1)
            $ companion_gain(("embertail",), max(0, player_exp_for_level(player["level"]) - companion_progress["embertail"]["exp"]))
            $ squad_unspent_levels["embertail"] = 0
            $ character_change_friendship("embertail", "recruit", max(0, character_friend_threshold-character_friendship("embertail")))
            if "embertail" not in squad_members and None in squad_members:
                $ squad_assign(squad_members.index(None), "embertail")
            if "embertail" in squad_members:
                embertail "Договорились. Как думаешь, если я его немножко подразню, это считается?" id ember_tease
            else:
                "Эмбертейл доступна в разделе «Отряд». Выбери, кого заменить." id ember_full
        "Пока нет. Встретимся здесь позже.":
            embertail "Ладно. Только если опять придёшь с трофеем без меня, я тебе его в суп накрошу." id ember_wait
    jump academy_location
