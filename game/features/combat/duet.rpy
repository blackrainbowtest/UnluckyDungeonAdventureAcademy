define duo_moves = {
    ("nyra","momo"): (_("Выше крыши"), _("Подброс и добивание. По гиганту — удар в слабое место.")),
    ("nyra","aurelia"): (_("За вспышкой"), _("Ослепление всех врагов на один ход и удар из тени.")),
    ("momo","embertail"): (_("Разлом"), _("Горящая волна задевает весь вражеский строй.")),
    ("nyra","riot"): (_("На счёт три"), _("Синхронный удар сестёр наносит повышенный урон.")),
    ("aurelia","embertail"): (_("Жар заката"), _("Удар и огненный барьер для обеих участниц."))
}
default duo_taught = False

init python:
    def duo_options(b):
        return [pair for pair in duo_moves if b.actor in pair and all(k in b.units for k in pair)]

    def duo_lock(b,pair):
        if getattr(b,"duet_used",False):
            return _("Уже использовано в этом бою")
        if pair==("nyra","momo") and not quest_completed("companions_echo"):
            return _("Заверши пари Момо «У сундука есть слух»")
        if pair==("nyra","aurelia") and not quest_completed("companions_apples"):
            return _("Помоги Аурелии со спектаклем")
        for k in pair:
            u = b.units[k]
            if k!="nyra" and character_friendship(k)<character_friend_threshold:
                return _("Нужна дружба от 60% с каждой спутницей")
            if not u["hp"] or b.main_blocked(u) or any(e in u["effects"] for e in ("stun","sleep","freeze")):
                return _("Участница не может действовать")
        if not b.available("normal"):
            return _("Нужно основное действие")

    def duo_power(b,pair):
        return sum(max(b.stat(b.units[k],"atk"),b.stat(b.units[k],"matk")) for k in pair)

    def duet_hit(b,pair,target,damage):
        b.duet_used = True
        power = duo_power(b,pair)
        if pair==("nyra","aurelia"):
            for enemy in b.living("enemy"):
                b.add_effect(enemy,"blind",1)
        elif pair==("momo","embertail"):
            for enemy in b.living("enemy"):
                b.add_effect(enemy,"burn",2)
                if enemy is not target:
                    b.change(enemy,"hp",-max(1,power//4))
        elif pair==("aurelia","embertail"):
            for k in pair:
                u = b.units[k]
                u["fire_guard"] = max(1,power//3)
                u["barrier"] = u.get("barrier",0)+u["fire_guard"]
        elif pair==("nyra","momo"):
            if target.get("arm"):
                target["arm"] = max(0,target["arm"]-power)
                if not target["arm"]:
                    target["charging"] = None
            elif target["entity"]!="vishap":
                target["time"] += max(1,b.gap(target)//3)
        return damage+max(1,power//(1 if pair==("nyra","riot") else 2))

screen duo_select(b):
    modal True
    zorder 270
    key "game_menu" action Hide("duo_select")
    add Solid("#120f24f8")
    use nyra_player_panel(_("Совместный приём"),_("Назад"),Hide("duo_select"),(1820,1140)):
        viewport:
            pos (100,160)
            xysize (1620,870)
            draggable True
            mousewheel True
            vbox:
                spacing 18
                text _("Одно основное действие инициатора. Один приём за бой. Ход напарницы сохраняется.") size 31
                for pair in duo_options(b):
                    $ reason = duo_lock(b,pair)
                    text (renpy.translate_string(duo_moves[pair][0])+" · "+" + ".join(b.units[k]["name"] for k in pair)) color "#ffda84" size 39
                    text duo_moves[pair][1] size 31
                    if reason:
                        text reason size 30 color "#ffa0a0"
                    else:
                        for enemy in b.targets("normal"):
                            $ estimate = b.ally_attack_values(b.units[b.actor],enemy,"normal")[0]+max(1,duo_power(b,pair)//(1 if pair==("nyra","riot") else 2))
                            textbutton (enemy["name"]+" · "+str(estimate)+_(" урона до крита")):
                                style "modal_action_button"
                                action [Hide("duo_select"),Return(("duet",enemy["key"],pair))]

transform duo_slide(side):
    xoffset side*640 alpha 0.0
    easeout .23 xoffset 0 alpha 1.0
    linear .58 zoom 1.06

screen duo_flash(pair):
    modal True
    zorder 300
    add Solid("#190e37dc")
    for i,k in enumerate(pair):
        add Transform(ally_combat_art(k, "combat_skill"),xysize=(850,1000),fit="contain") align (.18+.64*i,.4) at duo_slide(2*i-1)
    text duo_moves[pair][0] size 85 align (.5,.86) color "#ffda78" outlines [(6,"#301842",0,0)]
    timer 1.05 action Return()
    key ["dismiss","game_menu"] action Return()
    button:
        background None
        xfill True
        yfill True
        action Return()
