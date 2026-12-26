transform aw_deal(i,count):
    subpixel True
    alpha 0.0
    xoffset int((count-1-2*i)*240)
    rotate ((i-(count-1)*.5)*9)
    xzoom .05
    pause (.08*i)
    easeout .35 alpha 1.0 xoffset 0 rotate 0 xzoom 1.
    on hover:
        ease .14 yoffset -22
    on idle:
        ease .14 yoffset 0

transform aw_absorb:
    subpixel True
    easein .42 yoffset -350 zoom .1
    linear .08 alpha 0.

transform aw_flash(final,bx,by):
    pause .35
    ease .12 zoom 1.35
    ease .12 zoom 1.
    easein .32 xpos (bx if final else 1280) ypos (by if final else 410) zoom .2 alpha 0.

transform aw_spark(angle):
    subpixel True
    alpha .0
    pause .32
    linear .1 alpha 1.
    easeout .42 xoffset int(285*math.cos(angle)) yoffset int(230*math.sin(angle)) alpha 0.

screen aw_cards(data,cards,reroll=False,old=None):
    modal True
    zorder 190
    key "game_menu" action NullAction()
    add Solid("#080718f5")
    $ item = data["template_id"]
    $ step = len(data["effects"])+1
    $ total = data["aw_slots"]
    $ quality = data["quality_pct"]
    text ("Перековка" if old else renpy.translate_string(_("Пробуждение · %d / %d"))%(step,total)) xalign .5 ypos 64 size 60 color "#ffe5ae"
    add "images/ui/treasure/glow.svg" xysize (560,440) align (.5,.145)
    add equipment_icon(item) xysize (210,210) align (.5,.16)
    text (forge_item_name(item)+"  ·  "+str(quality)+"%") xalign .5 ypos 440 size 39
    hbox:
        align (.5,.59)
        spacing 28
        for i,e in enumerate(cards):
            $ tint = aw_colors[e["tier"]]
            button:
                id ("aw_pick_"+str(i))
                at aw_deal(i,len(cards))
                xysize (488,540)
                padding (6,6)
                background Solid(tint)
                hover_background Solid("#ffffff")
                action Return(e)
                frame:
                    background Solid("#17162e")
                    padding (24,28)
                    xfill True
                    yfill True
                    vbox:
                        xalign .5
                        spacing 19
                        text aw_titles[e["tier"]] xalign .5 color tint size 30
                        add "images/ui/treasure/gem.svg" xysize (125,125) xalign .5
                        text aw_names[e["effect_id"]] color tint size 39 text_align .5 xalign .5
                        text aw_description(e) text_align .5 size 30 xalign .5
    if reroll:
        textbutton "Обновить бесплатно · 1" style "modal_action_button" align (.5,.88) action Return("reroll") id "aw_reroll"
    if old:
        textbutton (renpy.translate_string(_("Оставить · "))+aw_description(old)) style "modal_action_button" align (.5,.88) id "aw_keep" action Return(False)
    text "Выбери одно свойство" align (.5,.96) color "#c8bad9" size 32

screen aw_finish(item,card,final):
    modal True
    zorder 191
    add Solid("#080718f5")
    $ bx,by = (256,352) if renpy.variant("touch") else (244,348)
    if final:
        fixed:
            pos (bx,by)
            xysize (144,144)
            at treasure_pulse(.84)
            add Transform("images/ui/hud/hud_button_idle.webp",xysize=(144,144))
            add Transform("images/ui/hud/hud_icon_inventory.webp",xysize=(106,106),fit="contain") align (.5,.5)
    add equipment_icon(item) xysize (210,210) anchor (.5,.5) pos (1280,410) at aw_flash(final,bx,by)
    frame:
        align (.5,.55)
        background Solid(aw_colors[card["tier"]])
        padding (36,60)
        at aw_absorb
        text aw_names[card["effect_id"]] color "#19142d" size 48
    for i in range(14):
        add "images/ui/treasure/star.svg" xysize (36,36) align (.5,.26) at aw_spark(i*math.pi/7)
    timer 1.2 action Return(True)

