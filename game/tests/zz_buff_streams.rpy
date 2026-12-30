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
    assert eval squad_buff_channels(dict(buff="dodge", buff_turns=1)) == ("spd",)
    assert eval squad_buff_channels(dict(effects={"rally": 2})) == ("atk",)
    assert eval squad_buff_channels(dict(tonics={"atk": (4, 1), "spd": (2, 1)})) == ("atk", "spd")
    assert eval squad_buff_channels(dict(infusions={"hp": 2}, effects={"poison": 1})) == ("hp",)
