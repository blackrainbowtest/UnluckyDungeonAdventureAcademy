default squad_battle = None
default squad_battle_rewards = ()

default squad_command_used = False

label dungeon_squad_combat(monster_id, starting_hp, difficulty, route_risk, support, background_kind=None, roster=None, reward_kind=None, patron=None, arena_art=None):
    $ normal_scene_speed()
    $ squad_battle = SquadCombat(monster_id, starting_hp, difficulty, route_risk, support, roster=roster, adaptive=reward_kind not in ("training","story","sewer") and background_kind != "beginner_forest_stream" and not (reward_kind=="web" and difficulty==1))
    if reward_kind == "cave" and starter_cave_run and starter_cave_run.get("altar"):
        $ squad_battle.units["nyra"]["stats"]["atk"] += starter_cave_run["altar"]
    $ squad_battle.apply_prepared_tonics()
    $ squad_battle.spoils = RoomRewards(reward_kind,difficulty,patron) if reward_kind else None
    if monster_id == "cave_mimic" and reward_kind == "cave":
        $ mimic_targets = [u for u in squad_battle.living("ally") if u["key"] != "aurelia"]
        if mimic_targets:
            $ squad_battle.add_effect(renpy.random.choice(mimic_targets), "tentacles")
    $ squad_battle.background_kind = background_kind
    $ squad_battle.background_file = arena_art or battle_location_background(background_kind)
    call dungeon_hide_expedition_scene from dungeon_after_hiding_expedition_scene
    $ squad_previous_quick_menu = quick_menu
    show screen squad_battle_backdrop(squad_battle)
    $ action_cue("boss" if background_kind == "boss_room" or monster_id in ("forest_queen", "vishap") else "start", "result_fx")
    $ battle_pulse(squad_battle)
    show screen squad_battle_scene(squad_battle)
    $ trail_comment("start", squad_battle)
    window hide None
    $ opening_enemy = encounter_movie(squad_battle)
    if opening_enemy == "vishap" or (opening_enemy == "shade_hound" and any(u["key"] == "momo" for u in squad_battle.living("ally"))):
        call giant_encounter(squad_battle, opening_enemy) from dungeon_after_giant_encounter
    elif opening_enemy in encounter_cuts:
        call encounter_cut(squad_battle, opening_enemy) from dungeon_after_encounter_cut
    elif opening_enemy == "cave_rat":
        call nyra_rat_first(squad_battle) from dungeon_after_first_rat
    elif opening_enemy:
        call nyra_web_first(squad_battle, opening_enemy) from dungeon_after_first_web
    if first_boss_reaction(squad_battle, monster_id):
        call combat_reaction(squad_battle, monster_id) from squad_first_boss_reaction
    while not squad_battle.result():
        $ trail_hp = {u["key"]: u["hp"] for u in squad_battle.living("ally")}
        if squad_battle.units[squad_battle.actor]["side"] == "ally":
            $ squad_battle.prepare_actor()
            if not any(squad_battle.actions_left(pool) for pool in squad_action_base):
                $ _return = ("end_turn", None, False)
            else:
                if background_kind == "beginner_forest_stream" and not stream_briefed:
                    show screen squad_battle_controls(squad_battle)
                    call screen stream_training
                    hide screen squad_battle_controls
                    $ stream_briefed = dungeon_combat_taught = True
                elif not dungeon_combat_taught:
                    show screen squad_battle_controls(squad_battle)
                    call combat_intro from dungeon_after_combat_intro
                    hide screen squad_battle_controls
                if not duo_taught and any(not duo_lock(squad_battle,pair) for pair in duo_options(squad_battle)):
                    $ duo_taught = True
                    "Теперь доступна кнопка «Вместе». Выбери пару и цель. Приём тратит твой основной ход, а напарница сохраняет свой."
                    window hide
                call screen squad_battle_controls(squad_battle)
            if _return[0] == "duet":
                $ duo_target, duo_pair = _return[1:]
                $ squad_battle.duet_pending = duo_pair
                call screen duo_flash(duo_pair)
                $ _return = ("normal",duo_target,False)
            $ squad_battle.target_mode = None
            $ squad_battle.aim_part = False
            $ squad_battle.menu_group = None
            $ squad_command_used = squad_resolve_visual(squad_battle, _return)
            $ squad_turn_used = squad_command_used and squad_battle.action_budget is None
        else:
            $ squad_command_used = True
            $ squad_turn_used = True
            $ renpy.pause(battle_visual_timing["enemy_ready"], hard=True, checkpoint=False)
            $ squad_resolve_visual(squad_battle)
        if squad_command_used and squad_battle.feedback:
            $ squad_battle.journal = (squad_battle.journal + (squad_battle.feedback,))[-30:]
        if squad_command_used and not squad_battle.retreat and squad_battle.visual:
            if squad_battle.visual["approach"]:
                $ battle_steps(background_kind, squad_battle.visual)
                $ renpy.pause(squad_battle.visual["approach"], hard=True, checkpoint=False)
            elif squad_battle.visual.get("cast") and squad_battle.visual["cast"]["travel"]:
                $ renpy.pause(squad_battle.visual["cast"]["travel"], hard=True, checkpoint=False)
            $ squad_battle.visual["impact"] = True
            $ status_played = combat_status_cue(squad_battle, squad_battle.visual)
            $ battle_pulse(squad_battle)
            if not hit_detail(squad_battle, squad_battle.visual) and (not status_played or squad_battle.visual["action"] not in ("heal", "spell", "talent")):
                $ combat_impact_fx(squad_battle.visual)
            $ monster_reaction_fx(squad_battle, squad_battle.visual)
            $ renpy.pause(squad_battle.visual["hold"], hard=True, checkpoint=False)
        if any(u["hp"] > trail_hp.get(u["key"], u["hp"]) for u in squad_battle.living("ally")):
            $ trail_comment("heal", squad_battle)
        $ squad_battle.visual = None
        if any(u.get("rebirth") for u in squad_battle.units.values()):
            $ renpy.pause(.95, hard=True, checkpoint=False)
            python:
                for revived_unit in squad_battle.units.values():
                    revived_unit.pop("rebirth",None)
        if squad_turn_used:
            $ squad_battle.update_actor()
            $ squad_battle.turn_number = squad_battle.turn_number + 1
        if squad_battle.spoils and not squad_battle.retreat:
            $ falling_drops = squad_battle.spoils.fallen(squad_battle)
            if falling_drops:
                play sound "audio/sfx/treasure_fall.wav"
                call screen room_fall(falling_drops)
    $ battle_pulse()
    $ squad_outcome = squad_battle.result()
    if squad_outcome in ("victory", "defeated"):
        $ action_cue(squad_outcome, "result_fx")
    if squad_outcome == "victory" and reward_kind == "story" and monster_id == "vishap":
        $ remember_trophy("ember_scale", squad_battle.roster)
    if squad_outcome == "victory" and not squad_battle.spoils:
        $ renpy.pause(battle_visual_timing["effect"], checkpoint=False)
    $ achievement_unfinished_battle(squad_battle, squad_outcome)
    $ squad_defeated_support = squad_battle.finish(squad_outcome)
    $ squad_battle_rewards = squad_defeated_support if squad_outcome == "victory" else ()
    if squad_outcome=="victory" and squad_battle.spoils:
        call room_open(squad_battle.spoils.items)
        $ room_received = squad_battle.spoils.claim()
        call room_absorb(squad_battle.spoils.items,room_received,reward_kind)
        $ room_received = None
    $ renpy.stop_skipping()
    hide screen squad_battle_scene
    hide screen squad_battle_backdrop
    $ quick_menu = squad_previous_quick_menu
    if squad_outcome in ("victory", "defeated"):
        $ trail_comment(squad_outcome, squad_battle)
    $ squad_battle = None
    window auto
    if squad_outcome == "defeated" and background_kind != "boss_room" and dungeon_try_emergency_dash():
        "[dungeon_dash_message!t]"
        return "retreat"
    return squad_outcome

