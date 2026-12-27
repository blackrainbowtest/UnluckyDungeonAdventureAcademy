define 25 squad_roles = {
    "momo": (_("Боец ближнего боя"), character_sprite("momo"), ("atk", "spd", "eva", "vit")),
    "aurelia": (_("Паладин"), character_sprite("aurelia"), ("matk", "mana", "mdef", "spd")),
    "ironclad": (_("Воин-кузнец"), character_sprite("ironclad"), ("def", "vit", "mdef", "atk")),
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
        return character_name(npc_id)

    def squad_sprite(npc_id):
        return character_sprite("nyra", "combat") if npc_id == "nyra" else squad_roles[npc_id][1]

    def squad_allied_stats(npc_id, position=None, gear=None, fed=True):
        if gear is None:
            gear = gear_totals(equipment_loadout(npc_id))
        if npc_id == "nyra":
            stats = {key: player_stat_value(key,gear=gear,fed=fed) for key, _label in nyra_stat_labels}
        else:
            stats = role_stats(member_role(npc_id),member_level(npc_id))
            # Role training keeps an unconfigured companion useful before spending points.
            primary = growth_roles[member_role(npc_id)][1]
            stats[primary] += 3 + (member_level(npc_id)-1)//2
            if primary != "atk":
                stats["atk"] += 3
            for key,amount in companion_progress[npc_id]["assigned"].items():
                stats[key] += amount
            stats = {key: max(0, value + gear.get(key,0) + (satiety_bonus(npc_id, key) if fed else 0)) for key, value in stats.items()}
        if position is not None:
            for key, amount in squad_line_bonuses[position[0]].items():
                stats[key] += amount
        return stats

    def squad_begin_expedition():
        squad_expedition_vitals.clear()

    def squad_guest_roster(guest, replacement=None):
        if guest in squad_members:
            return squad_members
        slots = list(squad_members)
        index = slots.index(None) if None in slots else replacement
        if index is None:
            return None
        slots[index] = guest
        return tuple(slots)
