label mask_test_scene:
    $ squad_battle = SquadCombat("stone_guardian",None,1,None,(),roster=())
    $ squad_battle.actor = "nyra"
    $ squad_battle.prepare_actor()
    $ squad_battle.units["nyra"]["effects"].update(burn=3,poison=2)
    $ squad_battle.units["nyra"]["blessings"] = {"def":(3,2)}
    $ squad_battle.units["enemy_0"]["effects"].update(web=3,shock=2)
    scene expression "images/locations/battle/cave/cave.webp"
    show screen squad_battle_scene(squad_battle)
    call screen squad_battle_controls(squad_battle)
    return

testcase combat_status_masks:
    run Start("mask_test_scene")
    pause until id "squad_end_turn" timeout 20
    assert eval squad_mask_flags({"burn":1,"freeze":2,"rally":1})[0] == (1.,1.,0.,0.)
    assert eval all(squad_ally_frame("embertail",pose) == "combat_debuff" for pose in squad_status_frames)
    assert eval squad_mask_flags({"sleep":1,"silence":1})[4] == (1.,1.)
    assert eval squad_mask_flags({"web":3,"rally":2,"burn":0})[1][0] == 1.
    assert eval squad_mask_flags({"web":1,"poison":3})[1][0] == .90
    assert eval squad_mask_flags({"web":2,"burn":1,"shock":1,"poison":1,"stun":2,"slow":1})[1][0] == .60
    pause .5
    python:
        mask_fighter = squad_battle.units["nyra"]
        assert squad_resolve_visual(squad_battle,("normal","enemy_0",False))
        assert squad_battle.visual["before_pose"]["nyra"]["effects"]["burn"] == 3
    pause .4
    run SetDict(squad_battle.visual, "impact", True)
    pause .5
    run SetField(squad_battle, "visual", None)
    pause .3
    run Function(mask_fighter["effects"].clear)
    assert eval squad_boon_flags(mask_fighter)[2][0] == 1.
    run Function(mask_fighter["blessings"].clear)
    assert eval squad_mask_art("clean",mask_fighter,None,True) == "clean"
