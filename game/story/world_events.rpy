default last_class_day = 0
default class_reminder_day = -1

label academy_location_story_events:
    if web_stage in ("evening","books"):
        if location_id in ("dormitory_5_corridor","dormitory_5") and web_stage=="evening":
            call web_book_gift
        if calendar_elapsed_days()>web_day and location_id in ("dormitory_5","dormitory_5_corridor"):
            jump web_morning
        if game_calendar["hour"]>=22 and not web_reminded:
            $ web_reminded = True
            nyra "Уже десять. Пора спать, завтра тяжёлый день."
    if location_id == "dormitory_5" and calendar_elapsed_days() == 2 and guild_registered and not guild_school_morning_seen:
        jump guild_school_morning

    if location_id == "academy_classroom" and day_02_short_break_pending():
        jump day_02_short_break

    if momo_morning_stage:
        $ morning_arrival = momo_morning_arrival(location_id)
        if morning_arrival:
            jump expression morning_arrival
        jump academy_location_hud

    if day_02_lunch_bell_pending():
        call day_02_lunch_bell from academy_after_day_02_lunch_bell
    if location_id in ("dormitory_5", "dormitory_5_corridor", "dormitory_5_lounge") and game_calendar["hour"] >= 18:
        if quest_completed(guild_herb_order) and not guild_herb_evening_seen:
            call guild_herb_evening from academy_after_guild_herb_evening

    if day_01_completed and location_id in ("academy_hall","academy_courtyard","dormitory_5_corridor") and calendar_elapsed_days()-last_class_day >= 2 and class_reminder_day != calendar_elapsed_days() and academy_attendable_slot():
        $ class_reminder_day = calendar_elapsed_days()
        $ missed_subject = academy_subject_names[academy_attendable_slot()[2]]
        window auto
        nyra "Давно я не заглядывала на занятия. Сегодня ещё успею на урок «[missed_subject!t]»."
        window hide

    $ alive_scene = alive_pick_event(location_id)
    if alive_scene:
        call expression alive_scene from academy_after_alive_event

    jump academy_location_hud

init python:
    def dormitory_guests(location):
        if not day_01_completed:
            return ()
        return tuple(guest for guest in dormitory_guest_details
                     if character_current_room(guest) == location
                     and (guest != "aurelia" or (day_02_aurelia_met and location != "dining_hall")))

    def momo_is_present():
        return "momo" in dormitory_guests(world_state["current_location"])
