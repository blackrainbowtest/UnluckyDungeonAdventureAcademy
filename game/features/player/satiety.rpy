define satiety_start = 50
define satiety_full = 100
define satiety_max = 125
define satiety_hungry = 50
define satiety_day_loss = 50
define satiety_expedition_day_loss = 60
define satiety_stats = {
    "riot": ("atk","spd","eva"),
    "lirissa": ("matk","mana","mdef"),
    "embertail": ("atk", "spd", "matk"),
    "nyra": ("atk", "matk", "vit"),
    "momo": ("atk", "spd", "eva"),
    "aurelia": ("matk", "mdef", "mana"),
    "ironclad": ("atk", "def", "vit"),
}
define hunger_notification = _("Уф, опять урчит в животе. Надо что-нибудь съесть.")

default character_satiety = {"nyra": satiety_full}
default nyra_hunger_notice_day = None

init python:
    def satiety_value(character="nyra"):
        return character_satiety.get(character, satiety_start)

    def satiety_change(character, amount, automatic=True):
        character_satiety[character] = max(0, min(satiety_max, satiety_value(character) + amount))

        if satiety_value(character) >= auto_meal_threshold:
            hungry_waiting.discard(character)
        elif automatic and amount < 0 and (character == "nyra" or character in squad_members):
            if squad_battle is not None or momo_morning_stage:
                hungry_waiting.add(character)
            else:
                auto_meal(character)

    def satiety_bonus(character, stat):
        if stat not in satiety_stats[character]:
            return 0
        value = satiety_value(character)
        return 4 if value == satiety_max else 2 if value >= satiety_full else 0

    def satiety_advance_days(days, in_expedition):
        loss = satiety_expedition_day_loss if in_expedition else satiety_day_loss
        for character in dict.fromkeys(("nyra",) + tuple(character_satiety) + tuple(squad_members)):
            if character is not None:
                satiety_change(character, -loss * days, automatic=False)

        if not auto_meal("nyra"):
            satiety_notice_hunger()

    def satiety_notice_hunger():
        global nyra_hunger_notice_day
        day = calendar_elapsed_days()
        if satiety_value() < satiety_hungry and (nyra_hunger_notice_day is None or day - nyra_hunger_notice_day >= 2):
            nyra_hunger_notice_day = day
            hunger_fx()
            renpy.notify(hunger_notification)

screen hunger_toast():
    $ portrait = game_art(character_sprite_path("nyra", "hungry"))
    frame at notify_appear:
        id "hunger_toast"
        xalign 0.5
        yalign 0.96
        padding (14, 10)
        background Solid("#21152BF5")
        hbox:
            spacing 24
            add Transform(portrait, xysize=(152, 166), fit="contain") yalign 0.5
            text renpy.translate_string(hunger_notification) size 42 color "#FFF1C1" yalign 0.5 xmaximum 1150

define auto_meal_threshold = 20
default companion_food_bonuses = {}
default meal_dialogues = []
default meal_sound_played = False
default next_hunger_sound = 0.0
default hungry_waiting = set()

