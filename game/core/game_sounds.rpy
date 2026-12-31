style button:
    activate_sound "audio/sfx/ud_click.ogg"

init python:
    renpy.music.register_channel("game_fx", mixer="sfx", loop=False)

    def game_fx(cue):
        renpy.music.play("audio/sfx/ud_"+cue+".ogg",channel="game_fx",relative_volume=.58 if cue=="mine" else .85)

    # Keep short inventory cues separate from hits and the UI click.
    renpy.music.register_channel("item_fx", mixer="sfx", loop=False)

    def item_fx(cue):
        renpy.music.play("audio/sfx/ud_" + cue + ".ogg", channel="item_fx", relative_volume=.78)

    def meal_is_liquid(item_id):
        return item_id in ("milk", "mint_lemonade", "student_lunch") or item_id.endswith(("_tea", "_compote", "_soup", "_broth"))

    def meal_fx(item_id):
        item_fx("drink" if meal_is_liquid(item_id) else "eat")

    def combat_fx(action,result):
        if result in ("evade","miss","block"):
            game_fx("guard" if result=="block" else "evade")
        elif action == "taunt":
            game_fx("guard")
        elif action in ("guard","evade","spell","heal"):
            game_fx(action)
        elif any(action in entries for entries in combat_passives.values()):
            game_fx("spell" if action in ("momo_rally","riot_cover","lirissa_wall","aurelia_mend") else "attack")
        elif action in ("talent","charge"):
            game_fx("spell")
        elif action == "iron_bomb":
            game_fx("bomb")
        elif action == "venom_flask":
            game_fx("glass")
        elif action == "throwing_dagger":
            renpy.music.play("audio/sfx/strikes/dagger_quick.ogg", channel="game_fx", relative_volume=.85)
        elif action in squad_attack_actions:
            game_fx("attack")
        # Potions and meals already play on successful consumption.

    def strike_family(unit):
        if unit["side"]=="enemy":
            if unit["entity"] in ("stone_guardian","basalt_construct","vishap"):
                return "hammer"
            return "dagger" if unit["entity"] in ("blade_stalker","venom_spider","silk_spider","forest_queen") else "fist"
        serial = equipment_loadout(unit["key"]).get("main_hand")
        gear = gear_instances.get(serial,{})
        if gear.get("durability_current"):
            key = gear["template_id"]
            if key=="gear_guild_fists":
                return "fist"
            if key=="gear_guild_torch":
                return "fist"
            if "rapier" in key:
                return "dagger"
            kind = item_database[key].get("weapon_type") or forge_blank_kind(key)
            if kind in ("dagger","hammer","sword","fist"):
                return kind
            return "sword"
        return {"embertail":"sword","ironclad":"hammer","aurelia":"sword","momo":"fist"}.get(unit["key"],"fist")

    renpy.music.register_channel("monster_reaction", mixer="sfx", loop=False)

    def monster_cue(unit, event):
        if unit["side"] != "enemy":
            return None
        key = unit["entity"]
        if key == "beetle":
            key = "cave_beetle"
        path = "audio/monsters/{}_{}.ogg".format(key, event)
        return path if renpy.loadable(path) else None

    def monster_reaction_fx(battle, visual):
        # One response per impact. A defeated enemy takes priority in area attacks.
        for event in ("death", "hurt"):
            for key, (hp, mp) in visual["before"].items():
                unit = battle.units.get(key)
                if not unit or hp <= unit["hp"] or (unit["hp"] <= 0) != (event == "death"):
                    continue
                cue = monster_cue(unit, event)
                if cue:
                    renpy.music.play(cue, channel="monster_reaction", relative_volume=.68)
                    return

    def combat_impact_fx(visual):
        result = visual.get("result")
        if result in ("evade","miss"):
            game_fx("evade")
        elif visual.get("strike"):
            renpy.music.play(visual["strike"],channel="game_fx",relative_volume=.85)
            if result=="block":
                renpy.sound.play("audio/sfx/ud_guard.ogg",relative_volume=.47)
        else:
            combat_fx(visual["action"],result)

    renpy.music.register_channel("battle_steps", mixer="sfx", loop=False)

    def battle_steps(kind, v):
        if not (v["dx"] or v["dy"]):
            return
        if kind in ("forest", "beginner_forest_edge", "beginner_forest_stream"):
            floor = "grass"
        elif kind in ("cave", "beginner_watchpost", "beginner_spider_hollow", "sewer_weaver_nest"):
            floor = "earth"
        else:
            floor = "stone"
        interval = (v["approach"] - v["windup"]) / 2.
        # Each mono sample is 3100 frames. Schedule on one channel without frame timers.
        sounds = ["<silence {:.6f}>".format(v["windup"])]
        for pitch in renpy.random.sample([0, 1, 2], 3):
            sounds.append("audio/sfx/steps/{}{}.wav".format(floor, pitch))
            sounds.append("<silence {:.6f}>".format(interval - 3100./44100))
        renpy.music.play(sounds[:-1], channel="battle_steps", relative_volume=.55)

    renpy.music.register_channel("forge_fx", mixer="sfx", loop=False)

    renpy.music.register_channel("workshop_room", mixer="sfx", loop=True)
    renpy.music.register_channel("workshop_finish", mixer="sfx", loop=False)

    def workshop_room(room=None):
        path = "audio/shops/" + room + ".ogg" if room else None
        if tuple(renpy.music.get_loop(channel="workshop_room") or ()) == ((path,) if path else ()):
            return
        if path:
            renpy.music.play(path, channel="workshop_room", loop=True, fadeout=.25,
                             fadein=.65, relative_volume=.30 if room == "sewing" else .23)
        else:
            renpy.music.stop(channel="workshop_room", fadeout=.45)

    def forge_fx(cue):
        path = ("audio/sfx/forge_" if cue in ("air", "thread", "blow") else "audio/shops/") + cue + ".ogg"
        channel = "workshop_finish" if cue in ("snip", "quench", "brew") else "forge_fx"
        renpy.music.play(path, channel=channel, relative_volume=.72, fadeout=.025)

    renpy.music.register_channel("lock_event", mixer="sfx", loop=False)
    renpy.music.register_channel("gear_event", mixer="sfx", loop=False)
    renpy.music.register_channel("hunger_event", mixer="sfx", loop=False)

    def event_fx(*cues, channel="lock_event"):
        if cues:
            renpy.music.play(["audio/events/" + cue + ".ogg" for cue in cues],
                             channel=channel, loop=False, relative_volume=.72, fadeout=.02)

    def equipment_change_fx(before, after):
        cues = []
        for old, new, suffix in ((before, after, "_off"), (after, before, "_on")):
            for slot, serial in old.items():
                if serial == new.get(slot):
                    continue
                stack = equipment_stack(serial)
                if not stack:
                    continue
                key = stack[0]
                if forge_blank_kind(key) in ("sword", "dagger") or key == "gear_dragonstar":
                    material = "blade"
                elif key in sewing_recipes or key in ("gear_guild_fists", "gear_guild_torch") or forge_blank_kind(key) == "bow":
                    material = "cloth"
                else:
                    material = "armor"
                cues.append(material + suffix)
        event_fx(*cues, channel="gear_event")

default last_sound_location = None

init python:
    renpy.music.register_channel("place_event", mixer="sfx", loop=False)
    renpy.music.register_channel("forest_air", mixer="sfx", loop=True)
    renpy.music.register_channel("pc_fan", mixer="sfx", loop=True)

    def place_sound(cue):
        renpy.music.play("audio/places/"+cue+".ogg", channel="place_event", relative_volume=.75)

    def room_soundscape(location):
        global last_sound_location
        if last_sound_location == "beginner_forest" and location == "bus_stop":
            place_sound("bus")
        elif last_sound_location == "bus_stop" and location == "main_gate":
            place_sound("gate")
        last_sound_location = location
        if location == "beginner_forest":
            if not renpy.music.is_playing(channel="forest_air"):
                renpy.music.play("audio/places/forest.ogg", channel="forest_air", fadein=.8, relative_volume=.55)
        else:
            renpy.music.stop(channel="forest_air", fadeout=.45)

    def computer_start():
        place_sound("boot")
        renpy.music.play("audio/places/fan.ogg", channel="pc_fan", fadein=1., relative_volume=.42)
