# Cosmetic variation must never advance the random stream used for drops or hits.
init python:
    import random as cue_random
    renpy.music.register_channel("status_fx", mixer="sfx", loop=False)
    renpy.music.register_channel("notice_fx", mixer="sfx", loop=False)
    renpy.music.register_channel("result_fx", mixer="sfx", loop=False)

    def action_cue(name, channel="notice_fx", volume=.63, variants=2):
        if not name:
            return False
        pool = []
        for n in range(1, variants + 1):
            path = "audio/cues/" + name + (str(n) if n > 1 else "") + ".ogg"
            if renpy.loadable(path):
                pool.append(path)
        if not pool:
            return False
        # Session-only history, shared by the variants of this one sound.
        key = "udaa.cue." + name
        previous = renpy.session.get(key)
        chosen = cue_random.choice([p for p in pool if p != previous] or pool)
        renpy.session[key] = chosen
        renpy.music.play(chosen, channel=channel, relative_volume=volume, fadeout=.025)
        return True

    def combat_status_cue(battle, visual):
        # Compare the actual outcome, including resistance, cleansing and expiry.
        added = {"slow":"weak", "fear":"weak", "blind":"weak", "rally":"buff",
                 "armor_break":"pierce"}
        removed = {"burn":"extinguish", "freeze":"thaw", "web":"web_end",
                   "tentacles":"tentacles_end"}
        ticks = {"burn":"embers", "poison":"acid", "shock":"shock_tick", "freeze":"ice_hit"}
        candidates = []
        for key, old in visual.get("before_pose", {}).items():
            unit = battle.units.get(key)
            if not unit or not unit["hp"]:
                continue
            prior, current = old["effects"], unit["effects"]
            if old.get("arm") and not unit.get("arm"):
                candidates.append((0,"arm_break"))
            if old.get("barrier",0) != unit.get("barrier",0):
                if not unit.get("barrier"):
                    candidates.append((1,"shatter"))
                elif unit["barrier"] > old.get("barrier",0):
                    candidates.append((1,"barrier"))
            for effect in current:
                if effect not in prior:
                    candidates.append((2,added.get(effect,effect)))
            if set(unit.get("blessings",{})) - set(old.get("blessings",())):
                candidates.append((2,"buff"))
            for effect in prior:
                if effect not in current:
                    if visual.get("support") in ("purify","renew"):
                        candidates.append((1,"cleanse"))
                    elif effect in removed:
                        candidates.append((3,removed[effect]))
                elif effect in ticks and current[effect] < prior[effect]:
                    candidates.append((4,ticks[effect]))
            if unit["hp"] > old["hp"] and visual.get("resolved") == "heal":
                candidates.append((3,"restore"))
            if unit["mp"] > visual["before"][key][1] and visual["action"] in tuple(squad_potion_actions) + ("inventory_use",):
                candidates.append((3,"mana"))
        for priority, cue in sorted(candidates):
            if action_cue(cue, "status_fx", .54):
                return True
        return False
