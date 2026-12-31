testcase combat_buff_streams:
    python:
        fighter = dict(key="nyra", effects={"burn": 2, "rally": 1},
            tonics={"atk": (3, 1), "def": (4, 2)}, blessings={"spd": (4, 2)},
            infusions={"hp": 2, "mp": 1}, buff="damage", buff_turns=1)
        original = squad_buff_channels(fighter)
        sequence = dict(impact=False, before_pose={"nyra": dict(streams=original)})
    assert eval original == ("atk", "spd", "hp", "mp")
    python:
        fighter["effects"].pop("rally")
        fighter["tonics"].clear()
        fighter["infusions"].pop("mp")
    assert eval squad_visible_streams(fighter, sequence) == original
    run SetDict(sequence, "impact", True)
    assert eval squad_visible_streams(fighter, sequence) == ("atk", "spd", "hp")
    python:
        fighter.update(buff_turns=0, blessings={"spd": (1, 0)}, infusions={"hp": 0})
    assert eval squad_buff_channels(fighter) == ()
    assert eval squad_buff_channels(dict(buff="dodge", buff_turns=1)) == ("spd", "eva")
    assert eval squad_buff_channels(dict(effects={"rally": 2})) == ("atk",)
    assert eval squad_buff_channels(dict(tonics={"atk": (4, 1), "spd": (2, 1)})) == ("atk", "spd")
    assert eval squad_buff_channels(dict(infusions={"hp": 2}, effects={"poison": 1})) == ("hp",)

label debug_effects_start:
    $ squad_battle = SquadCombat("slime",None,1,None,(),roster=())
    $ squad_battle.actor = "nyra"
    $ squad_battle.prepare_actor()
    show screen squad_battle_scene(squad_battle)
    call screen squad_battle_controls(squad_battle)
    return

testcase cheat_effects_smoke:
    run Start("debug_effects_start")
    python:
        previous_timeout = _test.timeout
    run SetField(_test, "timeout", 15)
    pause until id "squad_end_turn"
    run Show("academy_cheat_menu")
    click id "cheat_effects_page"
    click id "effect_target_enemy_0"
    click id "effect_pick_def"
    click id "effect_turn_plus"
    click id "effect_power_plus"
    click id "effect_apply"
    assert eval squad_battle.units["enemy_0"]["blessings"]["def"] == (6,4)
    assert eval squad_buff_channels(squad_battle.units["enemy_0"]) == ("def",)
    click id "effect_remove"
    assert eval not squad_buff_channels(squad_battle.units["enemy_0"])
    click id "effect_target_nyra"
    click id "effect_debuffs"
    click id "effect_pick_web"
    click id "effect_apply"
    assert eval squad_battle.units["nyra"]["effects"]["web"] == 4
    assert eval not squad_battle.actions_left("main")
    click id "effect_remove"
    assert eval squad_battle.actions_left("main")
    click id "cheat_close"
    run SetField(_test, "timeout", previous_timeout)

testcase combat_aura_density:
    python:
        foe = dict(side="enemy", key="enemy_0", hp=51, max_hp=100, data={"rage":4}, effects={})
        prior = dict(impact=False, before_pose={"enemy_0":dict(streams=squad_buff_channels(foe))})
    assert eval squad_buff_channels(foe) == ()
    run SetDict(foe, "hp", 50)
    assert eval squad_visible_streams(foe, prior) == ()
    run SetDict(prior, "impact", True)
    assert eval squad_visible_streams(foe, prior) == ("atk",)
    run SetDict(foe, "effects", {"rally": 2})
    assert eval squad_buff_channels(foe) == ("atk",)
    run SetDict(foe, "hp", 0)
    assert eval squad_buff_channels(foe) == ()
    assert eval tuple(n * len(squad_stream_offsets(n)) for n in range(5)) == (0, 2, 4, 3, 4)
    assert eval len({(style[2] + shift) % 1 for style in squad_stream_styles.values() for shift in squad_stream_offsets(2)}) == 2 * len(squad_stream_styles)
