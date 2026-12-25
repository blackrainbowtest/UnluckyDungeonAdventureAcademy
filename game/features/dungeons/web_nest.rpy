default web_wave = 0
default web_cache = []
define web_waves = (
    ("silk_spider",),
    ("venom_spider","silk_spider","silk_spider"),
    ("silk_spider","venom_spider","silk_spider","silk_spider","venom_spider","silk_spider"),
    ("forest_queen",),
)
define web_rooms = (_("Устье норы"), _("Ловчие сети"), _("Гнездовье"), _("Трон королевы"))
define web_set = ("gear_arachnid_buckler","gear_arachnid_vest","gear_arachnid_boots")

init python:
    def web_pack(key):
        if key in web_set:
            data = power_generate(key,"nest",level=min(50,player["level"]))
            return bool(data and inventory_add(key,instance=data))
        return inventory_add(key)

    def web_collect():
        global web_stage
        while web_cache:
            if not web_pack(web_cache[0]):
                renpy.notify(_("Освободи место. Добыча останется у входа."))
                return
            web_cache.pop(0)
        if web_stage=="loot":
            quest_event("dungeon","web_nest")
            web_stage = "report"
            web_release()

    def web_award(pack, difficulty):
        global web_stage, web_wave
        xp = gold = 0
        drops = []
        for monster in pack:
            data = dungeon_enemy_stats(monster,difficulty)
            xp += data["xp"]
            gold += data["gold"]
            record_monster_victory(monster)
            encyclopedia_learn(monster,"basic")
            source = "venom_spider" if monster in ("silk_spider","forest_queen") else monster
            if source in dungeon_material_groups:
                for k,n in dungeon_roll_material(source,difficulty).items():
                    drops.extend([k]*n)
        inventory_gain_gold(gold)
        notify_player_level(gain_player_exp(xp)[1])
        web_wave += 1
        if web_wave==len(web_waves):
            quest_event("boss","forest_queen")
            if web_stage=="hunt":
                drops.extend((web_set[0],"queen_eye"))
                web_stage = "loot"
            else:
                drops.append(renpy.random.choice(web_set))
                quest_event("dungeon","web_nest")
        elif gear_roll(25):
            drops.append(renpy.random.choice(web_set[1:]))
        web_cache.extend(drops)
        web_collect()
        return _("+{} XP · +{} зол.").format(xp,gold)+"   "+", ".join(forge_item_name(k) for k in drops)

screen web_route():
    modal True
    zorder 149
    key "game_menu" action Return("exit")
    frame:
        align (.84,.5)
        xsize 890
        padding (56,56)
        background Frame(inventory_art+"inventory_panel.webp",85,85)
        vbox:
            spacing 18
            text _("Логово пауков") size 48 color "#FFD992"
            for i,title in enumerate(web_rooms):
                text ("✓  " if i<web_wave else "◆  " if i==web_wave else "◇  ")+renpy.translate_string(title) size 34 color ("#ABEDC4" if i<web_wave else "#FFE1A4" if i==web_wave else "#BEAACA")
            if web_cache:
                textbutton _("Забрать добычу") style "modal_action_button" action Return("take")
            elif web_wave<len(web_waves):
                textbutton _("Вперёд · вступить в бой") id "web_fight" style "modal_primary_button" action Return("fight")
            textbutton _("Открыть сумку") style "modal_action_button" action Show("nyra_character_sheet",initial_tab="inventory")
            textbutton _("На выход") id "web_exit" style "modal_action_button" action Return("exit")

label web_enter:
    if world_state["current_location"]!="beginner_forest" or web_stage not in ("hunt","done","loot"):
        jump academy_location
    if web_wave==4 and not web_cache:
        $ web_wave = 0
    if web_stage=="hunt":
        $ web_invite()
    if web_wave<len(web_waves):
        if not energy_spend(1):
            nyra "На спуск уже не хватит сил."
            jump academy_location
        $ squad_begin_expedition()
    $ web_difficulty = 2 if web_stage=="done" else 1
    if web_wave==0 and web_stage=="hunt":
        show momo worried at partner_position
        momo "Смотри, паутина дрожит. Ветра-то нет."
        nyra "Это сигнал. Идём по камням, землю не задеваем."
        $ exit_scene_sprites()
    jump web_route_loop

label web_route_loop:
    if web_wave<2:
        scene beginner_forest_bg
    else:
        scene beginner_clearing_bg
    window hide
    call screen web_route
    if _return=="take":
        $ web_collect()
        jump web_route_loop
    if _return=="fight":
        $ web_pack_ids = web_waves[web_wave]
        if web_difficulty>1:
            $ web_pack_ids += (renpy.random.choice(("cave_moth","beetle","venom_spider")),)
        call dungeon_combat(web_pack_ids[0],difficulty=web_difficulty,support=web_pack_ids[1:],background_kind="forest")
        if _return=="victory":
            $ web_result = web_award(web_pack_ids,web_difficulty)
            "[web_result!t]"
            if web_wave==4 and web_stage=="report":
                nyra "Сеть осела. Тропа свободна, а глаз королевы у меня. Можно возвращаться за наградой."
            jump web_route_loop
        if player["hp"]<=0:
            $ change_player_hp(1-player["hp"])
        nyra "Отходим. Теперь хотя бы знаем, где заканчивается безопасная тропа."
    $ calendar_advance_hour()
    $ outings_since_shower += 1
    jump academy_location