init python:
    def meal_effects(owner):
        return daily_food_bonuses if owner == "nyra" else companion_food_bonuses.get(owner, {})

    def party_food_bonus(key):
        return max([daily_food_bonuses.get(key, 0)] + [
            meal_effects(owner).get(key, 0) for owner in squad_members if owner])

    def companion_apply_food(owner, bonuses):
        effects = companion_food_bonuses.setdefault(owner, {})
        for key, value in bonuses.items():
            if key == "energy":
                energy_add_bonus(value)
                continue
            increase = value - effects.get(key, 0)
            if increase <= 0:
                continue
            effects[key] = value
            if owner in squad_expedition_vitals and key in ("max_hp", "max_mp"):
                hp, mp = squad_expedition_vitals[owner]
                if key == "max_hp" and hp > 0:
                    hp += increase
                elif key == "max_mp":
                    mp += increase
                squad_expedition_vitals[owner] = hp, mp

    def auto_meal(owner):
        if satiety_value(owner) >= auto_meal_threshold:
            hungry_waiting.discard(owner)
            return False
        if squad_battle is not None or momo_morning_stage:
            hungry_waiting.add(owner)
            return False
        if owner != "nyra" and owner not in squad_members:
            return False
        slots = inventory["slots"]["resources"]
        best = max(((food_satiety_points(stack[0]), inventory_food_quality(stack), i)
                    for i, stack in enumerate(slots) if stack and item_database[stack[0]].get("edible")
                    and not item_database[stack[0]].get("quest_locked")), default=None)
        if not best or not best[0]:
            hungry_waiting.add(owner)
            return False
        points, quality, index = best
        food = slots[index][0]
        if not inventory_consume_food(food, index, owner, play_audio=False):
            return False
        hungry_waiting.discard(owner)
        meal_dialogues.append((owner, food, satiety_value(owner)))
        quest_event("use", food)
        return True

    def retry_hungry_party():
        hungry_waiting.intersection_update(("nyra",) + tuple(squad_members))
        for owner in ("nyra",) + tuple(squad_members):
            if owner in hungry_waiting:
                auto_meal(owner)

    def hunger_fx(eating=False):
        global next_hunger_sound
        now = renpy.get_game_runtime()
        if now >= next_hunger_sound:
            event_fx("hungry", channel="hunger_event")
            next_hunger_sound = now + 75.0
        if eating:
            sound_path = "audio/sfx/ud_drink.ogg" if meal_is_liquid(meal_dialogues[0][1]) else "audio/events/crunch.ogg"
            renpy.music.queue(sound_path, channel="hunger_event", loop=False, relative_volume=.72)

    def dismiss_meal():
        global meal_sound_played
        meal_sound_played = False
        if meal_dialogues:
            meal_dialogues.pop(0)

    config.overlay_screens.append("party_meal_notice")

screen party_meal_notice():
    zorder 295
    modal (bool(meal_dialogues) and not main_menu and not _menu and squad_battle is None and not momo_morning_stage)
    if not main_menu and not _menu and squad_battle is None and not momo_morning_stage:
        if meal_dialogues:
            if not meal_sound_played:
                timer 0.01 action [SetVariable("meal_sound_played", True), Function(hunger_fx, True)]
            use meal_dialogue
        elif hungry_waiting and renpy.get_screen("hud") and any(stack and food_satiety_points(stack[0]) and not item_database[stack[0]].get("quest_locked") for stack in inventory["slots"]["resources"]):
            timer 0.15 action Function(retry_hungry_party)
        elif renpy.get_screen("hud") and any(satiety_value(k) < auto_meal_threshold for k in ("nyra",) + tuple(squad_members) if k):
            timer 12.0 repeat True action Function(hunger_fx, _update_screens=False)

screen meal_dialogue():
    $ eater, food, fullness = meal_dialogues[0]
    $ lines = {"riot": _("На пустой желудок прицел прыгает! Я взяла перекус."), "lirissa": _("Пришлось разморозить обед из твоей сумки. В следующий раз обойдёмся без голодовки."), "embertail": _("Я чуть меч не откусила! Взяла перекус из сумки."), "nyra": _("Эй! Я уже собственный хвост за булочку приняла. Поела сама. Всё равно дуюсь."), "momo": _("Я так громко урчала, а ты даже не заметила! Всё, я сама нашла обед."), "aurelia": _("Я, конечно, умею поститься. Но сегодня мы об этом не договаривались! Пришлось самой взять еду."), "ironclad": _("Слышала грохот? Это мой живот, а не наковальня. Обед я уже взяла сама.")}
    $ summary = renpy.translate_string(_("Из сумки · {} ×1   •   Сытость {}%")).format(renpy.translate_string(item_database[food]["name"]), fullness)
    key "game_menu" action Function(dismiss_meal)
    add Solid("#120B1F88")
    frame:
        align (.5,.5)
        xysize (1640, 620)
        padding (40, 40)
        background modal_surface("#261932","#DBAE66","#63486C")
        hbox:
            spacing 38
            add Transform(character_sprite_path(eater,"pouting") or character_sprite_path(eater,"worried") or character_sprite_path(eater), xysize=(390,540), fit="contain") yalign 1.0
            vbox:
                yalign .5
                spacing 24
                xsize 1110
                text character_short_name(eater) size 48 color "#FFD992"
                text lines[eater] size 40 color "#FFF1DA"
                text summary size 32 color "#9AE9CB" substitute False
                textbutton _("В следующий раз накормлю вовремя") style "modal_primary_button" text_size 34 xysize (1080,112) action Function(dismiss_meal)