screen aw_essence(item):
    modal True
    zorder 180
    use nyra_player_panel("Эссенция для ковки","Без эссенции",Return(False),(1800,1160)):
        vbox:
            pos (90,185)
            spacing 18
            text "Одна гарантированная карта в первом наборе. Расход только при успехе." size 34
            for key in aw_options(item):
                textbutton (forge_item_name("essence_"+key)+" ×"+str(inventory_count("essence_"+key))) style "modal_action_button" xsize 1500 id ("aw_essence_"+key) action Return(key)

screen aw_workshop():
    modal True
    zorder 180
    use nyra_player_panel("Перековка и разбор","Назад",Return(False),(2120,1280)):
        text (renpy.translate_string(_("Только снятые вещи · Золото %d · Пыль %d"))%(inventory["gold"],inventory_count("awakening_dust"))) pos (88,158) size 34
        text "Цена за показ новых карт. Можно оставить старое свойство." pos (88,213) size 30
        viewport:
            pos (88,290)
            xysize (1920,900)
            draggable True
            mousewheel True
            scrollbars "vertical"
            vbox:
                spacing 20
                for stack in inventory["slots"]["equipment"]:
                    if stack and aw_available(stack):
                        $ d = gear_data(stack)
                        $ price = aw_price(d)
                        hbox:
                            spacing 20
                            add equipment_icon(stack[0]) xysize (90,90)
                            text (forge_item_name(stack[0])+" · №"+str(stack[2])) size 36 xsize 1040 yalign .5
                            textbutton (renpy.translate_string(_("Разобрать · +%d пыли"))%power_rank(stack[0])) style "modal_action_button" action Return((stack[2],None))
                        for idx,e in enumerate(d["effects"]):
                            if e.get("awakened"):
                                textbutton (aw_description(e)+renpy.translate_string(_("   /   %d зол. + %d пыли"))%price) style "modal_action_button" xsize 1800 action Return((stack[2],idx))

label aw_forge(job):
    $ job.preview = power_generate(job.item_id,"craft",job.level,forge_quality(job),context={"awakening":True})
    if not job.preview:
        return
    $ aw_free = job.preview["quality_pct"]>=90
    while len(job.preview["effects"])<job.preview["aw_slots"]:
        $ aw_focus = None if job.preview["effects"] else getattr(job,"essence",None)
        $ aw_choices = aw_draw(job.preview,aw_focus)
        call screen aw_cards(job.preview,aw_choices,aw_free)
        if _return=="reroll":
            $ aw_free = False
            $ aw_choices = aw_draw(job.preview,aw_focus,[e["effect_id"] for e in aw_choices])
            call screen aw_cards(job.preview,aw_choices)
        $ job.preview["effects"].append(_return)
        call screen aw_finish(job.item_id,_return,len(job.preview["effects"])==job.preview["aw_slots"])
    return

label aw_manage:
    call screen aw_workshop
    if not isinstance(_return,tuple) or len(_return)!=2:
        return
    $ aw_serial,aw_index = _return
    if aw_index is None:
        $ aw_target = forge_item_name(equipment_stack(aw_serial)[0])
        menu:
            "Разобрать [aw_target]? Предмет исчезнет навсегда."
            "Разобрать":
                $ aw_scrap(aw_serial)
            "Отмена":
                pass
    elif aw_pay(aw_serial,aw_index):
        $ aw_data = gear_instances[aw_serial]
        $ aw_choices = aw_draw(aw_data)
        call screen aw_cards(aw_data,aw_choices,old=aw_data["effects"][aw_index])
        if isinstance(_return,dict):
            $ aw_data["effects"][aw_index] = _return
            call screen aw_finish(aw_data["template_id"],_return,True)
    else:
        $ renpy.notify(renpy.translate_string(_("Недостаточно золота или пыли.")))
    jump aw_manage
