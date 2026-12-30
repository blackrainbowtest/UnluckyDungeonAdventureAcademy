default giant_scenes_seen = set()

init python:
    renpy.music.register_channel("giant_fx", mixer="sfx", loop=False)

    def giant_scene_ready(battle):
        v = battle.visual
        actor = battle.units[v["actor"]]
        enemy = actor["entity"]
        if enemy in giant_scenes_seen or actor["hp"] <= 0:
            return False
        if enemy == "vishap":
            return v["resolved"] == "charge" and actor.get("warning") is not None and any(
                u["key"] == "nyra" for u in battle.living("ally"))
        return (enemy == "shade_hound" and v["target"] == "momo"
                and v["result"] not in ("miss","evade")
                and any(u["key"] == "momo" for u in battle.living("ally")))

label giant_encounter(battle):
    $ giant_enemy = battle.units[battle.visual["actor"]]["entity"]
    $ giant_scenes_seen.add(giant_enemy)
    if not renpy.is_skipping():
        call screen giant_scene(giant_enemy, battle.background_file or squad_battle_backgrounds.get(battle.background_kind))
        stop giant_fx fadeout .12
    call combat_reaction(battle, giant_enemy) from giant_scene_response
    return

transform giant_floor:
    align (.5,.5)
    zoom 1.14
    ease 1.6 xoffset -132
    linear .06 yoffset 23
    linear .08 yoffset -14
    ease .18 yoffset 0

transform giant_approach(boss):
    xzoom -1.
    anchor (.5, .94)
    pos (2800,1280)
    easeout 1.28 xpos (1650 if boss else 1610)
    easein .32 xpos 1470 ypos 1320
    easeout .21 ypos 1280
    easein .45 xpos 1380
    alpha 0.

transform giant_hero:
    anchor (.5,1.)
    pos (455,1280)
    pause 1.6
    easeout .13 xpos 368
    ease .15 xpos 394
    pause .38
    alpha 0.

transform giant_focus(boss):
    align (.5,.5)
    alpha 0.
    pause 2.26
    alpha 1.
    zoom 1.38
    xoffset (-60 if boss else -400)
    yoffset (225 if boss else 50)
    easeout 1.35 zoom 1.06 xoffset 0 yoffset 0
    pause .55
    ease 1.55 zoom 1.22 xoffset (250 if boss else 190)
    ease 1.68 zoom 1.01 xoffset 0

transform giant_fleck(n):
    alpha 0.
    pos ((n*317)%2560, 1210+(n*79)%230)
    pause (n*.105)
    block:
        offset (0,0)
        parallel:
            linear 2.7 xoffset (-240-n*17) yoffset (-520-n*18)
        parallel:
            ease .5 alpha .86
            linear 2.2 alpha 0.
        repeat

transform giant_words(delay):
    alpha 0.
    pause delay
    easeout .14 alpha 1. yoffset -12
    pause 2.08
    linear .13 alpha 0.

transform giant_cut:
    alpha 0.
    pause 2.18
    linear .08 alpha .95
    linear .2 alpha 0.

screen giant_scene(enemy, backdrop):
    modal True
    zorder 350
    $ boss = enemy == "vishap"
    $ partner = "nyra" if boss else "momo"
    # In the untrimmed combat textures the beasts fill only ~57% of the height.
    $ side = 2180 if boss else 1920
    $ height = 302 if boss else 505
    add Transform(game_art(backdrop), xysize=(2560,1440)) at giant_floor
    add Solid("#110d2655")
    add Transform(enemy_combat_art(enemy),xysize=(side,side)) at giant_approach(boss)
    add Transform(enemy_combat_art(partner),xysize=(height,height)) at giant_hero
    add Transform("images/cg/giants/stare.webp" if boss else "images/cg/giants/scent.webp", xysize=(2560,1440)) at giant_focus(boss)
    for n in range(22):
        add Solid("#ffb450" if boss else "#95fafa", xysize=(4+n%5,8+n%7)) at giant_fleck(n)
    add Solid("#ffd693" if boss else "#d3eeff") at giant_cut
    $ lines = (_("Так вот откуда здесь сквозняк…"), _("Он вдохнул. Сейчас ударит!")) if boss else (_("А ну сидеть! Я сказала…"), _("…Сосиска. Я сказала «сосиска»."))
    for delay, line in zip((2.5,4.98),lines):
        frame:
            at giant_words(delay)
            align (.5,.97)
            padding (85,52)
            background opaque_panel
            hbox:
                spacing 36
                text (_("Найра") if boss else _("Момо")) size 48 color "#ffda87"
                text line size 48 color "#fff4e6"
    timer .22 action Play("giant_fx","audio/dungeons/lava_tremor.ogg" if boss else "audio/dungeons/cave_crawl.ogg",relative_volume=.48)
    timer 1.55 action Play("giant_fx","audio/monsters/"+enemy+"_attack.ogg",relative_volume=.64)
    timer 7.45 action Return()
    key ["dismiss","game_menu"] action Return()
