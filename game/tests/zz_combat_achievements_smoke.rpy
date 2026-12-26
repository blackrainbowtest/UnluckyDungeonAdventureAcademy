init python:
    def cpa_visual_case(action, actor="nyra", target="enemy_0", reaction=None):
        if actor == "enemy_0":
            battle = SquadCombat("stone_guardian", None, 1, None, (), roster=())
        else:
            battle = SquadCombat("stone_guardian", None, 1, None, ("slime", "beetle"),
                                 roster=("momo", "aurelia", "ironclad"))
            battle.units["enemy_1"]["cell"] = (0, 0)
        battle.actor = actor
        unit = battle.units[target]
        cells = tuple(fighter["cell"] for fighter in battle.units.values())
        if actor == "enemy_0":
            unit["stats"]["eva"] = 100 if reaction == "evade" else -100
            unit["guard"] = "guard" if reaction == "block" else None
            if action == "heavy":
                battle.units[actor]["charging"] = target
            if reaction == "miss":
                battle.units[actor]["effects"]["blind"] = 1
            renpy.random.seed(1)
            squad_resolve_visual(battle)
        else:
            battle.units[actor]["first_strike"] = True
            unit["hp"] = 1 if reaction == "fall" else unit["hp"]
            if action in ("heal", "potion_hp"):
                unit["hp"] = unit["max_hp"] - 3
            if action == "potion_mp":
                unit["mp"] = unit["max_mp"] - 2
            assert squad_resolve_visual(battle, (action, target, False)), (action, actor, target, battle.units[actor]["mp"], game_calendar["hour"])
        assert cells == tuple(fighter["cell"] for fighter in battle.units.values())
        return battle

    def cpa_check_visual_events():
        for action in ("quick", "normal", "heavy"):
            battle = cpa_visual_case(action)
            visual = battle.visual
            assert visual["approach"] + visual["hold"] == sum(battle_motion[action][:2])
            assert visual["dx"] > 0 and visual["before"]["enemy_0"][0] > battle.units["enemy_0"]["hp"]
            assert visual["numbers"]["enemy_0"][0][0] == "critical"
            assert not visual["ally_hit"] and visual["recoil"]["enemy_0"][0] > 0
        assert cpa_visual_case("heavy").visual["back_x"] < 0
        for reaction in ("miss", "evade", "block"):
            battle = cpa_visual_case("heavy", "enemy_0", "nyra", reaction)
            assert battle.visual["dx"] < 0 and battle.visual["reactions"]["nyra"] == reaction, (reaction, battle.visual)
            numbers = battle.visual["numbers"]["nyra"]
            assert numbers[0] == (reaction, None, None)
            assert battle.visual["ally_hit"] == (reaction == "block")
            if reaction == "block":
                assert battle.visual["recoil"]["nyra"][0] < 0
            assert len(numbers) == (2 if reaction == "block" else 1)
        dead = cpa_visual_case("normal", reaction="fall")
        assert dead.units["enemy_0"]["hp"] == 0 and dead.visual["before"]["enemy_0"][0] == 1
        for action, actor, target, stat, restored in (
            ("heal", "nyra", "nyra", "hp", 3),
            ("heal", "aurelia", "momo", "hp", 3),
            ("potion_mp", "nyra", "momo", "mp", 2),
        ):
            battle = cpa_visual_case(action, actor, target)
            assert not battle.visual["approach"]
            assert (stat, restored, stat) in battle.visual["numbers"][target]
        blast = cpa_visual_case("forgebreaker", "ironclad")
        assert len([key for key in blast.visual["numbers"] if key.startswith("enemy_")]) > 1
        assert blast.visual["approach"] and blast.visual["strike"].endswith("hammer_heavy.ogg")
        spell = cpa_visual_case("spell")
        assert spell.visual["reactions"]["nyra"] == "spell" and not spell.visual["approach"]

    def cpa_add_kills(count):
        for unused in range(count):
            record_monster_victory("slime")

    def cpa_reward_sources():
        # Successful event delivery is also tested at the kitchen, cave and quest entry points.
        for npc_id in ("momo", "aurelia"):
            character_change_friendship(npc_id, "cpa_friends", 70)
            character_change_friendship(npc_id, "cpa_repeat", 1)
        assert len(achievement_friends) == 2 and achievement_rank("ACH-03") == 1
        for unique in range(5):
            for unused in range(2):
                quest_event("lesson", "combat", unique=unique)
        assert achievement_lessons() == 5 and achievement_rank("ACH-11") == 1
        for location in ("dormitory_5", "academy_hall", "training_grounds", "quest_board", "academy_forge", "dormitory_5"):
            quest_visit(location)
        assert len(achievement_locations) == 5 and achievement_rank("ACH-13") == 1
        nyra_record_stat("chests_opened", 5)
        quest_event("chest", "guardian_chest")
        quest_event("lockpick", "guardian_chest", 5)
        assert achievement_rank("ACH-04") == achievement_rank("ACH-05") == 1
        nyra_record_stat("ore_mined", 10)
        quest_event("sell", "bread", 10)
        assert achievement_rank("ACH-06") == achievement_rank("ACH-09") == 1
        kitchen_recipe_successes["bread_with_jam"] = kitchen_mastery_thresholds[-1]
        quest_event("cook", "bread_with_jam")
        assert achievement_rank("ACH-07") == 2 and achievement_rank("ACH-08") == 1
        calendar_start_day(15, 1)
        assert achievement_rank("ACH-15") == 2
        gain_player_exp(player_exp_for_level(5))
        assert achievement_rank("ACH-16") == 1

