default encounter_cuts_seen = set()

# Motion, reaction portrait, impact colour, cue and two beats.
define encounter_cuts = {
    "slime": ("bounce", "innocent", "#80ecc5", "body",
        _("Ой, какая капелька!"), _("Верни сапог. Мы едва знакомы.")),
    "beetle": ("rush", "awkward", "#fec166", "metal",
        _("Блестит! Интересно, чем он полирует панцирь?"), _("Ага. Чужими щитами.")),
    "cave_bat": ("fly", "shocked", "#bbacff", "breeze",
        _("Слышишь? Я тоже так умею. Пи-и!"), _("Ой. Кажется, я позвала остальных.")),
    "cave_mimic": ("snap", "deadpan", "#ffd273", "tentacles",
        _("Сундучок, а зачем тебе столько зубов?"), _("Всё, поняла. Ключ оставлю себе.")),
    "cave_moth": ("fly", "pouting", "#cee4ff", "breeze",
        _("Ну иди на свет, иди…"), _("На фонарь! Глаза у меня свои!")),
    "stone_guardian": ("heavy", "nervous", "#eebf89", "stone_door",
        _("На карте тут нарисована лестница."), _("Первая ступенька сжала кулак.")),
    "ember_lizard": ("rush", "exhausted", "#ff883e", "embers",
        _("Хорошо у костра. Тепло."), _("Костёр, сидеть!")),
    "moss_slug": ("bounce", "bored", "#a5ea75", "leaves",
        _("Давай наперегонки до той стены?"), _("Пока я ждала, он доел финиш.")),
    "rootling": ("snap", "awkward", "#acde78", "leaves",
        _("Корешок, я тут только пройду."), _("Я же извинилась, что наступила!")),
    "frost_crawler": ("cast", "shocked", "#a5ecff", "freeze",
        _("О, снежок! Загадаю желание."), _("Пусть у меня оттает хвост.")),
    "crystal_crab": ("snap", "nervous", "#91ecff", "shatter",
        _("Вот бы такие серёжки…"), _("Нет! Уши прокалывать не надо!")),
    "mana_wisp": ("fly", "surprised", "#a7abff", "shock",
        _("Огонёк, выведешь нас отсюда?"), _("А ману ты за проезд взял?!")),
    "sporecap": ("bounce", "facepalm", "#d8ef7c", "poison",
        _("Момо велела проверить, пахнет ли гриб…"), _("Апчхи! …перцем. Пахнет.")),
    "basalt_construct": ("heavy", "deadpan", "#ffab64", "stone_door",
        _("Запомнить бы, где тут выход."), _("Так. Выход встал и ушёл.")),
    "ash_salamander": ("rush", "shocked", "#ff8950", "burn",
        _("Хвост ещё за поворотом…"), _("А зубы уже здесь!")),
    "blade_stalker": ("rush", "smug", "#f4df98", "breeze",
        _("Лезвия вместо лап? Удобно."), _("А как ты чешешь за ухом?")),
    "acid_centipede": ("rush", "surprised", "#bdff55", "acid",
        _("Раз, два, три, четыре…"), _("Ладно, лапы потом пересчитаю!")),
    "shade_hound": ("rush", "nervous", "#90c3ff", "heartbeat",
        _("Тихо. Я слышу лапы…"), _("А где тот, кто отбрасывает тень?")),
    "shade_hound_alpha": ("heavy", "nervous", "#b39afa", "heartbeat",
        _("Смотрите на пол. Вожак там."), _("Бьём по тени! Пса не трогать!")),
    "cultist_swordsman": ("rush", "smug", "#fbc67e", "body",
        _("А вас всех учили одной стойке?"), _("Спасибо. На зачёте как раз такая была.")),
    "cultist_mage": ("cast", "shocked", "#92c6ff", "shock",
        _("Волосы встали дыбом…"), _("Разряд с заднего ряда! Ложись!")),
    "cultist_archer": ("cast", "awkward", "#ffc98c", "arrow",
        _("Там, за плечом мечника, блеснула…"), _("Стрела. Уже не там.")),
    "cursed_miner": ("heavy", "surprised", "#deb58f", "stone_door",
        _("Слышите? Три удара в стену."), _("Не отвечайте. Он уже пробился.")),
    "ore_elemental": ("heavy", "exhausted", "#ffc281", "stone_door",
        _("Вот сколько руды просили в кузнице."), _("Только как её уговорить пойти со мной?")),
    "predatory_plant": ("snap", "pouting", "#88f08f", "leaves",
        _("Мне сказали прищипнуть побеги."), _("Они первые начали!")),
    "glass_ray": ("fly", "surprised", "#96faff", "shatter",
        _("Скат плывёт прямо сквозь потолок…"), _("Это блик! Цельтесь в отражение!")),
    "blacktail_scout": ("rush", "smug", "#b7a4ff", "breeze",
        _("Красться против ветра. Умно."), _("Вот только тень тебя обогнала.")),
    "blacktail_assassin": ("rush", "nervous", "#ff8199", "breeze",
        _("Один нож вижу. А второй?.."), _("Фух. Всего лишь прядь.")),
    "blacktail_heavy": ("heavy", "deadpan", "#ffba7d", "body",
        _("На крыше и так тесно."), _("Уступить вам место? Внизу?")),
    "ghost_passenger": ("fly", "nervous", "#a0e5ff", "heartbeat",
        _("Он держится за поручень…"), _("Рука насквозь. А я чувствую холод.")),
    "possessed_guard": ("heavy", "surprised", "#adadff", "shield_break",
        _("Он ведь пропустил нас у ворот."), _("Стойте! Это не его голос!")),
    "cult_leader": ("cast", "smug", "#b798ff", "shock",
        _("Пока он произносит речь, за спиной…"), _("Вижу искру. Прервём оратора.")),
    "ghost_conductor": ("heavy", "nervous", "#82efff", "bell",
        _("Он ищет в списке чьё-то имя."), _("За кем потянется, того прикрываем!")),
}

