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
