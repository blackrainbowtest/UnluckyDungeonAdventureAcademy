define social_places = {
    "academy_hall": ("merchant", "director"),
    "academy_classroom": ("instructor", "unknown_student"),
    "academy_guild": ("liriel", "merchant"),
    "academy_courtyard": ("unknown_student", "tv_presenter"),
}

default nyra_treat_opinions = {}

default social_previous = {}
default social_read = {}
default social_visits_count = {}
default social_rewards = set()

init python:
    def social_round(npc):
        seen = social_read.get(npc, set())
        return seen if len(seen) < len(social_topics[npc]) else set()

    def social_remaining(npc):
        seen = social_round(npc)
        previous = social_previous.get(npc)
        return [i for i in range(len(social_topics[npc])) if i not in seen and i != previous] or [0]

    def social_opening(npc):
        return renpy.random.choice(social_remaining(npc))

    def social_visit_line(npc, farewell):
        visits = social_visits_count.get(npc, 0)
        lines = social_visits.get(npc, ((), ()))[int(farewell)]
        if not lines:
            return _("До встречи!") if farewell else _("Привет! Есть минутка?")
        line = lines[visits % len(lines)]
        if not farewell and character_friendship(npc) >= character_friend_threshold:
            return renpy.translate_string(_("Найра! {greeting}")).format(greeting=renpy.translate_string(line))
        return line

    def social_candidates(location):
        if squad_battle is not None or momo_morning_stage or not 8 <= game_calendar["hour"] < 21:
            return []
        nearby = list(social_places.get(location, ()))
        nearby.extend(key for key in character_schedules if character_current_room(key) == location)
        return [key for key in nearby if nyra_character_has_met(key) and character_can_act(key, "chat")]

    def social_answer(npc_id, state, answer):
        if state.get("reply") or not character_can_act(npc_id, "chat"):
            return
        if state.get("dish"):
            if not state.get("tasted"):
                return
            nyra_treat_opinions[state["dish"]] = answer == 0
            state["reply"] = (_("Тогда в следующий раз возьму на двоих!") if answer == 0
                              else _("Спасибо за честность. Попробуем что-нибудь другое."))
        else:
            state["reply"] = social_topics[npc_id][state["topic"]][4 + answer]
        token = (npc_id, state["topic"], state.get("dish"))
        points = 3 if answer == 0 and token not in social_rewards else 0
        if points:
            social_rewards.add(token)
        if not state.get("dish"):
            social_previous[npc_id] = state["topic"]
            social_read[npc_id] = social_round(npc_id) | {state["topic"]}
        if npc_id == "momo":
            state["bond"] = momo_change_friendship("chat", points)
        else:
            character_change_friendship(npc_id, "chat", points)
        quest_event("talk", npc_id)
        renpy.retain_after_load()

    def social_taste(state):
        if state.get("tasted"):
            return
        dish = state["dish"]
        state["tasted"] = True
        satiety_change("nyra", food_satiety_points(dish))
        player_apply_food(food_bonuses(dish))
        quest_event("use", dish)
        renpy.retain_after_load()

    def social_offer(npc_id):
        dishes = character_profiles[npc_id]["likes"]
        choices = [dish for dish in dishes if nyra_treat_opinions.get(dish, True)]
        if choices and renpy.random.random() < 0.5:
            return renpy.random.choice(choices)
        return None

label social_meeting:
    $ social_guest = renpy.random.choice(social_candidates(location_id))
    $ social_dish = social_offer(social_guest)
    call screen social_dialogue(social_guest, encounter=True, dish=social_dish)
    return

screen social_dialogue(npc_id, encounter=False, dish=None):
    modal True
    zorder 158
    default state = {"dish": dish, "topic": None}
    default opening_topic = social_opening(npc_id)
    default greeting = social_visit_line(npc_id, False)
    default goodbye = social_visit_line(npc_id, True)
    on "show" action SetDict(social_visits_count, npc_id, social_visits_count.get(npc_id, 0) + 1)
    default order = renpy.random.choice(((0, 1), (1, 0)))
    $ close = Return(False) if encounter else Hide("social_dialogue")
    $ topic = state["topic"]
    $ reply = state.get("reply")
    $ tasted = state.get("tasted")
    $ portrait = character_portrait(npc_id)
    $ lines = social_topics[npc_id]
    use nyra_player_panel(character_name(npc_id), _("Закрыть"), (NullAction() if tasted and not reply else close), (1900, 1040)):
        frame:
            pos (92, 202)
            xysize (420, 506)
            background Solid("#302039")
            if dish:
                use kitchen_item_picture(dish, 326, (0.5, 0.5))
            elif portrait:
                add Transform(portrait, xysize=(390, 470), fit="contain") align (0.5, 0.5)
            else:
                text character_name(npc_id)[0] align (0.5, 0.5) size 132 color "#FFD990"
        fixed:
            pos (96, 744)
            xysize (420, 190)
            use character_relationship_meter(npc_id, compact=True)
        vbox:
            pos (590, 214)
            xsize 1190
            spacing 30
            if reply:
                text renpy.translate_string(reply) id "social_reply" size 48 color "#FFF1C1"
                textbutton renpy.translate_string(goodbye) id "social_close" style "modal_action_button" xfill True action close
            elif dish and not tasted:
                text _("У меня есть кое-что вкусное. Попробуешь?") size 48 color "#FFF1C1"
                text renpy.translate_string(item_database[dish]["name"]) size 44 color "#FFD990"
                textbutton _("Попробовать") id "social_taste" style "modal_primary_button" xfill True action Function(social_taste, state)
                textbutton _("Не сейчас") id "social_decline" style "modal_action_button" xfill True action close
            elif dish or topic is not None:
                $ question = _("Как тебе?") if dish else lines[topic][1]
                text renpy.translate_string(question) size 48 color "#FFF1C1"
                for answer in order:
                    $ caption = (_("Мне понравилось!") if answer == 0 else _("Не в моём вкусе")) if dish else lines[topic][2 + answer]
                    textbutton renpy.translate_string(caption):
                        id ("social_answer_" + str(answer))
                        style "modal_action_button"
                        xfill True
                        action Function(social_answer, npc_id, state, answer)
            else:
                text renpy.translate_string(greeting) size 48 color "#FFF1C1"
                textbutton _("Давай поговорим") id "social_accept" style "modal_primary_button" xfill True action SetDict(state, "topic", opening_topic)
                textbutton _("Не сейчас") id "social_decline" style "modal_action_button" xfill True action close
