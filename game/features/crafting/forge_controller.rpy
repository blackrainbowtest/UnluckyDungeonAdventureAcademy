label ironclad_workshop:
    $ market_refresh_all()
    $ forge_last_repair = False
    $ craft_level = 1
    while True:
        $ workshop_room("forge")
        call screen forge_workshop(forge_last_repair)
        if not _return or _return == "manage":
            $ workshop_room("forge")
        if _return=="manage":
            call aw_manage
            jump ironclad_workshop
        if not _return:
            $ craft_level = 1
            return
        $ forge_last_repair = _return[1] is not None
        if forge_last_repair:
            $ renpy.notify(repair_commit(_return[1],_return[2]))
        else:
            $ forge_job = forge_begin(*_return)
            if forge_job:
                if aw_options(forge_job.item_id):
                    call screen aw_essence(forge_job.item_id)
                    $ forge_job.essence = _return or None
                if forge_job.automatic:
                    $ forge_job.stages = [(craft_stage(craft_predict(forge_job.item_id)),1)]
                else:
                    call screen craft_gesture(forge_job)
                    if not _return:
                        $ forge_job = None
                    elif forge_job.item_id in sewing_recipes:
                        $ forge_job.stages = [(_return,1)]
                    else:
                        $ forge_job.stages = [(_return,35)]
                        call screen forge_minigame(forge_job)
                        if _return == "cancel":
                            $ forge_job = None
                        else:
                            $ forge_job.stages.append((craft_stage(forge_job.chance(),True,forge_job.errors),65))
                if forge_job:
                    $ work_chance = craft_quality(forge_job.stages)
                    if forge_quality(forge_job)>30 and forge_effect_slots(forge_job.item_id,forge_quality(forge_job)):
                        call aw_forge(forge_job)
                    $ work_result = forge_resolve(forge_job)
                    if craft_result:
                        $ work_chance = craft_result["quality_pct"]
                    $ forge_job = None
                    call screen forge_result(work_result, work_chance, forge_last_repair)

label academy_use_alchemy:
    $ market_refresh_all()
    window hide
    call screen academy_alchemy_bench
    jump academy_location

label forge_anvil:
    window hide
    call ironclad_workshop from ironclad_workshop_return
    jump academy_location

label forge_lessons:
    window hide
    call screen master_lessons(False)
    jump academy_location

label forge_supplies:
    window hide
    $ market_refresh_all()
    call screen forge_supply_shop
    jump academy_location

label morvel_lessons:
    $ nyra_meet_character("morvel")
    window hide
    call screen master_lessons(True)
    jump academy_location

label morvel_supplies:
    $ nyra_meet_character("morvel")
    $ market_refresh("morvel")
    window hide
    call screen morvel_store
    jump academy_location
