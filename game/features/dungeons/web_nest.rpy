define web_reinforcements = ("cave_moth","beetle","venom_spider")
default web_wave = 0
default web_boss_entered = False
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
            received = bool(data and inventory_add(key,instance=data))
        else:
            received = inventory_add(key)
        if received and key in nyra_equipment_items:
            squad_offer_drop(equipment_serial)
        return received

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

    def web_complete_wave():
        global web_stage, web_wave
        web_wave += 1
        if web_wave==len(web_waves):
            quest_event("boss","forest_queen")
            if web_stage=="hunt":
                web_stage = "loot"
            else:
                quest_event("dungeon","web_nest")
        if not web_cache:
            web_collect()

screen web_route():
    modal True
    zorder 149
    key "game_menu" action Show("expedition_prompt",command="exit")
    $ web_enemy = web_waves[web_wave][0] if not web_cache and web_wave < len(web_waves) else None
    use dungeon_room_map(web_floor,tuple(web_floor)[min(web_wave,len(web_floor)-1)],"web",{"queen":("boss.webp","","",(10,10))} if web_wave<len(web_rooms) else {}, enemy_id=web_enemy)
    use dungeon_exit_tile("web_exit","exit")
    if not web_cache and web_wave<len(web_waves):
        hbox:
            xcenter 1140
            ycenter 1210
            use starter_cave_finding_tile("web_fight",_("Сразиться"),"attack",dungeon_attack_action("fight"),True,244)
    frame:
        align (.96,.59)
        xsize 890
        padding (56,56)
        background opaque_panel
        vbox:
            spacing 18
            text _("Логово пауков") size 48 color "#FFD992"
            for i,title in enumerate(web_rooms):
                text ("✓  " if i<web_wave else "◆  " if i==web_wave else "◇  ")+renpy.translate_string(title) size 34 color ("#ABEDC4" if i<web_wave else "#FFE1A4" if i==web_wave else "#BEAACA")
            if web_cache:
                textbutton _("Забрать добычу") style "modal_action_button" action Return("take")
            textbutton _("Открыть сумку") style "modal_action_button" action Show("nyra_character_sheet",initial_tab="inventory")

label web_enter:
    $ web_boss_entered = False
    if world_state["current_location"]!="beginner_forest" or web_stage not in ("hunt","done","loot"):
        jump academy_location
    if web_wave==4 and not web_cache:
        $ web_wave = 0
    $ web_difficulty = 2 if web_stage=="done" else 1
    if web_wave<len(web_waves):
        if not pay_expedition(web_difficulty):
            nyra "На спуск уже не хватит сил."
            jump academy_location
        if web_stage=="hunt":
            $ web_invite()
        $ squad_begin_expedition()
    if web_wave==0 and web_stage=="hunt":
        show momo worried at partner_position
        momo "Смотри, паутина дрожит. Ветра-то нет."
        nyra "Это сигнал. Идём по камням, землю не задеваем."
        $ exit_scene_sprites()
    jump web_route_loop

label web_route_loop:
    $ renpy.music.stop(channel="forest_air", fadeout=.45)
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
        if web_stage=="hunt" and web_wave==len(web_waves)-1 and not web_boss_entered:
            "Лапа королевы зависает над белым коконом. Изнутри доносится стук. Она отодвигает кладку от тропы."
            aurelia "Она закрывает собой детей. Дай мне свой пропуск. Покажу, какую дорогу нам нужно освободить."
            menu:
                "Предложить мир · торговля шёлком и чертёж плаща вместо щита":
                    $ spider_pact = True
                    $ bus_flags["queen"] = True
                    $ forge_known["gear_travel_cloak"] = True
                    $ forge_known["gear_ranger_cloak"] = True
                    $ web_cache.append("queen_pact")
                    $ web_wave = len(web_waves)
                    $ web_stage = "loot"
                    $ web_collect()
                    "Паучиха прижимает пропуск к шёлку. В отпечатке вспыхивает ряд окон. Слышен звон автобусного колокольчика."
                    aurelia "Смотри. Она сама срезала сети с тропы."
                    nyra "А это мы покажем Лириэль. У меня пропуск обычно не звенит."
                    jump web_route_loop
                "Вступить в бой · глаз и паучий щит за победу":
                    pass
        if web_wave == len(web_waves)-1 and not web_boss_entered:
            call screen dungeon_boss_warning()
            if not _return:
                jump web_route_loop
            $ web_boss_entered = True
        $ web_pack_ids = web_waves[web_wave]
        if web_difficulty>1:
            $ web_pack_ids += (renpy.random.choice(web_reinforcements),)
        call dungeon_combat(web_pack_ids[0],difficulty=web_difficulty,support=web_pack_ids[1:],background_kind="forest", reward_kind="web")
        if _return=="victory":
            if web_wave == len(web_waves) and web_stage in ("loot", "report") and not bus_flags.get("queen"):
                $ bus_flags["queen"] = True
                call chapter1_cg("d04_queen") from c7_d04_queen_return
                "Королева разжимает лапы. Одна за другой лопаются три нити, отмеченные на карте."
                momo "Найра, под ноги! У неё глаз по камням катится!"
                "В чёрной глубине мелькает полоска света. За ней ещё одна. Найра закрывает глаз ладонью. Полосы бегут дальше."
                aurelia "Это же окна. Слышишь, как звенит?"
                nyra "Так кондуктор даёт сигнал к отправлению. Лириэль стоит на это посмотреть."
            jump web_route_loop
        if player["hp"]<=0:
            $ change_player_hp(1-player["hp"])
        nyra "Отходим. Теперь хотя бы знаем, где заканчивается безопасная тропа."
    $ web_boss_entered = False
    $ calendar_advance_hour()
    $ outings_since_shower += 1
    jump academy_location

default spider_pact = False
default silk_trade_day = -1
label silk_trade:
    if not spider_pact or world_state["current_location"]!="beginner_forest":
        jump academy_location
    if silk_trade_day == calendar_elapsed_days():
        "На ветке осталась только вчерашняя нить. Следующий свёрток появится завтра."
    else:
        menu:
            "Оставить мёд в обмен на два мотка шёлка" if inventory_has("honey"):
                $ inventory_remove("honey")
                $ cave_bonus("spider_silk",2)
                $ silk_trade_day = calendar_elapsed_days()
            "Уйти":
                pass
    jump academy_location