init python:
    renpy.music.register_channel("encounter_fx", mixer="sfx", loop=False)

    def encounter_idle(enemy):
        if enemy == "cave_bat":
            return dungeon_enemy_image(enemy)
        return Transform(enemy_combat_art(enemy), xzoom=dungeon_idle_facing(enemy))

# The cut to Nyra lands at 3.65s. Keep combat HP, turns and RNG untouched.
transform encounter_camera(heavy):
    align (.5,.5)
    zoom 1.15
    ease 2.4 zoom 1.04
    linear .06 yoffset (26 if heavy else 8)
    linear .08 yoffset (-16 if heavy else -4)
    ease .16 yoffset 0
    pause .95
    zoom 1.27
    linear 2.85 zoom 1.16

transform encounter_frames(enemy):
    encounter_idle(enemy)
    pause 2.04
    Transform(enemy_combat_art(enemy,"combat_attack"), xzoom=-1.)

transform encounter_fly:
    anchor (.5,.5)
    pos (3000,818)
    ypos 230
    easeout .83 pos (1780,490)
    ease .72 pos (1880,375)
    ease .49 pos (1910,520)
    easein .36 pos (1070,730) rotate -12
    easeout .65 pos (-800,240)

transform encounter_bounce:
    anchor (.5,.5)
    pos (3000,818)
    easeout .42 pos (2200,580)
    easein .34 pos (1880,910)
    ease .14 yzoom .85 yoffset 54
    ease .18 yzoom 1. yoffset 0
    pause .68
    easeout .28 pos (1530,540)
    easein .36 pos (1040,965)
    easeout .12 yzoom .8 yoffset 60
    ease .26 yzoom 1. yoffset 0

transform encounter_heavy:
    anchor (.5,.5)
    pos (3000,818)
    xpos 1890
    yoffset -930
    easein .65 yoffset 0
    easeout .12 yoffset -35
    easein .14 yoffset 0
    ease 1.13 zoom 1.08
    easein .36 xpos 1410 zoom 1.2
    easeout .38 xpos 1540 zoom 1.12

transform encounter_cast:
    anchor (.5,.5)
    pos (3000,818)
    alpha 0.
    xpos 1910
    easeout .65 alpha 1. xpos 1810
    ease 1.39 ypos 780
    easeout .36 xpos 1660
    ease .45 xpos 1800

transform encounter_snap:
    anchor (.5,.5)
    pos (3000,818)
    pos (1820,1680)
    easeout .58 ypos 880
    ease .2 ypos 920
    pause 1.26
    easeout .36 xpos 1220 rotate -9
    ease .56 xpos 1800 rotate 0

