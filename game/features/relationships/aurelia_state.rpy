default aurelia_night_seen = False
default aurelia_day_followup_seen = False
default aurelia_night_talk_count = 0
default aurelia_day_talk_count = 0
default day_02_aurelia_met = False
default aurelia_forest_fare_given = False
default aurelia_food_offer_day = None

define aurelia_gold_donation = 10
define aurelia_food_goal = 30

init python:
    def aurelia_give_forest_fare(amount):
        global aurelia_forest_fare_given
        if aurelia_forest_fare_given:
            return False
        inventory_gain_gold(amount)
        aurelia_forest_fare_given = True
        return True

    def aurelia_dark_aspect():
        hour = game_calendar["hour"]
        return hour >= calendar_period_start_hours["evening"] or hour < calendar_period_start_hours["morning"]

    def aurelia_heal_nyra():
        maximum = player["max_hp"]
        if (aurelia_dark_aspect() or player["hp"] * 100 >= maximum * 35
                or not character_can_act("aurelia", "heal")):
            return 0
        restored = min(maximum, (maximum * 60 + 99) // 100) - player["hp"]
        change_player_hp(restored)
        character_change_friendship("aurelia", "heal", 0)
        return restored

    def aurelia_donate_gold():
        if (aurelia_dark_aspect() or inventory["gold"] < aurelia_gold_donation
                or not character_can_act("aurelia", "temple_donation")):
            return False
        inventory_spend_gold(aurelia_gold_donation)
        character_change_friendship("aurelia", "temple_donation", 3)
        return True

    def aurelia_open_food_offer():
        global aurelia_food_offer_day
        if (world_state["current_location"] == "dining_hall"
                and character_can_act("aurelia", "food_offer")):
            character_change_friendship("aurelia", "food_offer", 0)
            if renpy.random.randrange(100) < 30:
                aurelia_food_offer_day = calendar_elapsed_days()
                return True
        return False

    def aurelia_food_offer_available():
        return (not aurelia_dark_aspect() and aurelia_food_offer_day == calendar_elapsed_days()
                and character_can_act("aurelia", "orphanage_donation"))

    def aurelia_food_donation_points(portions):
        return sum(food_satiety_points(item_id) * count for item_id, count in portions.items())

    def aurelia_donate_food(portions):
        if not aurelia_food_offer_available() or not portions:
            return False
        if any(not item_database.get(item_id, {}).get("edible") or type(count) is not int
               or not 0 < count <= inventory_ingredient_portions(item_id)
               for item_id, count in portions.items()):
            return False
        if aurelia_food_donation_points(portions) < aurelia_food_goal:
            return False
        for item_id, count in portions.items():
            for _portion in range(count):
                inventory_take_portion(item_id)
        character_change_friendship("aurelia", "orphanage_donation", 5)
        return True

default aurelia_recipe_donations = {}

init python:
    def aurelia_donate_recipe(scroll):
        if aurelia_dark_aspect() or not duplicate_recipe(scroll) or not inventory_remove(scroll):
            return False
        aurelia_recipe_donations[scroll] = aurelia_recipe_donations.get(scroll, 0) + 1
        return True

screen aurelia_recipe_picker():
    modal True
    zorder 155
    key "game_menu" action Return(None)
    use nyra_player_panel(_("Свитки для приюта"), _("Закрыть"), Return(None), (1500, 960)):
        viewport:
            pos (75, 165)
            xysize (1350, 730)
            mousewheel True
            draggable True
            scrollbars "vertical"
            vbox:
                spacing 16
                for scroll in spare_recipes():
                    $ dish = kitchen_scroll_items[scroll]["unlocks_recipe"]
                    $ caption = renpy.translate_string(item_database[dish]["name"]) + " ×" + str(inventory_count(scroll))
                    textbutton caption style "modal_action_button" xysize (1280, 104) action Return(scroll)
