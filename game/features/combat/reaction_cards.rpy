define reaction_strikes = ("quick", "normal", "heavy", "part")
define reaction_options = (
    ("reaction_hit", 5, "attack", "#FF9876", "#582338", _("Следующее попадание оружием · +{} урона")),
    ("reaction_regen", 1, "cast_magic", "#83EABE", "#154240", _("+{} HP за свой ход до конца боя")),
    ("barrier", 10, "defend", "#85CCFF", "#203766", _("Барьер поглотит {} урона")),
)

define reaction_lines = {
    "stone_guardian": (_("А если по локтю?"), _("Медленный. Успею отдышаться."), _("Под кулак я не полезу.")),
    "basalt_construct": (_("Бью по трещине!"), _("Пусть побегает за мной."), _("Укроюсь за колонной.")),
    "forest_queen": (_("Ваше Величество, ловите!"), _("Не спеши. Следи за лапами."), _("Плащ на руку. Пусть липнет.")),
    "sewer_weaver": (_("Подсеку опорную лапу."), _("На сухом камне переведу дух."), _("Труба выдержит. Надеюсь.")),
    "cult_leader": (_("Договоришь потом!"), _("Пока он бубнит, я выдохну."), _("Разряд? Тогда за стену.")),
    "ghost_conductor": (_("Вот мой билет!"), _("Мне до конечной. Я присяду."), _("Спрячусь за сиденьем.")),
    "vishap": (_("Вижу щель между пластинами."), _("Дыши, Найра. Как на тренировке."), _("За скалу. Быстро!")),
}

default boss_reactions_seen = set()

init python:
    def first_boss_reaction(battle, enemy):
        if enemy not in reaction_lines or enemy in boss_reactions_seen:
            return False
        primary = battle.units["enemy_0"]
        if primary["entity"] != enemy or primary["hp"] <= 0 or battle.result():
            return False
        # The same construct can also occur in an ordinary depth-three room.
        return enemy != "basalt_construct" or battle.background_kind == "boss_room"

    def grant_reaction(battle, hero, enemy, choice):
        unit = battle.units[hero]
        seen = unit.setdefault("reaction_choices", {})
        if enemy in seen or not unit["hp"]:
            return
        key, amount, art, tint, fill, caption = reaction_options[choice]
        seen[enemy] = choice
        unit[key] = unit.get(key, 0) + amount
        line = reaction_lines[enemy][choice]
        note = "{} — {}  ·  {}".format(unit["name"], renpy.translate_string(line), renpy.translate_string(caption).format(amount))
        battle.journal = (battle.journal + (note,))[-30:]
        renpy.notify(note)
        action_cue("buff")

label combat_reaction(battle, enemy):
    if first_boss_reaction(battle, enemy) and battle.units["nyra"]["hp"] > 0:
        call screen reaction_pick(battle, enemy, "nyra")
        $ boss_reactions_seen.add(enemy)
        if _return in (0, 1, 2):
            $ grant_reaction(battle, "nyra", enemy, _return)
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
    $ lines = reaction_lines[enemy]
    $ bg = battle.background_file or squad_battle_backgrounds.get(battle.background_kind)
    add Transform(game_art(bg), xysize=(2560,1440), blur=6)
    add Solid("#10091f99")
    if not ready:
        $ edge = 2220 if enemy=="vishap" else 1690 if enemy in ("forest_queen","sewer_weaver") else 1230
        add Transform(reaction_enemy(enemy), xysize=(edge,edge), fit="contain") xalign .5 yanchor 1.0 ypos 1370
        text battle.units["enemy_0"]["name"] xalign .5 ypos 45 size 62 color "#ffdf84" outlines [(5,"#1d102b",0,3)]
        timer 1.6 action SetScreenVariable("ready",True)
        key ["dismiss","game_menu"] action SetScreenVariable("ready",True)
    else:
        add Transform(reaction_face(hero), xysize=(1110,1665), fit="contain") at reaction_portrait
        add Solid("#100a21e5") ypos 960
        text _("Как ответишь?") xalign .5 ypos 23 size 68 bold True color "#ffdf84" outlines [(5,"#1d102b",0,3)]
        text _("Один выбор · только на этот бой") pos (80,64) size 34 color "#ffdf84"
        textbutton _("Без бонуса") id "reaction_skip" style "modal_button" pos (2470,60) xanchor 1. action Return("skip")
        key "game_menu" action Return("skip")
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
