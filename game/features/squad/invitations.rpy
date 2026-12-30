default chapter_invited = set()

init python:
    def chapter_restore_members():
        for key in companion_roles:
            companion_progress.setdefault(key, dict(level=1, exp=0, free_points=6, assigned={}))
            character_skill_points.setdefault(key, 1)
    config.after_load_callbacks.append(chapter_restore_members)

    def chapter_eligible(key):
        if key in chapter_invited or not squad_editable():
            return False
        if key == "riot":
            return bus_day > 5 and bool(bus_training) and character_current_room(key) == "gym"
        if key == "lirissa":
            return (lirissa_letter_stage >= 3 and character_friendship(key) >= character_friend_threshold
                    and character_current_room(key) == "academy_classroom")
        return False

    def chapter_invite_actions(location, activities):
        for key, room in (("riot","gym"), ("lirissa","academy_classroom")):
            if location == room and chapter_eligible(key):
                title = _("Пригласить Риот") if key=="riot" else _("Пригласить Лириссу")
                activities.append(("invite_"+key, title, Jump("invite_"+key)))

    def chapter_accept(key, slot):
        if not chapter_eligible(key) or type(slot) is not int or not 0 <= slot < len(squad_members):
            return False
        chapter_invited.add(key)
        nyra_meet_character(key)
        squad_assign(slot, key)
        return key in squad_members

label invite_riot:
    if world_state["current_location"] != "gym" or not chapter_eligible("riot"):
        jump academy_location
    $ exit_scene_sprites()
    show bus_riot playful at partner_position
    window auto
    riot "Сестрёнка, ты опять прикрываешь левый бок локтем. Хочешь, я прикрою его из карабина?"
    if bus_day > 9:
        if bus_flags.get("trust"):
            riot "На крыше ты доверила мне вести. Теперь я за тобой."
        else:
            show bus_riot worried
            riot "Только договоримся. Больше никаких спрятанных списков."
    call chapter_pick_slot("riot")
    if _return:
        show bus_riot happy
        riot "Два стука — пригнись. Третий не жди!"
    else:
        riot "Ладно. Буду здесь до семи. Рекорд сам себя не побьёт."
    hide bus_riot
    jump academy_location

label invite_lirissa:
    if world_state["current_location"] != "academy_classroom" or not chapter_eligible("lirissa"):
        jump academy_location
    $ exit_scene_sprites()
    show lirissa thinking at partner_position
    window auto
    lirissa "После семи печатей ты всё ещё хочешь моих заданий?"
    nyra "На этот раз приглашаю вас за парту. В последний ряд. С ледяным щитом."
    call chapter_pick_slot("lirissa")
    if _return:
        show lirissa smile
        lirissa "Практика на выезде. На время урока магии я возвращаюсь в класс."
    else:
        lirissa "Зайди на перемене. И продумай построение."
    hide lirissa
    jump academy_location

label chapter_pick_slot(candidate):
    menu:
        "Пригласить в отряд" if None in squad_members:
            $ chapter_slot = squad_members.index(None)
        "Выбрать, кого заменить" if None not in squad_members:
            $ chapter_slot = renpy.display_menu([(squad_display_name(k),i) for i,k in enumerate(squad_members)] + [(_("Отмена"),-1)])
        "В другой раз":
            return False
    return chapter_accept(candidate, chapter_slot)