transform encounter_rush:
    anchor (.5,.5)
    pos (3000,818)
    easeout .75 xpos 1790
    ease 1.29 xpos 1970
    easein .36 xpos 1110
    easeout .48 xpos 1420


define encounter_entrances = {
    "fly": encounter_fly,
    "bounce": encounter_bounce,
    "heavy": encounter_heavy,
    "cast": encounter_cast,
    "snap": encounter_snap,
    "rush": encounter_rush,
}

transform encounter_evade(guard):
    anchor (.5,1.)
    pos (610,1300)
    Transform(ally_combat_art("nyra","combat"), xysize=(1100,1100))
    pause 2.19
    Transform(ally_combat_art("nyra","combat_defend" if guard else "combat_dodge"), xysize=(1100,1100))
    easeout .21 xpos 390 yoffset (0 if guard else -130)
    easein .22 yoffset 0
    ease .56 xpos 476

transform encounter_before_cut:
    pause 3.65
    alpha 0.

transform encounter_portrait:
    anchor (.5,0.)
    pos (640,35)
    alpha 0.
    pause 3.65
    alpha 1.
    zoom 1.18
    easeout .24 zoom 1.
    linear 2.6 zoom 1.06

transform encounter_detail:
    anchor (.5,.5)
    pos (2020,544)
    alpha 0.
    pause 3.65
    alpha 1.
    easeout .42 xpos 1840
    linear 2.5 zoom 1.08

transform encounter_spark(index, ranged):
    pos (1660 if ranged else 830,760)
    alpha 0.
    pause (2.04 if ranged else 2.4)
    alpha (.85 if ranged else 0.)
    linear (.36 if ranged else 0.) xpos 830 yoffset (index*7-49)
    alpha 1.
    easeout .48 xoffset ((index%5-2)*123) yoffset (-86-index%4*72) rotate (index*58) alpha 0.

transform encounter_flash:
    alpha 0.
    pause 2.38
    linear .04 alpha .35
    linear .19 alpha 0.
    pause .98
    linear .06 alpha .78
    linear .22 alpha 0.

screen encounter_cut_panel(enemy, backdrop):
    modal True
    zorder 350
    $ motion, face, tint, cue, first, last = encounter_cuts[enemy]
    $ side = {"heavy":1620, "fly":960, "bounce":940, "snap":1170}.get(motion,1290)
    add Transform(game_art(backdrop), xysize=(2560,1440)) at encounter_camera(motion=="heavy")
    add Solid("#0f0c2766")
    fixed:
        at encounter_before_cut
        add Transform(encounter_frames(enemy), xysize=(side,side), fit="contain") at encounter_entrances[motion]
        add encounter_evade(motion in ("heavy","cast"))
        for n in range(15):
            add Solid(tint, xysize=(8+n%4,24+n%6)) at encounter_spark(n,motion=="cast")
    add Transform(encounter_idle(enemy), xysize=(1270,1270), fit="contain") at encounter_detail
    add "images/characters/nyra/sprites/Comedy/nyra_"+face+".webp" xysize (1280,1920) at encounter_portrait
    add Solid(tint) at encounter_flash
    for delay, duration, where, words in ((.28,2.0,(94,66),first),(3.76,2.35,(1360,872),last)):
        frame:
            at silk_line(delay,duration)
            pos where
            xmaximum 1100
            padding (58,42)
            background opaque_panel
            vbox:
                spacing 10
                text _("Найра") size 42 color "#ffda87"
                text words size 49 color "#f6f4ff"
    $ sound_key = "cave_beetle" if enemy == "beetle" else enemy
    timer 2.04 action Play("encounter_fx","audio/monsters/"+sound_key+"_attack.ogg",relative_volume=.62)
    timer 2.4 action Play("giant_fx","audio/cues/"+cue+".ogg",relative_volume=.45)
    timer 6.5 action Return()
    key ["dismiss","game_menu"] action Return()

label encounter_cut(battle, enemy):
    $ normal_scene_speed()
    $ encounter_cuts_seen.add(enemy)
    call screen encounter_cut_panel(enemy, battle.background_file or squad_battle_backgrounds.get(battle.background_kind) or squad_battle_backgrounds["cave"])
    stop encounter_fx fadeout .1
    stop giant_fx fadeout .1
    return
