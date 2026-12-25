define sewer_weaver_enemy = {
    "name": _("Ткачиха стоков"), "short_name": _("Ткачиха"), "level": 3,
    "hp": 66, "attack": 13, "armor": 2, "speed": 6, "evasion": 8,
    "xp": 24, "gold": 18, "charged_attack": 23, "arm_hp": 12, "part": "leg",
    "effect": "web",
}

default aurelia_sewer_section = 0

image dungeon_enemy_sewer_weaver = scene_sprite("sewer_weaver", "neutral", _("Ткачиха стоков"), renpy.list_files(), fallback=dungeon_enemy_placeholder())
image dungeon_enemy_sewer_weaver heavy_attack = scene_sprite("sewer_weaver", "heavy_attack", _("Ткачиха стоков"), renpy.list_files(), fallback=dungeon_enemy_placeholder())

init python:
    def aurelia_sewer_award(encounter):
        for enemy_id in (encounter,) + tuple(squad_battle_rewards):
            data = dungeon_enemies[enemy_id]
            record_monster_victory(enemy_id)
            encyclopedia_learn(enemy_id,"basic")
            for key,count in field_materials(enemy_id).items():
                renpy.notify("{} ×{}".format(forge_item_name(key),count))
            inventory_gain_gold(data.get("gold", 4))
            _xp, points = gain_player_exp(data.get("xp", 6))
            notify_player_level(points)
