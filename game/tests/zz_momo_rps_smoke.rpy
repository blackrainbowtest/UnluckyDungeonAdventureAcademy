label momo_rps_smoke_start:
    $ day_01_completed = True
    $ player["name"] = "Найра"
    $ calendar_start_day(4, 1)
    $ calendar_set_hour(12)
    $ world_state["current_location"] = "dormitory_5_lounge"
    jump academy_location

testcase momo_rps_smoke:
    run Language(None)
    run Start("momo_rps_smoke_start")
    assert eval momo_is_present() and character_can_act("momo", "rps")
    click id "momo_visit"
    click "Сыграть в «Камень, ножницы, бумага»"
    click id "momo_rps_rock"
    advance until screen "momo_rps_round"
    click id "momo_rps_rock"
    advance until screen "momo_rps_round"
    click id "momo_rps_rock"
    advance until id "momo_visit"
    assert eval game_calendar["hour"] == 13
    assert eval not character_can_act("momo", "rps") and character_can_act("momo", "bowls")
    assert eval 43 <= character_friendship("momo") <= 45
    click id "momo_visit"
    pause until screen "choice"
    assert not "Сыграть в «Камень, ножницы, бумага»"
    assert "Сыграть в три миски"
    run SetDict(player_contacts["momo"], "friendship", 99)
    run Function(momo_change_friendship, "gift", 6)
    assert eval character_friendship("momo") == 100 and momo_bond_earned
    click "Сыграть в три миски"
    advance until screen "choice"
    click "Левая миска"
    advance until id "shared_room_to_corridor"
    assert eval game_calendar["hour"] == 14 and not character_can_act("momo", "bowls")
    assert not id "momo_visit"

label dormitory_guests_smoke_start:
    $ day_01_completed = True
    $ player["name"] = "Найра"
    $ calendar_start_day(2, 1)
    $ calendar_set_hour(16)
    $ inventory_add("bread_with_jam")
    $ inventory_add("jam")
    $ world_state["current_location"] = "dormitory_5_corridor"
    jump academy_location

testcase contact_profile_smoke:
    run Language(None)
    run Start("dormitory_guests_smoke_start")
    run Function(add_momo_contact)
    run SetVariable("day_02_aurelia_met", True)
    click id "corridor_dormitory_5_lounge"
    assert id "momo_visit"
    click id "hud_inventory"
    click id "nyra_sheet_tab_contacts"
    click id "nyra_contact_momo"
    assert screen "character_profile"
    assert not id "character_profile_gift"
    click id "character_profile_details"
    assert id "character_favorite_food"
    assert id "character_neutral_food"
    assert id "character_disliked_food"
    click id "character_profile_abilities"
    assert id "profile_abilities_scroll"
    click id "character_profile_schedule"
    pause until id "character_schedule_status"
    assert eval "Сейчас · Комната отдыха" in str(renpy.get_widget("character_profile", "character_schedule_status").text)
    run Function(calendar_set_hour, 14)
    assert eval "Следующая встреча" in str(renpy.get_widget("character_profile", "character_schedule_status").text)
    click id "character_contact_profile_close"
    assert not screen "character_profile"
    assert id "nyra_contact_momo"
    run Function(calendar_set_hour, 12)
    click id "nyra_contact_aurelia"
    assert not id "character_profile_gift"
    click id "character_profile_schedule"
    pause until id "character_schedule_status"
    assert eval "Сейчас · Столовая" in str(renpy.get_widget("character_profile", "character_schedule_status").text)
    click id "character_contact_profile_close"
    assert id "nyra_contact_aurelia"
    assert eval inventory_has("bread_with_jam") and character_can_act("momo", "gift")

