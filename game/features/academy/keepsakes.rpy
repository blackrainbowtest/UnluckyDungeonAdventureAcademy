default room_trophies = {}
default campus_album = {}
default room_pet = None
default room_display = None
default nyra_title = None

init python:
    def remember_trophy(item,group):
        if item not in room_trophies:
            room_trophies[item] = (calendar_elapsed_days()+1, tuple(k for k in ("nyra",)+tuple(group) if k))

    def room_titles():
        titles = [_("Первокурсница")]
        if any(table[0][0]==_("Найра") for table in league_archive.values()):
            titles.append(_("Первая в академии"))
        if spider_pact:
            titles.append(_("Голос паутины"))
        if "ember_scale" in room_trophies:
            titles.append(_("Свидетельница пробуждения"))
        if len(campus_outcomes)>=5:
            titles.append(_("Душа академии"))
        return titles

    def adopt_friend(key):
        if not room_pet and monster_victories(key)>0 and inventory_remove("honey"):
            renpy.store.room_pet = key

screen bedroom_keepsakes():
    modal True
    zorder 190
    default page = 0
    default photo = None
    key "game_menu" action (SetScreenVariable("photo",None) if photo else Hide("bedroom_keepsakes"))
    add Solid("#130d21fc")
    use nyra_player_panel(_("Уголок Найры"),_("Закрыть"),Hide("bedroom_keepsakes"),(2130,1230)):
        hbox:
            pos (94,152)
            spacing 18
            for idx,title in enumerate((_("Трофеи"),_("Альбом"),_("Воспоминания"),_("Питомец"))):
                textbutton title style "inventory_tab_button" selected (page==idx) action SetScreenVariable("page",idx)
        viewport:
            pos (94,290)
            xysize (1920,840)
            draggable True
            mousewheel True
            scrollbars "vertical"
            vbox:
                spacing 22
                xsize 1790
                if page==0:
                    text _("Выбери титул и трофей для комнаты") size 42 color "#ffda86"
                    for name in room_titles():
                        textbutton name style "inventory_tab_button" selected (nyra_title==name) action SetVariable("nyra_title",name)
                    if not room_trophies:
                        text _("Пройди Начальную пещеру, чтобы поставить первый трофей.") size 32
                    for item,entry in room_trophies.items():
                        hbox:
                            spacing 26
                            imagebutton:
                                idle Transform(item_database[item]["icons"]["small"],xysize=(145,145),fit="contain")
                                action ToggleVariable("room_display",true_value=item,false_value=None)
                            vbox:
                                text forge_item_name(item) size 39 color "#ffdb8c"
                                text ("День {} · ".format(entry[0])+", ".join(squad_display_name(k) for k in entry[1])) size 31
                    text _("Побеждено видов монстров · {}").format(len([k for k in monster_victory_counts if monster_victories(k)])) size 32
                elif page==1:
                    if not campus_album:
                        text _("Сюда попадут следующие сюжетные кадры.") size 35
                    grid 3 max(1,(len(campus_album)+2)//3):
                        allow_underfull True
                        spacing 15
                        for shot,day in campus_album.items():
                            vbox:
                                imagebutton:
                                    idle Transform("images/cg/chapter1/"+shot+".webp",xysize=(560,315))
                                    action SetScreenVariable("photo",shot)
                                text _("День [day]") size 29
                elif page==2:
                    for key,npc,title in campus_threads:
                        text (title if key in campus_outcomes or (campus_pending and campus_pending[0]==key) else _("Неизвестная история")) size 35 color "#ffde90"
                        if key in campus_outcomes:
                            text campus_outcomes[key] size 32
                        elif campus_pending and campus_pending[0]==key:
                            text _("Загляни в главный корпус со следующего дня.") size 30
                    if quest_completed("guild_web_nest"):
                        text (_("Королева оставила печать. На опушке меняют мёд на шёлк.") if spider_pact else _("В глазу королевы отражались окна автобуса.")) size 32
                else:
                    if room_pet:
                        add Transform(enemy_combat_art(room_pet),xysize=(520,480),fit="contain")
                        text encyclopedia_name(room_pet) size 38
                    else:
                        text _("Подружись с детёнышем знакомого вида за баночку мёда. Выбери одного питомца навсегда.") size 34
                        for key in ("cave_moth","moss_slug","cave_rat"):
                            textbutton encyclopedia_name(key) style "modal_action_button" sensitive (monster_victories(key)>0 and inventory_has("honey")) action Function(adopt_friend,key)
    if photo:
        button:
            background Solid("#100b18")
            xfill True
            yfill True
            action SetScreenVariable("photo",None)
            add ("images/cg/chapter1/"+photo+".webp") fit "contain" xysize (2560,1440)

transform pet_breath:
    ease 1.4 yoffset -10
    ease 1.4 yoffset 0
    repeat

screen keepsake_decor():
    if room_pet:
        add Transform(enemy_combat_art(room_pet),xysize=(280,265),fit="contain") align (.31,.88) at pet_breath
    if room_display:
        frame:
            align (.48,.22)
            background Solid("#321934cb")
            padding (15,10)
            add item_database[room_display]["icons"]["small"] xysize (150,150) fit "contain"
    if nyra_title:
        text nyra_title align (.5,.13) size 36 color "#ffdd89" outlines [(3,"#251230",0,0)]
