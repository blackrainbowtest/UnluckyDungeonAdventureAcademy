default squad_unspent_levels = {}
default squad_drop_request = None
default squad_gear_queue = []
default squad_gear_deferred = set()

init python:
    def squad_upgrade_slot(owner, serial):
        stack = equipment_stack(serial)
        if (owner not in squad_members or not stack or equipment_is_worn(stack)
                or not equipment_durability(stack) or not gear_level_ok(stack, owner)):
            return None
        slot = item_database[stack[0]]["slot"]
        if slot not in ("head", "shoulders", "body", "hands", "legs", "feet", "cloak"):
            return None
        loadout = equipment_loadout(owner)
        if not equipment_durability(equipment_stack(loadout.get(slot))):
            return slot
        current = gear_comparison(owner, gear_totals(loadout))
        candidate = gear_comparison(owner, gear_preview(owner, slot, stack))
        if gear_score_delta(current, candidate) > 0:
            return slot

    def squad_offer_drop(serial):
        if (any(squad_members) and serial not in squad_gear_deferred
                and serial not in squad_gear_queue
                and (not squad_drop_request or serial != squad_drop_request[1])):
            squad_gear_queue.append(serial)

    def squad_check_bag():
        for stack in inventory["slots"]["equipment"]:
            if equipment_is_unit(stack) and not equipment_is_worn(stack):
                squad_offer_drop(stack[2])

    def squad_pick_request():
        global squad_drop_request
        if squad_drop_request or equipment_lock_hint():
            return
        while squad_gear_queue:
            serial = squad_gear_queue.pop(0)
            candidates = [k for k in squad_members if k and squad_upgrade_slot(k,serial)]
            if candidates:
                squad_drop_request = (renpy.random.choice(candidates),serial)
                break

    def squad_update_roster(roster):
        global squad_members, squad_drop_request
        squad_members = tuple(roster)
        # Equipment already lives in the shared bag. Only release its serials.
        for owner in tuple(squad_equipped):
            if owner not in squad_members:
                squad_equipped.pop(owner,None)
        if squad_drop_request and squad_drop_request[0] not in squad_members:
            squad_drop_request = None
        squad_gear_queue.clear()
        if any(squad_members):
            squad_check_bag()

    def squad_request_ready():
        if (not exploration_ui_active() or meal_dialogues or momo_morning_stage
                or renpy.get_screen("member_growth") or renpy.get_screen("nyra_profile")):
            return False
        return any(renpy.get_screen(s) for s in ("hud","starter_cave_actions","training_dungeon_actions","web_route"))

    def squad_next_request():
        if not squad_drop_request and not any(n >= 2 for n in squad_unspent_levels.values()):
            return None
        if not squad_request_ready():
            return None
        if squad_drop_request and not equipment_lock_hint():
            return squad_drop_request
        if squad_editable():
            for owner in ("nyra",) + tuple(squad_members):
                if owner and squad_unspent_levels.get(owner,0) >= 2 and growth_pending(owner):
                    return owner, None

    def squad_answer_request(owner, serial, accept=False):
        global squad_drop_request
        if serial is None:
            squad_unspent_levels[owner] = 0
            if accept and growth_can_edit(owner):
                renpy.show_screen("member_growth", owner=owner)
        else:
            slot = squad_upgrade_slot(owner, serial)
            if accept and slot and not equipment_lock_hint():
                equipment_set(slot, serial, owner)
            elif not accept and slot:
                squad_gear_deferred.add(serial)
            squad_drop_request = None
            if accept and slot:
                squad_check_bag()

    def squad_restore_gear():
        if any(owner not in squad_members for owner in squad_equipped):
            squad_update_roster(squad_members)
        else:
            squad_check_bag()

    config.after_load_callbacks.append(squad_restore_gear)
    config.overlay_screens.append("squad_requests")

screen squad_requests():
    zorder 294
    modal (squad_next_request() is not None)
    $ request = squad_next_request()
    if not request and squad_gear_queue and not equipment_lock_hint() and squad_request_ready():
        timer .12 action Function(squad_pick_request)
    if request:
        $ speaker, serial = request
        if serial is not None and not squad_upgrade_slot(speaker, serial):
            timer .01 action Function(squad_answer_request, speaker, serial)
        else:
            $ message = squad_growth_lines[speaker] if serial is None else squad_clothing_lines[speaker]
            $ answer = _("Открыть развитие") if serial is None else _("Надеть")
            $ dismiss = Function(squad_answer_request, speaker, serial)
            key "game_menu" action dismiss
            add Solid("#120B1F99")
            frame:
                align (.5,.5)
                xsize 1620
                padding (44,44)
                background modal_surface("#261932","#DBAE66","#63486C")
                hbox:
                    spacing 38
                    add Transform(game_art(character_sprite_path(speaker,"pouting" if serial is None else ({"riot":"happy","aurelia":"warm_smile", "embertail":"neutral"}.get(speaker, "smile"))) or character_sprite_path(speaker,"worried") or character_sprite_path(speaker)), xysize=(390,540), fit="contain") yalign 1.0
                    vbox:
                        yalign .5
                        spacing 24
                        xsize 1090
                        text squad_display_name(speaker) size 48 color "#FFD992" substitute False
                        text message size 39 color "#FFF1DA"
                        if serial is not None:
                            $ piece = equipment_stack(serial)[0]
                            hbox:
                                spacing 18
                                add equipment_icon(piece) xysize (98,98) fit "contain"
                                text renpy.translate_string(item_database[piece]["name"]) size 35 yalign .5 color "#9AE9CB" substitute False
                        hbox:
                            spacing 18
                            textbutton answer id "squad_request_accept" style "modal_primary_button" text_size 32 xysize (530,100) action Function(squad_answer_request, speaker, serial, True)
                            textbutton _("Позже") id "squad_request_later" style "modal_action_button" text_size 32 xysize (490,100) action dismiss
