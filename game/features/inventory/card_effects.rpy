init python:
    class CardWash(renpy.Displayable):
        def __init__(self, tint, w, h):
            super(CardWash,self).__init__()
            self.tint,self.w,self.h = tint,w,h

        def render(self,width,height,st,at):
            out = renpy.Render(self.w,self.h)
            c = out.canvas()
            for i in range(48):
                x = i*self.w//48
                c.rect(self.tint+"%02x"%(65-i),(x,0,(i+1)*self.w//48-x,self.h))
            return out

    def card_effect_meta(e):
        k = e["effect_id"]
        title = aw_names.get(k,{"heal":_("Лечение"),"restore_mp":_("Восстановление маны"),"slow":_("Замедление")}.get(k,k))
        tier = e.get("tier")
        rank = ("uncommon","rare","epic","legendary")[tier] if tier is not None else "common"
        tint = "#FFC662"
        if k in ("burn","dragon_fire","extra_attack","counter","bleed"):
            tint = "#FF7968"
        elif k in ("poison","drain","wet"):
            tint = "#F2608D"
        elif k in ("heal","lifesteal","combat_hp_regen","resurrection"):
            tint = "#65E298"
        elif k in ("shield","restore_mp","slow_ward") or k.endswith("_resistance"):
            tint = "#60C9FF"
        elif k in ("stun","shock","freeze","slow","web"):
            tint = "#C794FF"
        icon = dict(heal="hp",resurrection="hp",shield="barrier",counter="atk",extra_attack="atk",restore_mp="mp",drain="mp",dragon_fire="burn",extra_turn="spd").get(k,k)
        path = next(("images/ui/combat/effects/"+n+".webp" for n in (icon,"tonic_"+icon,"rally") if renpy.loadable("images/ui/combat/effects/"+n+".webp")),None)
        return renpy.translate_string(title),tint,equipment_rarity_labels[rank],path

    def card_effect_text(e,hero):
        k,n = e["effect_id"],e["magnitude"]
        if e["trigger"]=="passive":
            brief = _("Пассивно  ·  {}% от нанесённого урона").format(n) if k=="lifesteal" else aw_description(e)
            detail = _("Действует, пока вещь надета и не сломана. Бонус учтён в характеристиках выше.")
            if k=="lifesteal":
                detail = _("Лечение = нанесённый урон × {}%. Дробная часть переносится на следующий удар.").format(n)
            return brief,detail
        trigger = {"attack":_("При ударе"),"damage":_("В ответ на удар"),"once":_("При гибели")}[e["trigger"]]
        chance = "{:.1f}".format(100*e["chance"]).rstrip("0").rstrip(".")
        brief = "{}  ·  {}%".format(trigger,chance)
        detail = combat_effect_help.get(k,"")
        if k in dungeon_effect_specs:
            effect_title,turns,tick = dungeon_effect_specs[k]
            brief += _("  ·  {} ход.").format(turns)
            if tick:
                brief += _("  ·  {} урона за ход").format(tick)
                detail += _(" За весь срок до сопротивления — {} × {} = {} HP.").format(tick,turns,tick*turns)
                if k in ("burn","poison"):
                    detail += _(" Урон за ход округляется вниз после вычета сопротивления, минимум 1 HP.")
            if k in contested_effects:
                ctrl = squad_allied_stats(hero)["control"]
                detail += _(" Базовый шанс меняется на 2 п. п. за единицу разницы контроля (до ±25). Сейчас у персонажа {} контроля. Учитываются иммунитеты цели.").format(ctrl)
        else:
            detail = {
                "shield":_("Барьер поглощает {} урона. Общий предел барьера — 24.").format(n),
                "counter":_("Наносит {} урона атакующему.").format(n),
                "extra_attack":_("Дополнительный удар наносит {} урона независимо от атаки.").format(n),
                "extra_turn":_("Даёт ещё один ход один раз за бой."),
                "heal":_("Восстанавливает {} HP до бонуса лечения.").format(n),
                "restore_mp":_("Восстанавливает до {} MP.").format(n),
                "drain":_("Переносит до {} MP от врага владельцу.").format(n),
                "dragon_fire":_("5 урона сразу и ожог на два хода. До сопротивления — 5 + 2 × 5 = 15 HP."),
                "resurrection":_("Возвращает {}% от максимума HP.").format(n),
            }.get(k,"")
            if k=="resurrection":
                hp = squad_health_limit(hero,squad_allied_stats(hero))
                detail += _(" При текущем запасе {} HP это {} HP.").format(hp,max(1,hp*n//100))
            if k in ("extra_attack","counter"):
                brief += _("  ·  {} урона").format(n)
            elif k in ("shield","heal","restore_mp","drain"):
                brief += "  ·  +{} {}".format(n,"MP" if k in ("restore_mp","drain") else "HP" if k=="heal" else _("барьера"))
        return brief,detail

transform card_glint(delay):
    alpha 0.0
    pause delay
    easeout .45 alpha 1.0 yoffset -9
    easein .65 alpha 0.0 yoffset -23
    yoffset 0
    pause 1.5
    repeat

screen card_meter(title,now,cap,tint,w):
    vbox:
        xsize w
        spacing 7
        fixed:
            xysize (w,34)
            text title size 26 color "#DCD7E7"
            text str(now)+("/"+str(cap) if cap else "%") xalign 1. size 26 bold True color tint
        hbox:
            spacing 5
            $ cell = (w-45)//10
            for segment in range(10):
                fixed:
                    xysize (cell,12)
                    add Solid("#403A4B")
                    $ fill_px = min(cell,round(cell*(10*now/(cap or 100)-segment)))
                    if fill_px>0:
                        add Solid(tint) xysize (fill_px,12)

screen card_effect_block(e,hero,w):
    $ title,tint,rank,icon = card_effect_meta(e)
    $ summary,detail = card_effect_text(e,hero)
    $ tall = 124 if w>=760 else 158
    button:
        xysize (w,tall)
        padding (3,3)
        background Solid(rank[1])
        hover_background Solid("#FFF1CF")
        action Show("card_effect_popup",effect=e,owner=hero)
        fixed:
            add Solid("#14121F")
            add CardWash(tint,w-6,tall-6)
            add Solid(tint) xysize (9,tall-6)
            add Transform(icon,xysize=(80,80),fit="contain") align (.98,.5)
            vbox:
                pos (30,12)
                spacing 6
                xsize (w-148)
                hbox:
                    spacing 18
                    text title color tint size 32 bold True
                    text rank[0] size 23 color rank[1] yalign .5
                text summary size 27 color "#FFF7F1"

screen card_effect_popup(effect,owner):
    modal True
    zorder 340
    key "game_menu" action Hide("card_effect_popup")
    $ title,tint,rank,icon = card_effect_meta(effect)
    $ summary,detail = card_effect_text(effect,owner)
    button:
        xfill True
        yfill True
        background Solid("#0C0816F8")
        action Hide("card_effect_popup")
    frame:
        align (.5,.5)
        xsize 1260
        padding (56,48)
        background modal_surface("#1D192B",rank[1],"#574361")
        vbox:
            spacing 24
            hbox:
                spacing 30
                add Transform(icon,xysize=(112,112),fit="contain")
                vbox:
                    text title color tint size 48 bold True
                    text rank[0] size 30 color rank[1]
            text summary size 36 color "#FFF6D9"
            add Solid("#594B65") xysize (1140,2)
            text detail size 33 color "#EAE5FA" line_spacing 7
            if effect.get("max_activations",99)<99:
                text _("Срабатываний за бой — до {}.").format(effect["max_activations"]) size 30 color "#F6C578"
            textbutton _("Закрыть") style "modal_action_button" xalign .5 action Hide("card_effect_popup")
