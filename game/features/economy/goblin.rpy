init python:
    def goblin_spotlight(stock, scroll, left, top, height):
        for rank in ("legendary", "epic"):
            for i, (key, price) in enumerate(stock):
                if item_database[key].get("rarity") == rank:
                    center = (i // 5) * 318 + 100
                    scroll.change(max(0, min(scroll.range, center - height // 2)))
                    shop_burst(left + (i % 5)*294 + 139, top + center - scroll.value, rank)
                    return

    def goblin_sell_tab():
        for key,value in (("buying",False),("category","all"),("feedback",None)):
            renpy.set_screen_variable(key,value,screen="academy_shop")
        renpy.get_screen_variable("scroll",screen="academy_shop").change(0)

screen goblin_counter(market, shop_title, buying, category, visible_stock, feedback, scroll):
    add "gui/overlay/confirm.png"
    if buying and category == "all":
        timer .12 action Function(goblin_spotlight,visible_stock,scroll,882,354,926)
    fixed:
        pos (60,50)
        xysize (2440,1340)
        add opaque_panel
        fixed:
            pos (72,76)
            xysize (708,884)
            add Solid("#CC995C")
            add "images/ui/shop/merchant.webp" pos (4,4) xysize (700,876)
        frame:
            pos (72,980)
            xysize (708,280)
            padding (40,32)
            background Frame("images/ui/shelter/brass.svg",44,42)
            $ line = feedback or (_("Монет впритык? Жми на цену. Люблю хороший торг!") if buying else _("Выкладывай. Только без сюрпризов. В прошлый раз мешок укусил меня за палец."))
            text renpy.translate_string(line) id "academy_shop_feedback" size 35 color "#FFE8BC" align (.5,.5) text_align .5
        text shop_title pos (822,56) size 48 bold True color "#FFE8B2"
        hbox:
            pos (2190,90)
            anchor (1.,.5)
            spacing 12
            add "images/ui/treasure/coin.svg" xysize (54,54)
            text str(inventory["gold"]) id "academy_shop_balance" size 44 color "#FFDA84" bold True yalign .5
        textbutton "×" id "academy_shop_close" style "modal_close_button" pos (2240,38) action Return() alt _("Закрыть магазин")
        hbox:
            pos (822,132)
            spacing 12
            for buy_tab,title in ((True,_("Купить")),(False,_("Продать"))):
                textbutton renpy.translate_string(title):
                    id ("academy_shop_buy_tab" if buy_tab else "academy_shop_sell_tab")
                    style "inventory_tab_button"
                    xysize (260,78)
                    selected buying==buy_tab
                    action [SetScreenVariable("buying",buy_tab),SetScreenVariable("category","all"),SetScreenVariable("feedback",None),Function(scroll.change,0)]
        if buying:
            text market_notice(market) pos (1390,156) xmaximum 900 size 29 color "#FFDA84"
        hbox:
            pos (822,220)
            spacing 10
            for category_id,title in academy_shop_categories:
                textbutton renpy.translate_string(title):
                    id ("academy_shop_category_"+category_id)
                    style "inventory_tab_button"
                    xysize (dict(all=138,food=152,resource=217,consumable=286,tool=308,equipment=306)[category_id],76)
                    text_size 31
                    selected category==category_id
                    action [SetScreenVariable("category",category_id),SetScreenVariable("feedback",None),Function(scroll.change,0)]
        viewport:
            id "academy_shop_list"
            pos (822,304)
            xysize (1454,926)
            yadjustment scroll
            mousewheel True
            draggable True
            if visible_stock:
                $ row_count = (len(visible_stock)+4)//5
                grid 5 row_count:
                    id "shop_rows"
                    spacing 16
                    for key,price in visible_stock:
                        use goblin_slot(market,key,price,buying)
                    for blank in range((-len(visible_stock))%5):
                        null width 278 height 302
            else:
                text _("В этой категории товаров нет.") id "academy_shop_empty" size 36 color "#E0C9EB"
        vbar:
            style "nyra_inventory_scrollbar"
            unscrollable "hide"
            pos (2302,304)
            xysize (38,926)
            value YScrollValue("academy_shop_list")
        text _("Нажми на предмет для осмотра, на цену — для сделки.") pos (822,1242) color "#DAC4E9" size 29

screen goblin_slot(market,key,price,buying):
    $ amount = inventory_count(key)
    $ left = market_stock[market]["rows"][key]["left"] if buying else amount
    $ short = buying and inventory["gold"] < price
    $ name = renpy.translate_string(item_database[key]["name"])
    $ inspect = Show("goblin_quote",market=market,product=key,price=price,buying=buying)
    fixed:
        xysize (278,302)
        button:
            id ("merchant_info_"+key)
            xysize (278,216)
            padding (0,0)
            background Frame(inventory_art+"slot_idle.webp",24,24)
            hover_background Frame(inventory_art+"slot_hover.webp",24,24)
            action inspect
            alt renpy.translate_string(item_database[key]["name"])
            fixed:
                fixed:
                    xysize (144,144)
                    xalign .5
                    use inventory_slot((key,1),show_drag_handle=False,show_amount=False,slot_size=144,rarity_tint=True)
                text ("×"+str(left)) pos (255,14) xanchor 1. size 28 color "#FFE0A4" outlines [(2,"#170E2A",0,0)]
                if buying:
                    add "images/ui/hud/hud_icon_inventory.webp" pos (14,16) xysize (42,42) fit "contain"
                    text str(amount) id ("academy_shop_owned_"+key) xcenter 36 ypos 56 size 24 color "#E4DBFF"
                if buying and item_database[key].get("uses"):
                    text ("×"+str(item_database[key]["uses"])) id ("academy_shop_uses_"+key) pos (16,94) size 22 color "#FFE7A3"
                text name xalign .5 ycenter 174 xmaximum 246 size (21 if len(name)>30 else 25) text_align .5 color item_rarity(key)[1] layout "subtitle"
        button:
            id (("academy_shop_buy_" if buying else "academy_shop_sell_")+key)
            style ("academy_secondary" if short else "academy_primary")
            pos (0,218)
            xysize (278,84)
            padding (0,0)
            action (inspect if short else Function(shop_pay,academy_shop_trade,buying,key,price,market))
            hbox:
                align (.5,.5)
                spacing 9
                add "images/ui/treasure/coin.svg" xysize (38,38) yalign .5
                text (str(price) if buying else "+"+str(price)) size 34 bold True color ("#FFB59E" if short else "#FFE7A3")
                if short:
                    text "…" size 32

screen goblin_quote(market,product,price,buying):
    modal True
    zorder 178
    default asked = False
    $ close = Hide("goblin_quote")
    key "game_menu" action close
    $ short = buying and inventory["gold"] < price
    $ offer = goblin_offer(market,price) if short else None
    $ amount = inventory_count(product)
    $ sale = None if buying else academy_shop_sale_offer(product)
    $ piece = inventory["slots"][inventory_category(product)][sale[0]] if sale else None
    $ instance = market_stock[market]["rows"][product]["instance"] if buying else None
    $ charge = offer[1] if asked and offer else price
    $ missing = charge-inventory["gold"]
    add "gui/overlay/confirm.png"
    if asked and offer:
        frame:
            pos (132,1030)
            xysize (708,280)
            background Frame("images/ui/shelter/brass.svg",44,42)
            vbox:
                align (.5,.5)
                spacing 12
                text _("Скидка торговца") size 38 xalign .5 color "#FFDA84"
                text ("−"+str(price-charge)) xalign .5 size 60 bold True color "#8CFFAF"
                text (renpy.translate_string(_("Золото: [inventory['gold']]"))) xalign .5 size 33 color "#FFEDD0"
    fixed:
        pos (846,124)
        xysize (1570,1180)
        add opaque_panel
        text _("В сумке: [amount]") pos (96,72) size 37 color "#FFDA84"
        if item_database[product].get("uses"):
            $ maximum = item_database[product]["uses"]
            $ uses = inventory_tool_uses(piece) if piece else maximum
            text _("Использований: [uses]/[maximum]") pos (590,72) size 35
        textbutton "×" style "modal_close_button" pos (1372,38) action close alt _("Назад")
        viewport:
            id "merchant_card"
            pos (92,180)
            xysize (1320,560)
            draggable True
            mousewheel True
            use item_card(product,1300,piece,instance,quote=price)
        vbar:
            style "nyra_inventory_scrollbar"
            unscrollable "hide"
            pos (1420,180)
            xysize (38,560)
            value YScrollValue("merchant_card")
        if short:
            if not asked:
                $ reply = renpy.translate_string(_("Не хватает {} зол. Попробуешь сбить цену?")).format(missing)
            elif offer:
                $ reply = renpy.translate_string(_("За {} зол. отдам. Только раз в день! В другой лавке за прилавком тоже я.")).format(charge)
                if missing>0:
                    $ reply += renpy.translate_string(_(" Ещё не хватает {} зол.")).format(missing)
            elif goblin_deal_day >= quest_now()//24:
                $ reply = _("Сегодня я уже уступил. Завтра снова попробуй меня разжалобить.")
            else:
                $ reply = _("Ещё дешевле? Тогда мне придётся рубить монету пополам!")
        else:
            $ reply = _("Завернуть?") if buying else _("Беру. По рукам?")
        frame:
            pos (92,766)
            xysize (1386,154)
            padding (36,12)
            background modal_surface("#341E2C","#AB7744","#593040")
            text renpy.translate_string(reply) id "merchant_reply" align (.5,.5) size 36 color "#FFE1A1" text_align .5
        hbox:
            xalign .5 ypos 948 spacing 26
            if short and not asked:
                textbutton _("Торговаться") style "modal_primary_button" id "merchant_haggle" xsize 680 action SetScreenVariable("asked",True)
            elif short and missing>0:
                textbutton _("Продать лишнее") style "modal_action_button" id "merchant_sell" xsize 680 action [Function(goblin_sell_tab),close]
            else:
                $ verb = renpy.translate_string(_("Купить") if buying else _("Продать"))
                textbutton (verb+"  ·  "+str(charge)) style "modal_primary_button" id "merchant_accept" xsize 680 sensitive (buying or sale is not None) action [Function(shop_pay,academy_shop_trade,buying,product,price,market,offer if asked else None),close]
            textbutton _("Назад") style "modal_action_button" id "merchant_back" xsize 540 action close
