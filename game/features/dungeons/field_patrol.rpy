# Lead, rotating support, signature drop, arena, personal story.
define field_routes = {
    "momo": (_("Кладовая под лестницей"),"cave_mimic",("slime","cave_rat","cave_bat"),"mimic_tooth","cave",_("На двоих")),
    "aurelia": (_("Часовня без окон"),"mana_wisp",("shade_hound","cave_moth","rootling"),"moonstone","cave",_("Вторая подпись")),
    "ironclad": (_("Старая литейная"),"crystal_crab",("beetle","ember_lizard","frost_crawler"),"iron_ingot","cave",_("Первый удар")),
    "morvel": (_("Сад ночных трав"),"sporecap",("moss_slug","silk_spider","cave_moth"),"moth_powder","forest",_("Контрольный опыт")),
    "liriel": (_("Затопленный архив"),"cave_bat",("venom_spider","acid_centipede","cave_rat"),"silver_wire","cave",_("Графа для подписи")),
}
define patrol_chance = 35
default patrol_wins = {}
default patrol_choices = {}
default patrol_letters = {}
default patrol_reunion = False

init python:
    def patrol_pack(key):
        route = field_routes[key]
        return (route[1],route[2][patrol_wins.get(key,0)%len(route[2])])

    def patrol_award(key,pack):
        patrol_wins[key] = patrol_wins.get(key,0)+1
        drops = []
        gold = xp = 0
        for enemy in pack:
            stats = dungeon_enemy_stats(enemy,2,roster=bus_party())
            gold += stats["gold"]
            xp += stats["xp"]
            record_monster_victory(enemy)
            encyclopedia_learn(enemy,"basic")
            for item,count in dungeon_roll_material(enemy,2).items():
                drops.extend([item]*count)
        if gear_roll(patrol_chance):
            drops.append(field_routes[key][3])
        if key not in patrol_letters and patrol_wins[key]==3:
            drops.append(field_routes[key][3])
        bus_loot.extend(drops)
        bus_collect()
        inventory_gain_gold(gold)
        notify_player_level(gain_player_exp(xp)[1])
        return _("+{} XP · +{} зол.").format(xp,gold)+"   "+", ".join(forge_item_name(k) for k in drops)

screen patrol_board():
    modal True
    zorder 155
    key "game_menu" action Return(None)
    use nyra_player_panel(_("Личные дела · письма без адреса"),_("Закрыть"),Return(None),(2100,1240)):
        vbox:
            pos (82,150)
            spacing 14
            text _("Выход с 06:00 до 22:00 · 1 энергия и 1 час. Разговоры после 1-й и 3-й побед. Три истории откроют общий конверт.") size 29 color "#e4d8ed" xmaximum 1860
            for npc,route in field_routes.items():
                $ wins = patrol_wins.get(npc,0)
                $ names = "  +  ".join(encyclopedia_name(e) for e in patrol_pack(npc))
                $ status = _("История прочитана") if npc in patrol_letters else _("До разговора · {}").format(1 if not wins else 3-wins)
                button:
                    id ("patrol_"+npc)
                    xysize (1910,148)
                    background Solid("#29243f")
                    hover_background Solid("#493660")
                    action Return(npc)
                    hbox:
                        align (.5,.5)
                        spacing 28
                        vbox:
                            xsize 600
                            text (character_name(npc)+"  ·  "+renpy.translate_string(route[5])) size 36 color "#ffda97"
                            text renpy.translate_string(route[0]) size 31 color "#ebe1fa"
                        vbox:
                            xsize 815
                            text names size 30 color "#f7edff"
                            text _("{} · {}%").format(forge_item_name(route[3]),patrol_chance) size 29 color "#8adac0"
                        text status size 29 color "#e4c1ff" xsize 365 yalign .5
            if len(patrol_letters)>=3 and not patrol_reunion:
                textbutton _("Вскрыть конверт · Место у окна") id "patrol_open" style "modal_action_button" action Return("letter")
            else:
                text _("Закончено историй · {} из 5").format(len(patrol_letters)) size 30 color "#ffda97"