testcase dormitory_guests_smoke:
    run Language(None)
    run Start("dormitory_guests_smoke_start")
    run SetVariable("day_02_aurelia_met", True)
    assert not id "momo_profile"
    assert not id "aurelia_profile"
    click id "corridor_dormitory_5_lounge"
    advance until id "momo_visit"
    assert eval world_state["current_location"] == "dormitory_5_lounge" and game_calendar["hour"] == 16
    assert id "momo_in_room"
    assert id "aurelia_visit"
    assert id "aurelia_in_room"
    click id "momo_visit"
    pause until screen "choice"
    assert id "character_visit_name"
    assert "Поговорить"
    click "О персонаже"
    assert id "character_relationship_bar"
    click id "character_profile_schedule"
    assert id "character_schedule_status"
    assert not id "character_schedule_visit"
    click id "character_profile_details"
    pause until id "character_favorite_food"
    click id "character_profile_profile"
    click id "character_profile_gift"
    click id "player_panel_close"
    pause until screen "choice"
    assert eval game_calendar["hour"] == 16 and character_can_act("momo", "gift")
    click "Угостить едой"
    click id "character_food_bread_with_jam"
    click id "character_food_confirm"
    pause until id "relationship_change_number"
    assert eval character_friendship("momo") == 46 and not inventory_has("bread_with_jam")
    advance until id "momo_visit"
    assert eval game_calendar["hour"] == 17
    click id "momo_visit"
    pause until screen "choice"
    assert not "Угостить едой"
    click "Попрощаться"
    click id "aurelia_visit"
    click pos (1280, 650) until "Поговорить" timeout 15
    click "Поговорить"
    click pos (1280, 650) until "Расскажи о Священном Свете" timeout 15
    click "Расскажи о Священном Свете"
    click pos (1280, 650) until id "momo_visit" timeout 15
    assert eval day_02_aurelia_met and character_friendship("aurelia") == 20
    assert eval game_calendar["hour"] == 18
    click id "aurelia_visit"
    click "О персонаже"
    click id "character_profile_schedule"
    assert id "character_schedule_status"
    click id "player_panel_close"
    click "Попрощаться"
    advance until id "aurelia_visit"
    assert eval game_calendar["hour"] == 18
    click id "aurelia_visit"
    click "Угостить едой"
    click id "character_food_jam"
    click id "character_food_confirm"
    pause until eval renpy.get_screen("character_relationship_change") and renpy.get_screen("character_relationship_change").scope["amount"] == -4
    assert eval character_friendship("aurelia") == 16 and inventory_ingredient_portions("jam") == 3
    advance until id "momo_visit"
    assert eval game_calendar["hour"] == 19
    assert not id "aurelia_visit"
    click id "shared_room_to_corridor"
    assert not id "momo_profile"
    assert not id "aurelia_profile"
    click id "corridor_dormitory_5_lounge"
    advance until id "momo_visit"
    assert id "momo_in_room"
    assert not id "aurelia_visit"
    run Function(calendar_set_hour, 22)
    assert not id "momo_visit"
    assert not id "momo_in_room"

testcase momo_monday_kitchen_smoke:
    run Language(None)
    run Start("dormitory_guests_smoke_start")
    run Function(calendar_set_hour, 8)
    click id "corridor_dormitory_5_kitchen"
    advance until id "momo_visit"
    assert eval calendar_weekday() == 0 and character_current_room("momo") == "dormitory_5_kitchen"
    assert id "momo_in_room"
    click id "momo_visit"
    click "Поговорить"
    advance until screen "choice"
    click "Налей нам по полчашки. Если слабый, дадим ему ещё минуту."
    advance until id "shared_room_to_corridor"
    assert eval game_calendar["hour"] == 9 and not character_can_act("momo", "talk")
    assert eval character_current_room("momo") is None
    assert eval character_next_meeting("momo") == (0, 12, "dormitory_5_corridor")
    assert not id "momo_in_room"
    assert not id "momo_visit"

label cafeteria_aurelia_profile_smoke_start:
    $ day_01_completed = True
    $ player["name"] = "Найра"
    $ calendar_start_day(2, 1)
    $ calendar_set_hour(12)
    $ world_state["current_location"] = "dining_hall"
    $ inventory_add("vegetable_soup")
    jump academy_location

testcase cafeteria_aurelia_profile_smoke:
    run Language(None)
    run Start("cafeteria_aurelia_profile_smoke_start")
    click id "academy_lunch_sit"
    click pos (1280, 650) until id "academy_lunch_profile" timeout 15
    assert eval day_02_aurelia_met and character_friendship("aurelia") == 15
    click id "academy_lunch_profile"
    click id "character_profile_schedule"
    pause until id "character_schedule_status"
    click id "character_profile_profile"
    click id "character_profile_gift"
    click id "character_food_vegetable_soup"
    click id "character_food_confirm"
    click pos (1280, 650) until id "academy_lunch_profile" timeout 15
    assert eval character_friendship("aurelia") == 21 and not inventory_has("vegetable_soup")
    assert eval game_calendar["hour"] == 13
    assert not id "academy_lunch_gift"

label momo_daily_prize_start:
    $ momo_match_prize(1,1)
    $ momo_match_prize(0,2)
    $ momo_match_prize(2,1)
    $ momo_match_prize(3,0)
    $ first_prize = (inventory_count("bread"),inventory_count("jam"))
    $ calendar_sleep_next_day()
    $ momo_match_prize(2,0)
    "Завтра."
    return

testcase momo_daily_prize:
    run Start("momo_daily_prize_start")
    assert eval first_prize == (2,1)
    assert eval inventory_count("bread")==4 and inventory_count("jam")==2
