default nyra_rat_seen = False

init python:
    renpy.music.register_channel("rat_scene_fx", mixer="sfx", loop=False)

    def rat_hit_nyra(battle):
        v = battle.visual
        hero = battle.units.get("nyra")
        return bool(hero and v["target"] == "nyra"
                    and battle.units[v["actor"]]["entity"] == "cave_rat"
                    and v["result"] not in ("miss", "evade", "block")
                    and 0 < hero["hp"] < v["before"]["nyra"][0])

label nyra_rat_first(battle):
    $ nyra_rat_seen = True
    if not renpy.is_skipping():
        call screen rat_lunch(battle.background_file or squad_battle_backgrounds.get(battle.background_kind))
        stop rat_scene_fx fadeout .08
    call combat_reaction(battle, "cave_rat") from rat_lunch_response
    return

transform rat_pan:
    align (.5,.5)
    blur 4
    zoom 1.35
    ease 2.45 xoffset -240
    zoom 1.44
    xoffset 520
    linear 1.5 xoffset -520
    linear 1.5 xoffset 520
    xoffset 0
    ease 3.2 zoom 1.18

transform rat_tug:
    anchor (.5,.5)
    pos (1320,910)
    easeout .35 xpos 1480 rotate -4
    easein .24 xpos 1350 rotate 2
    easeout .23 xpos 1550 rotate -6
    ease .26 xpos 1440 rotate 0
    ease 1.03 xpos 1530
    easein .34 xpos 3520 rotate -7
    alpha 0.

transform rat_notice:
    pos (-1300,60)
    pause .82
    easeout .18 xpos -90
    linear 1.15 xpos -40
    easein .29 xpos -1350

# The thief leads each pass. Reverse direction offscreen.
transform rat_race(lead, stride):
    anchor (.5,1.)
    pos (-850,1270)
    pause (2.45+lead)
    parallel:
        linear 1.12 xpos 3410
        pause .38
        xzoom -1.
        linear 1.12 xpos -850
        alpha 0.
    parallel:
        block:
            easeout stride yoffset -62
            easein stride yoffset 0
            repeat 18

transform rat_reveal:
    anchor (.5,0.)
    pos (965,8)
    alpha 0.
    pause 5.45
    alpha 1.
    zoom 1.32
    yoffset -410
    pause .48
    easeout .42 yoffset 0 zoom 1.
    ease .12 yoffset -12
    ease .14 yoffset 0
    linear 2.04 zoom 1.045

transform rat_caption(delay, hold):
    alpha 0.
    pause delay
    easeout .13 alpha 1. yoffset -24
    pause hold
    linear .1 alpha 0.

screen rat_lunch(backdrop):
    modal True
    zorder 350
    add Transform(game_art(backdrop), xysize=(2560,1440)) at rat_pan
    add Solid("#100c2277")
    add "images/characters/nyra/sprites/Comedy/nyra_shocked.webp" xysize (1170,1755) at rat_notice
    add "images/cg/rat/thief.webp" xysize (1774,887) at rat_tug
    add "images/cg/rat/thief.webp" xysize (940,470) at rat_race(0.,.078)
    add "images/characters/nyra/sprites/combat/nyra_combat_dodge.webp" xysize (1190,1190) at rat_race(.35,.105)
    add "images/cg/rat/lunch.webp" xysize (2190,1460) at rat_reveal
    for delay, hold, where, words in ((.94,1.19,(1270,180),_("Эй! Это моя сумка!")), (2.64,2.14,(762,110),_("Да стой ты! Я сама её открою!")), (6.35,2.02,(1640,690),_("…Только попробуй накрошить мне в уши."))):
        frame:
            at rat_caption(delay, hold)
            pos where
            xmaximum 880
            padding (66,55)
            background opaque_panel
            vbox:
                spacing 12
                text _("Найра") size 40 color "#ffda87"
                text words size 49 color "#f6f4ff"
    timer .08 action Play("rat_scene_fx","audio/dungeons/rat_squeaks.ogg",relative_volume=.56)
    timer 2.45 action Play("rat_scene_fx","audio/dungeons/rat_run.ogg",relative_volume=.68)
    timer 5.85 action Play("rat_scene_fx","audio/dungeons/rat_gnaw.ogg",relative_volume=.58)
    timer 8.65 action Return()
    key ["dismiss","game_menu"] action Return()
