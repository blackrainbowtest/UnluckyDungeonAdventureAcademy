define squad_roles = {
    "momo": (_("Боец ближнего боя"), "day01_momo_sprite neutral", ("spd", "eva", "atk", "vit")),
    "aurelia": (_("Паладин"), "aurelia_dormitory_sprite neutral", ("matk", "mana", "mdef", "spd")),
    "ironclad": (_("Воин-кузнец"), "ironclad neutral", ("def", "vit", "atk", "mdef")),
}
define squad_lines = (_("Передний ряд"), _("Средний ряд"), _("Задний ряд"))
define squad_line_bonuses = ({"def": 3, "mdef": 1}, {"atk": 2, "matk": 2}, {"eva": 2, "spd": 2})
define squad_line_tips = (_("+3 защита, +1 маг. защита"), _("+2 атака, +2 маг. атака"),
                          _("За ход +3 HP и MP, +2 уклонение и скорость"))
define squad_formations = {
    "balanced": (_("Двое спереди, двое сзади"), ((1, 1), (0, 0), (0, 2), (2, 0), (2, 2))),
    "wedge": (_("Клин"), ((0, 1), (1, 0), (1, 2), (2, 0), (2, 2))),
    "guard": (_("Тройной заслон"), ((0, 1), (0, 0), (0, 2), (1, 0), (1, 2))),
}

default squad_members = (None, None, None, None)
default squad_formation = squad_formations["balanced"][1]
default squad_equipped = {}
default squad_expedition_vitals = {}
default squad_battle = None
default squad_battle_rewards = ()

init python:
    def squad_recruits():
        return [npc_id for npc_id in squad_roles
                if nyra_character_has_met(npc_id) and character_friendship(npc_id) >= 60]

    def squad_editable():
        return training_run is None and starter_cave_run is None and squad_battle is None

    def squad_assign(index, npc_id):
        global squad_members
        if not squad_editable() or (npc_id is not None and npc_id not in squad_recruits()):
            return
        previous = squad_members[index]
        roster = [None if old == npc_id else old for old in squad_members]
        roster[index] = npc_id
        if previous and previous not in roster:
            squad_equipped.pop(previous, None)
        squad_members = tuple(roster)
        renpy.retain_after_load()

    def squad_set_formation(formation):
        global squad_formation
        if squad_editable():
            squad_formation = squad_formations[formation][1]
            renpy.retain_after_load()

    def squad_move_member(index, cell):
        global squad_formation
        if not squad_editable():
            return
        previous = squad_formation[index]
        positions = list(squad_formation)
        if cell in positions:
            positions[positions.index(cell)] = previous
        positions[index] = cell
        squad_formation = tuple(positions)
        renpy.retain_after_load()

    def squad_display_name(npc_id):
        if npc_id == "nyra":
            return player["name"] or renpy.translate_string(_("Найра"))
        return renpy.translate_string(character_profiles[npc_id]["name"])

    def squad_sprite(npc_id):
        return "dungeon_nyra" if npc_id == "nyra" else squad_roles[npc_id][1]

    def squad_allied_stats(npc_id, position=None):
        if npc_id == "nyra":
            stats = {key: player_stat_value(key) for key, _label in nyra_stat_labels}
        else:
            primary = squad_roles[npc_id][2]
            stats = {key: 5 for key, _label in nyra_stat_labels}
            stats[primary[0]] += 3
            stats[primary[1]] += 2
            points = (player["level"] - 1) * player_level_stat_points
            cycle = (primary[0], primary[1], primary[0], primary[2], primary[1], primary[3])
            for index in range(points):
                stats[cycle[index % len(cycle)]] += 1
            stats = {key: max(0, value + equipment_bonus(key, npc_id)) for key, value in stats.items()}
        if position is not None:
            for key, amount in squad_line_bonuses[position[0]].items():
                stats[key] += amount
        return stats

    def squad_begin_expedition():
        squad_expedition_vitals.clear()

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