label dungeon_combat(monster_id, starting_hp=None, difficulty=1, route_risk=None, support=(), background_kind=None, roster=None, reward_kind=None, patron=None):
    $ normal_scene_speed()
    # Story encounters share one combat camera angle from preview to victory.
    $ renpy.dynamic("arena_art")
    $ arena_art = None
    if reward_kind == "story":
        $ arena_art = bus_battle_art("bus_vishap") if monster_id == "vishap" else battle_location_background(background_kind) or squad_battle_backgrounds.get(background_kind)
    # Regular cave, web and training encounters already show the leader on the map.
    if reward_kind in ("patrol", "story", "field", "sewer"):
        window hide None
        show screen dungeon_encounter_glimpse(monster_id, background_kind, reward_kind, arena_art, roster)
        pause 1.2
        hide screen dungeon_encounter_glimpse
    $ squad_battle_rewards = ()
    $ combat_pickpockets = ()
    call dungeon_squad_combat(monster_id, starting_hp, difficulty, route_risk, support, background_kind, roster, reward_kind, patron, arena_art) from dungeon_after_squad_combat
    return _return

init python:
    def encounter_movie(battle):
        allies = {u["key"] for u in battle.living("ally")}
        # Show only one introduction per encounter, prioritising the leader.
        for unit in sorted(battle.living("enemy"), key=lambda u: u["key"] != "enemy_0"):
            key = unit["entity"]
            if key == "shade_hound" and key not in giant_scenes_seen and "momo" in allies:
                return key
            if "nyra" not in allies:
                continue
            if key == "vishap" and key not in giant_scenes_seen:
                return key
            if key == "cave_rat" and not nyra_rat_seen:
                return key
            if key in ("silk_spider", "forest_queen", "venom_spider", "sewer_weaver") and not nyra_web_seen:
                return key
            if key in encounter_cuts and key not in encounter_cuts_seen and key not in giant_scenes_seen:
                return key
