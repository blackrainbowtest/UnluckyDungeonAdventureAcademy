testcase academy_mysteries:
    python:
        assert not quest_can_accept("supper_guest") and not quest_can_accept("echo_box")
        quest_accept("supper_menu")
        quest_event("cook", "baked_apple", 2)
        quest_event("cook", "baked_apple")
        assert quest_progress("supper_menu",0)==1
        quest_event("cook", "bread_with_jam")
        quest_claim("supper_menu")
        assert quest_can_accept("supper_guest")
        quest_accept("supper_guest")
        character_give_food("momo", "bread_with_jam")
        assert quest_status("supper_guest")=="ready"
        quest_claim("supper_guest")
        quest_accept("supper_route")
        quest_event("visit", "dormitory_5_kitchen")
        assert quest_progress("supper_route",1)==0
        quest_event("visit", "dining_hall")
        quest_event("visit", "dormitory_5_kitchen")
        quest_claim("supper_route")
        assert quest_completed("supper_route")
        quest_accept("echo_map")
        quest_event("room", None, 4)
        quest_claim("echo_map")
        quest_accept("echo_tracks")
        quest_event("kill", "slime")
        quest_event("kill", "slime")
        assert quest_progress("echo_tracks",0)==1
        quest_event("kill", "beetle")
        quest_claim("echo_tracks")
        quest_accept("echo_box")
        quest_event("dungeon", "starter_cave")
        assert quest_progress("echo_box",1)==0
        quest_event("chest", "test")
        quest_event("dungeon", "starter_cave")
        quest_claim("echo_box")
        assert quest_completed("echo_box") and not quest_can_accept("echo_box")
