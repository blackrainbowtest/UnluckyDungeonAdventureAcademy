init python:
    def test_room_clear(kind,pack,difficulty=1):
        rewards = RoomRewards(kind,difficulty)
        for i,key in enumerate(pack):
            rewards.roll("enemy_"+str(i),key,dungeon_enemy_stats(key,difficulty))
        return rewards.claim()

    def test_room_boss(room_id):
        key = starter_cave_room_enemy(room_id)
        if key:
            rewards = RoomRewards("cave",starter_cave_difficulty())
            rewards.roll("enemy_0",key,dungeon_enemy_stats(key),True,starter_cave_current_rooms()[room_id].get("finding"))
            rewards.claim()
            starter_cave_win(room_id)

label room_loot_start:
    $ calendar_start_day(6,1)
    $ calendar_set_hour(14)
    $ training_permit = True
    $ guild_test_unlock("F")
    $ assert starter_cave_enter()
    python:
        test_battle = SquadCombat("cave_bat",None,1,None,("cave_bat","cave_bat"))
        test_loot = RoomRewards("cave",1)
        test_balance = inventory["gold"]
        test_qty = inventory_count("health_potion")
        test_battle.units["enemy_1"]["hp"] = 0
        test_fall = test_loot.fallen(test_battle)
        assert len(test_loot.slots)==1 and not test_loot.fallen(test_battle)
        assert inventory["gold"]==test_balance and inventory_count("health_potion")==test_qty
    call screen room_fall(test_fall)
    python:
        for e in test_battle.living("enemy"):
            e["hp"] = 0
        test_fall = test_loot.fallen(test_battle)
        assert len(test_loot.slots)==3 and test_loot.items["health_potion"]==3
    call screen room_fall(test_fall)
    call room_open(test_loot.items)
    $ test_paid = test_loot.claim()
    call room_absorb(test_loot.items,test_paid,"cave")
    python:
        assert not test_loot.claim()
        assert inventory_count("health_potion")==test_qty+3
        starter_cave_finish()
        assert inventory["gold"]==test_balance+test_loot.items["gold"]
        assert inventory_count("health_potion")==test_qty+3
    "Готово."

testcase room_loot_three:
    run Language(None)
    run Start("room_loot_start")
    pause until id "room_claim" timeout 20
    assert eval inventory["gold"]==test_balance and inventory_count("health_potion")==test_qty
    click id "room_claim"
    pause until "Готово." timeout 10
    assert eval test_loot.paid
