define ironclad = Character(_("Айронклад"), image="ironclad")
image ironclad neutral = day01_sprite("ironclad", "neutral", _("Айронклад"), renpy.list_files())

label ironclad_visit:
    window auto
    show ironclad neutral at day01_partner_position
    show screen character_relationship("ironclad")
    if "ironclad" not in player_contacts:
        $ player_contacts["ironclad"] = {"friendship": forge_initial_friendship()}
        $ nyra_meet_character("ironclad")
        ironclad "Айронклад. Я преподаю кузнечное дело. Возьми заготовку обеими руками. По тому, как ты её держишь, я вижу больше, чем по твоим оценкам."
        if character_friendship("ironclad") >= 20:
            ironclad "Хорошая стойка. Видно, что привыкла держать вес. С таким хватом можно начинать."
        else:
            ironclad "Не напрягай плечи. Вес держат ноги, а руки направляют молот. Попробуешь у наковальни."

label ironclad_menu:
    hide screen character_relationship
    menu:
        "Спросить о рецепте":
            window hide
            call screen forge_recipe_tips
            $ forge_tip = _return
            if forge_tip:
                $ forge_known[forge_tip] = True
                $ tip_name = forge_item_name(forge_tip)
                $ tip_base, tip_ingredients, tip_fuel, tip_quantity, _tip_tools, _tip_points = forge_required(forge_tip)
                $ tip_text = forge_ingredient_text(tip_ingredients)
                show screen character_relationship("ironclad")
                window auto
                ironclad "[tip_name]. Подготовь три материала: [tip_text]. Топливо подбирай по редкости."
                if tip_base:
                    $ tip_base_name = forge_item_name(tip_base)
                    ironclad "Основа для улучшения — [tip_base_name]. Если она надета, улучшенная вещь останется в том же слоте."
        "Купить инструменты и материалы":
            window hide
            call screen forge_supply_shop
            window auto
        "Работать у наковальни":
            window hide
            call ironclad_workshop from ironclad_workshop_return
            window auto
        "Поговорить" if character_can_act("ironclad", "talk"):
            show screen character_relationship("ironclad")
            ironclad "Силу легче заметить, чем выдержку. Поторопись на первом ударе, и придётся выправлять заготовку до вечера."
            nyra "А когда бить?"
            ironclad "Следи за цветом отметки. Зелёная — бей. Если опоздала, дай ей погаснуть. Потерянный удар дешевле испорченного клинка."
            $ character_change_friendship("ironclad", "talk", 3)
            $ calendar_advance_hour()
        "Подарить материал" if character_can_act("ironclad", "gift"):
            window hide
            call screen ironclad_material_picker
            if _return and inventory_remove(_return):
                $ gifted_material = _return
                $ favored = gifted_material in character_profiles["ironclad"]["likes"]
                $ character_change_friendship("ironclad", "gift", 6 if favored else 2)
                $ calendar_advance_hour()
                show screen character_relationship("ironclad")
                window auto
                if favored:
                    ironclad "Отличный материал. Пущу его на учебную заготовку, чтобы остальные увидели, как он ведёт себя под молотом."
                else:
                    ironclad "Подойдёт. Оставлю у горна, пригодится на следующем занятии."
        "О персонаже":
            window hide
            call screen character_profile("ironclad", in_visit=True)
            window auto
        "Уйти":
            jump academy_location
    jump ironclad_menu

label ironclad_workshop:
    $ forge_last_repair = False
    while True:
        call screen forge_workshop(forge_last_repair)
        if not _return:
            return
        $ forge_last_repair = _return[1] is not None
        $ forge_job = forge_begin(*_return)
        if forge_job:
            call screen forge_minigame(forge_job)
            $ work_chance = forge_job.chance()
            $ work_result = forge_resolve(forge_job)
            $ forge_job = None
            call screen forge_result(work_result, work_chance, forge_last_repair)

label academy_use_alchemy:
    window hide
    call screen academy_alchemy_bench
    jump academy_location
