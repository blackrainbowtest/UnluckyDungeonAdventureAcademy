default shelf_order = []
default shelf_read = []
define shelf_titles = {
    "silk": (_("Чуткая нить"), _("Записки Аурелии о пауках · знание"), "#7C5594"),
    "stance": (_("Стойка дозорной"), _("Упражнения с щитом · очко навыков"), "#427172"),
    "tea": (_("Сладкое дежурство"), _("Рецепт овсянки с ягодами"), "#AD5B5E"),
    "steps": (_("Два шага назад"), _("Тактика против быстрых врагов · опыт"), "#3E5B89"),
    "stream": (_("У самого ручья"), _("Полевые заметки о слизнях"), "#A0783A"),
    "herbs": (_("Мята под снегом"), _("Рецепт энергетика"), "#4B8351"),
}

init python:
    def shelf_move(index,step):
        other = index+step
        if 0<=other<len(shelf_order):
            shelf_order[index],shelf_order[other] = shelf_order[other],shelf_order[index]

    def shelf_study(key):
        if key not in shelf_order or key in shelf_read or not energy_spend(1):
            return
        shelf_read.append(key)
        xp,points = gain_player_exp(24 if key=="steps" else 10)
        notify_player_level(points)
        if key=="silk":
            encyclopedia_learn("silk_spider","basic")
        elif key=="stance":
            character_skill_points["nyra"] += 1
        elif key=="tea":
            kitchen_learned_recipes["berry_oatmeal"] = True
        elif key=="stream":
            encyclopedia_learn("slime","ice")
        elif key=="herbs":
            alchemy_learn("energy_drink")
        renpy.notify(renpy.translate_string(_("Прочитано · +{} XP")).format(xp))
        renpy.retain_after_load()

label room_books:
    if web_book_received and not shelf_order:
        $ shelf_order = list(shelf_titles)
        nyra "«Чуткая нить». Поставлю рядом с остальными. У Аурелии даже закладки подписаны."
    call screen dorm_books
    jump academy_location

screen dorm_books():
    modal True
    zorder 158
    key "game_menu" action Return()
    use nyra_player_panel(_("Книжная полка"),_("Закрыть"),Return(),(2180,1220)):
        hbox:
            pos (90,205)
            spacing 54
            vbox:
                spacing 8
                for section in range(3):
                    frame:
                        xysize (570,273)
                        padding (15,14)
                        background Solid("#83553D")
                        fixed:
                            add Solid("#291A27")
                            hbox:
                                align (.04,1.)
                                spacing 4
                                for book in shelf_order[section*2:section*2+2]:
                                    frame:
                                        background Solid("#F6CA88")
                                        padding (1,1)
                                        xysize (58,230)
                                        fixed:
                                            add Solid(shelf_titles[book][2])
                                            add Transform(Text(shelf_titles[book][0],size=19,color="#FFF4CC",layout="nobreak"),rotate=-90,rotate_pad=False) align (.5,.5)
            vbox:
                spacing 12
                text _("Чтение · 1 энергия за книгу") size 36 color "#FFD992"
                if not shelf_order:
                    text _("На полке пока пусто.") size 33
                for i,key in enumerate(shelf_order):
                    $ title,desc,tint = shelf_titles[key]
                    frame:
                        xysize (1350,130)
                        background Solid("#25182FE0")
                        padding (14,10)
                        hbox:
                            spacing 14
                            yalign .5
                            fixed:
                                xysize (75,100)
                                add Solid(tint)
                                add Solid("#E9C495") xysize (4,100) xpos 10
                                add Solid("#E9C495") xysize (41,4) pos (23,30)
                            vbox:
                                xsize 665
                                yalign .5
                                text title size 32 color "#FFE4AF"
                                text desc size 25 color "#E6D5ED"
                            for shift,arrow in ((-1,"▲"),(1,"▼")):
                                textbutton arrow style "inventory_tab_button" xysize (94,90) sensitive (0<=i+shift<len(shelf_order)) action Function(shelf_move,i,shift)
                            textbutton (_("Прочитано") if key in shelf_read else _("Читать")):
                                id ("shelf_read_"+key)
                                style "modal_action_button"
                                xysize (274,92)
                                text_size 31
                                sensitive (key not in shelf_read and energy_can_spend())
                                action Function(shelf_study,key)
