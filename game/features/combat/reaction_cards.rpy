define reaction_strikes = ("quick", "normal", "heavy", "part")
define reaction_options = (
    ("reaction_hit", 5, "attack", "#FF9876", "#582338", _("Следующее попадание оружием · +{} урона")),
    ("reaction_regen", 1, "heal", "#83EABE", "#154240", _("+{} HP за свой ход до конца боя")),
    ("barrier", 10, "defend", "#85CCFF", "#203766", _("Барьер поглотит {} урона")),
)

define reaction_lines = {
    "cave_rat": (_("А теперь моя очередь кусаться!"), _("Ладно, делим булку."), _("Сумку под плащ. Хвост тоже.")),
    "silk_spider": (_("Сейчас я тебе подстригу лапки."), _("Тише… По одной нитке."), _("Сплету себе щит. Спасибо!")),
    "shade_hound": (_("Фас! Ой. Это я себе."), _("А половинку мне оставишь?"), _("Сидеть! И лапы на виду!")),
    "vishap": (_("Вижу щель между пластинами."), _("Дыши, Найра. Как на тренировке."), _("За скалу. Быстро!")),
}

init python:
    def grant_reaction(battle, hero, enemy, choice):
        unit = battle.units[hero]
        seen = unit.setdefault("reaction_choices", {})
        if enemy in seen or not unit["hp"]:
            return
        key, amount, art, tint, fill, caption = reaction_options[choice]
        seen[enemy] = choice
        unit[key] = unit.get(key, 0) + amount
        line = reaction_lines["silk_spider" if enemy=="forest_queen" else enemy][choice]
        note = "{} — {}  ·  {}".format(unit["name"], renpy.translate_string(line), renpy.translate_string(caption).format(amount))
        battle.journal = (battle.journal + (note,))[-30:]
        renpy.notify(note)
        action_cue("buff")

label combat_reaction(battle, enemy):
    $ reaction_hero = "momo" if enemy == "shade_hound" else "nyra"
    if not battle.result() and battle.units[reaction_hero]["hp"] > 0:
        call screen reaction_pick(battle, enemy, reaction_hero)
        if _return is not None:
            $ grant_reaction(battle, reaction_hero, enemy, _return)
    return

transform reaction_enemy(enemy):
    enemy_combat_art(enemy)
    pause .47
    enemy_combat_art(enemy, "combat_attack")
    pause .33
    repeat

transform reaction_face(hero):
    ("images/characters/momo/sprites/momo_surprised.webp" if hero == "momo" else "images/characters/nyra/sprites/Basic/nyra_serious.webp")
    pause .75
    ("images/characters/momo/sprites/momo_pouting.webp" if hero == "momo" else "images/characters/nyra/sprites/Basic/nyra_talking.webp")
    pause (.86 if hero == "momo" else .25)
    ("images/characters/momo/sprites/momo_confident.webp" if hero == "momo" else "images/characters/nyra/sprites/Basic/nyra_neutral.webp")
    pause 1.15
    repeat

transform reaction_portrait:
    anchor (.5,0.)
    pos (1280,113)
    ease 1.1 yoffset 15
    ease 1.1 yoffset 0
    repeat

transform reaction_lift(angle):
    rotate_pad False
    rotate angle
    on hover:
        ease .12 yoffset -40 zoom 1.045 rotate 0
    on idle:
        ease .15 yoffset 0 zoom 1. rotate angle

screen reaction_pick(battle, enemy, hero):
    modal True
    zorder 351
    default ready = False
    $ lines = reaction_lines["silk_spider" if enemy=="forest_queen" else enemy]
    $ bg = battle.background_file or squad_battle_backgrounds.get(battle.background_kind)
    add Transform(game_art(bg), xysize=(2560,1440), blur=6)
    add Solid("#10091f99")
    if not ready:
        $ edge = 2220 if enemy=="vishap" else 1690 if enemy in ("forest_queen","shade_hound") else 1230
        add Transform(reaction_enemy(enemy), xysize=(edge,edge), fit="contain") xalign .5 yanchor 1.0 ypos 1370
        timer 1.6 action SetScreenVariable("ready",True)
        key ["dismiss","game_menu"] action SetScreenVariable("ready",True)
    else:
        add Transform(reaction_face(hero), xysize=(1110,1665), fit="contain") at reaction_portrait
        add Solid("#100a21e5") ypos 960
        text _("Как ответишь?") xalign .5 ypos 23 size 68 bold True color "#ffdf84" outlines [(5,"#1d102b",0,3)]
        textbutton _("Без бонуса") id "reaction_skip" style "modal_button" pos (2470,60) xanchor 1. action Return(None)
        key "game_menu" action Return(None)
        for i, (key, amount, art, tint, fill, caption) in enumerate(reaction_options):
            button:
                id ("reaction_" + key)
                anchor (.5,.5)
                pos (1280+(i-1)*745,1030+(44 if i!=1 else 0))
                at reaction_lift((i-1)*4)
                xysize (690,580)
                padding (0,0)
                background modal_surface(fill,tint,"#fff1bd")
                hover_background modal_surface(fill,"#fff5b6",tint)
                action Return(i)
                fixed:
                    add Transform(enemy_combat_art(hero,"combat_"+art),xysize=(330,312),fit="contain") xalign .5 ypos 4
                    add Solid(tint) pos (30,310) xysize (630,4)
                    text renpy.translate_string(lines[i]) xalign .5 ycenter 378 xmaximum 628 text_align .5 size 40 bold True color "#fff6ed"
                    text renpy.translate_string(caption).format(amount) xalign .5 ycenter 500 xmaximum 615 text_align .5 size 35 color tint
