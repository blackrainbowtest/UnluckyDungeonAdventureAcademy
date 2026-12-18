init python:
    def squad_cave_pack(room_id, monster_id, difficulty):
        room = starter_cave_current_rooms()[room_id]
        if not room.get("group_support") or monster_id == "cave_mimic":
            return ()
        support = room["group_support"]
        return support[:2] if difficulty == 3 else support[:1]

    def squad_generate_cave_packs(rooms, difficulty):
        if difficulty < 2:
            return
        supports = ("cave_bat", "beetle", "moss_slug", "mana_wisp") if difficulty == 3 else ("cave_bat", "beetle", "cave_rat")
        entrances = [(key, room) for key, room in rooms.items() if room.get("enemy") and "route_risk" in room]
        for index, (key, room) in enumerate(entrances):
            if index % 2 == 0:
                pool = [npc_id for npc_id in supports if npc_id != room["enemy"]]
                room["group_support"] = tuple(renpy.random.sample(pool, 2 if difficulty == 3 and index % 4 == 0 else 1))
        if difficulty == 3 and player["level"] >= 4:
            for room in rooms.values():
                if room.get("boss"):
                    room["group_support"] = ("mana_wisp",)
