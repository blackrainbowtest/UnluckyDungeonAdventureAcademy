init python:
    def dungeon_wounded():
        wounded = []
        for index,key in enumerate(("nyra",)+tuple(squad_members)):
            if not key:
                continue
            if key=="nyra":
                hp,maximum = player["hp"],player["max_hp"]
            elif key in squad_expedition_vitals:
                hp = squad_expedition_vitals[key][0]
                maximum = squad_health_limit(key,squad_allied_stats(key,squad_formation[index]))
            else:
                continue
            if hp*10 <= maximum*3:
                wounded.append("{}   {} / {} HP".format(squad_display_name(key),hp,maximum))
        return tuple(wounded)

    def dungeon_attack_action(command):
        injured = dungeon_wounded()
        return Show("expedition_prompt",command=command,injured=injured) if injured else Return(command)

screen expedition_prompt(command,injured=()):
    modal True
    zorder 220
    key "game_menu" action Hide("expedition_prompt")
    add Solid("#10091eca")
    frame:
        align (.5,.5)
        padding (80,70)
        background opaque_panel
        vbox:
            spacing 28
            if injured:
                text _("У отряда мало здоровья") color "#ff9789" size 50 xalign .5
                for line in injured:
                    text line size 37 xalign .5 color "#ffe5cf" substitute False
                text _("Всё равно начать бой?") size 38 xalign .5
            else:
                text _("Покинуть подземелье?") color "#ffde99" size 50 xalign .5
                text _("Для нового спуска снова понадобится энергия.") size 34 xalign .5
            hbox:
                xalign .5
                spacing 24
                textbutton _("Отмена") id "expedition_cancel" style "modal_action_button" xsize 365 action Hide("expedition_prompt")
                textbutton (_("Сразиться") if injured else _("Выйти")) id "expedition_accept" style "modal_primary_button" xsize 365 action [Hide("expedition_prompt"),Return(command)]

screen dungeon_exit_tile(widget,command):
    button:
        id widget
        style "inventory_action_button"
        xysize (190,190)
        pos (2310,205)
        action Show("expedition_prompt",command=command)
        vbox:
            align (.5,.5)
            add Transform("images/ui/dungeon_findings/door.svg",xysize=(104,104)) xalign .5
            text _("Выход") style "starter_cave_finding_status" size 33

screen dungeon_directions(room_id,room,training=False,interactive=True):
    fixed:
        pos (1910,795)
        xysize (570,370)
        for direction,col,row,angle in (("forward",1,0,0),("left",0,1,270),("back",1,1,180),("right",2,1,90)):
            $ dest = room["links"].get(direction)
            $ locked = dest and not training and cave_door_locked(dest)
            $ widget = ("training_move_" if training else "starter_cave_")+direction
            $ allowed = False
            if dest and interactive:
                if training:
                    $ allowed = not (training_room_blocker(room_id) and direction==room.get("blocked"))
                elif locked:
                    $ allowed = not starter_cave_room_enemy(room_id)
                    if allowed:
                        $ widget = "starter_cave_door_"+direction
                else:
                    $ allowed = starter_cave_can_move(room_id,direction)
            $ move_action = Return(("door" if locked else "move",dest))
            if interactive:
                $ arrow_key = {"forward":"K_UP","back":"K_DOWN","left":"K_LEFT","right":"K_RIGHT"}[direction]
                key arrow_key action (move_action if allowed else NullAction())
            button:
                id (widget if allowed else "inactive_"+direction)
                style "inventory_action_button"
                pos (col*190,row*185)
                xysize (174,170)
                padding (0,0)
                alt renpy.translate_string(dungeon_direction_names[direction])
                sensitive allowed
                action move_action
                fixed:
                    add Transform("images/ui/dungeon_map/arrow.svg",rotate=angle,rotate_pad=False,alpha=1. if allowed else .2) align (.5,.5)
                    if dest and not training and starter_cave_current_rooms()[dest].get("boss"):
                        add "images/ui/starter_cave/boss.webp" xysize (68,68) align (.04,.04)
                    if locked and allowed:
                        add Transform("images/ui/hud/ui_lock.webp",xysize=(54,54)) align (.95,.95)

screen dungeon_boss_warning():
    modal True
    zorder 149
    key "game_menu" action Return(False)
    add Solid("#10091eb0")
    frame:
        align (.5,.5)
        background opaque_panel
        padding (70,58)
        vbox:
            xsize 1170
            spacing 26
            hbox:
                spacing 24
                add "images/ui/starter_cave/boss.webp" xysize (98,98)
                text _("Впереди комната босса") size 52 color "#FFD992" yalign .5
            text _("Проверьте снаряжение, здоровье и запас зелий. Внутри сменить экипировку уже не получится.") size 36 color "#FFF1DA"
            textbutton _("Экипировка") style "modal_action_button" xfill True action Show("nyra_character_sheet",initial_tab="equipment")
            hbox:
                spacing 20
                textbutton _("Отойти") id "boss_cancel" style "modal_action_button" xsize 575 action Return(False)
                textbutton _("Войти") id "boss_enter" style "modal_primary_button" xsize 575 action Return(True)