label cpa_reward_start:
    $ cpa_add_kills(4)
    "До победы."
    $ cpa_add_kills(21)
    "После победы."
    jump academy_location

testcase cpa_achievements_rollback:
    run Language(None)
    run Start("cpa_reward_start")
    assert eval achievement_rank("ACH-01") == 0 and total_monster_victories() == 4
    advance until eval achievement_rank("ACH-01") == 3
    assert id "achievement_toast"
    assert eval total_monster_victories() == 25
    keysym "K_PAGEUP"
    pause until eval total_monster_victories() == 4
    assert eval achievement_rank("ACH-01") == 0
    advance until eval achievement_rank("ACH-01") == 3
    assert eval total_monster_victories() == 25

testcase cpa_achievements_journal:
    run Language("english")
    run Start("quest_smoke_start")
    run Function(cpa_reward_sources)
    run Function(inventory_gain_gold, 500)
    assert eval achievement_gold_peak == 500 and achievement_rank("ACH-10") == 2
    run Function(inventory_spend_gold, 500)
    assert eval achievement_rank("ACH-10") == 2 and inventory["gold"] == 0
    run Function(record_monster_victory, "stone_guardian")
    assert eval achievement_rank("ACH-02") == 1
    run Function(renpy.retain_after_load)
    run Function(renpy.save, "cpa-progress")
    run Function(inventory_gain_gold, 10000)
    run Function(renpy.load, "cpa-progress")
    pause until id "hud_inventory"
    assert eval achievement_rank("ACH-10") == 2 and achievement_gold_peak == 500
    assert eval achievement_rank("ACH-02") == 1 and achievement_rank("ACH-03") == 1
    click id "hud_inventory"
    click id "nyra_sheet_tab_achievements"
    assert id "achievement_total"
    assert id "ACH-01"
    assert eval renpy.translate_string(achievement_catalog["ACH-01"]["title"]) == "Monster Hunter"
    scroll id "achievement_list" amount 4
    assert id "ACH-07"
    run Function(renpy.unlink_save, "cpa-progress")

