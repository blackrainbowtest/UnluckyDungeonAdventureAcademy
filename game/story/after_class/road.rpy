init 30 python:
    after_class_scenes["road"] = ("bus_stop", 5, _("В дороге · Попутчики"), lambda: any(k in squad_members for k in trail_exchanges["road"]) and after_class_memory.get("road_day") != calendar_elapsed_days())

label after_road:
    $ trail_dialogue = trail_pair("road", ["nyra"] + list(squad_members), speaker=True)
    if trail_dialogue:
        $ renpy.say(trail_dialogue[0], trail_dialogue[1])
        nyra "[trail_dialogue[3]]"
        $ after_class_memory["road_day"] = calendar_elapsed_days()
    return "later"