testcase cpa_achievement_reload:
    run Language(None)
    run Start("quest_smoke_start")
    run SetDict(monster_victory_counts, "slime", 10)
    run SetDict(nyra_adventure_stats, "chests_opened", 5)
    run SetDict(craft_mastery, "cooking", 25)
    run SetDict(inventory, "gold", 100)
    run Function(renpy.retain_after_load)
    run Function(renpy.save, "cpa-reload")
    run Function(renpy.load, "cpa-reload")
    pause until id "hud_inventory"
    assert eval [achievement_rank(key) for key in ("ACH-01", "ACH-04", "ACH-07", "ACH-10")] == [2, 1, 3, 1]
    assert eval "locks_picked" not in nyra_adventure_stats and "items_sold" not in nyra_adventure_stats
    run Function(renpy.load, "cpa-reload")
    pause until id "hud_inventory"
    assert eval total_monster_victories() == 10 and achievement_rank("ACH-01") == 2
    run Function(renpy.unlink_save, "cpa-reload")

testcase cpa_asset_paths:
    run Language(None)
    run Start("cib_kitchen_start")
    assert id "kitchen_recipes"
    assert eval all(renpy.image_size("images/ui/kitchen/" + name + ".webp") == (1254, 1254) for name in ("station", "pot"))
    assert eval all(renpy.image_size("images/ui/kitchen/" + name + ".webp") == (256, 256) for name in ("recipes", "buy"))
    assert eval all(renpy.image_size("images/ui/inventory/tab_" + name + ".webp") == (256, 256) for name in ("resources", "equipment"))
    run SetDict(renpy.session, "cpa_dishes", ("apple_oat_crumble", "berry_dessert", "blueberry_curd", "cheese_flatbread", "chickpea_chowder", "cooked_chicken", "forest_cream_soup", "hunter_pita", "lemon_fish_salad", "mint_lemonade", "pepper_chicken", "plum_cheese_toast", "plum_compote", "rosemary_potatoes", "strawberry_pancakes", "tomato_flatbread"))
    assert eval all(renpy.image_size(item_database[dish]["icons"]["small"]) == (256, 256) for dish in renpy.session["cpa_dishes"])

testcase cpa_visual_results:
    run Language(None)
    run Start("quest_smoke_start")
    run Function(calendar_set_hour, 12)
    run Function(inventory_add, "mana_potion")
    run Function(cpa_check_visual_events)
    assert eval not inventory_has("mana_potion")

testcase cpa_combat_input:
    run Language("english")
    run Start("combat_controls_smoke_start")
    advance until id "squad_menu_attack"
    run Function(renpy.set_physical_size, (1280, 720))
    pause until eval renpy.get_physical_size() == (1280, 720)
    click id "squad_menu_attack"
    click id "squad_action_heavy"
    run SetDict(squad_battle.units["enemy_0"]["stats"], "eva", -100)
    run SetDict(squad_battle.units["nyra"], "first_strike", True)
    click id "squad_unit_enemy_0"
    assert id "squad_pulse_enemy_0_1"
    click id "squad_confirm"
    pause until eval squad_battle.visual and not squad_battle.visual["impact"]
    assert not id "squad_confirm"
    assert not id "squad_unit_enemy_0"
    assert eval squad_battle.visual["before"]["enemy_0"][0] == 60
    run SetDict(renpy.session, "cpa_result_hp", squad_battle.units["enemy_0"]["hp"])
    run Function(renpy.save, "cpa-animation")
    pause until id "squad_menu_items"
    run Function(renpy.load, "cpa-animation")
    pause until id "squad_menu_items"
    assert eval squad_battle.units["enemy_0"]["hp"] == renpy.session["cpa_result_hp"] < 60
    assert eval squad_battle.visual is None and squad_battle.units["nyra"]["cell"] == (1, 1)
    run Function(renpy.unlink_save, "cpa-animation")
    run Function(renpy.set_physical_size, (1440, 720))
    pause until eval renpy.get_physical_size() == (1440, 720)
    click id "squad_menu_inspect"
    click id "squad_unit_nyra"
    assert id "squad_pulse_nyra_1"
    run Function(renpy.set_physical_size, (1600, 720))
    pause until eval renpy.get_physical_size() == (1600, 720)
    assert id "squad_hp_nyra"
    assert id "squad_mp_nyra"
    assert not id "squad_mp_enemy_0"
