define enemy_role_ids = {
    "vishap":"guardian", "shade_hound":"swift",
    "forest_queen":"guardian", "silk_spider":"swift",
    "slime":"sustain", "beetle":"tank", "stone_guardian":"guardian", "cave_bat":"swift",
    "cave_mimic":"brute", "venom_spider":"swift", "ember_lizard":"brute", "cave_moth":"swift",
    "moss_slug":"sustain", "cave_rat":"swift", "rootling":"sustain", "frost_crawler":"caster",
    "crystal_crab":"tank", "mana_wisp":"caster", "sporecap":"sustain", "basalt_construct":"guardian",
    "ash_salamander":"brute", "blade_stalker":"swift", "acid_centipede":"brute", "sewer_weaver":"guardian",
}
# Прирост в десятых долях за уровень. Округление один раз после суммирования.
define enemy_growth = {
    "brute": (_("Штурмовик"), (115,26,8,8,5,12,3,3)),
    "swift": (_("Ловкий охотник"), (82,18,5,4,7,10,8,12)),
    "tank": (_("Защитник"), (130,15,21,14,10,8,2,0)),
    "caster": (_("Заклинатель"), (90,12,6,4,17,26,4,5)),
    "sustain": (_("Живучий"), (120,16,10,18,12,15,2,1)),
    "guardian": (_("Страж"), (190,22,18,14,14,15,3,2)),
}
define enemy_growth_fields = ("hp","attack","armor","endurance","magic_defense","magic_attack","speed","evasion")

init python:
    def enemy_apply_growth(enemy_id,enemy,base_level,difficulty,risk):
        role = enemy_role_ids.get(enemy_id,"brute")
        enemy["role"] = role
        danger = max(0,difficulty-1)
        gained = max(0,enemy["level"]-base_level)
        steps = max(gained, danger)
        enemy.setdefault("magic_attack",12+round(base_level*1.5))
        enemy.setdefault("speed",5)
        original_attack = enemy["attack"]
        for key,rate in zip(enemy_growth_fields,enemy_growth[role][1]):
            enemy[key] = enemy.get(key,0)+steps*rate//10
        enemy["speed"] = min(25,enemy["speed"])
        enemy["evasion"] = min(60,enemy["evasion"])
        if "charged_attack" in enemy:
            enemy["charged_attack"] += enemy["attack"]-original_attack+steps
        if enemy.get("arm_hp"):
            enemy["arm_hp"] += steps
        if enemy.get("regen"):
            enemy["regen"] += steps//3
        if role=="caster" and not enemy.get("spells"):
            enemy["spells"] = ("shock",)
            enemy["mp"] = 6
        if enemy.get("spells"):
            enemy["mp"] = enemy.get("mp",0)+steps*(3 if role=="caster" else 1)
        return enemy

    def encounter_reward(amount, level, base):
        return round(amount * (1 + .05 * min(20, max(0, level - base))))

    def squad_gear_pressure(roster):
        members = list(dict.fromkeys(["nyra"] + [key for key in roster if key]))
        total = 0
        for owner in members:
            bonuses = gear_totals(equipment_loadout(owner))
            total += sum(power_cost(k, n) for k,n in bonuses.items()
                         if n > 0 and k not in field_affixes and k not in ("slots", "control_percent", "web_ward"))
        return min(15, total // (40 * len(members)))

    def adapt_enemy(enemy, roster, hp_rate=None):
        run = starter_cave_run or training_run
        pressure = 0 if hp_rate is not None else (run["pressure"] if run and "pressure" in run else squad_gear_pressure(roster))
        if training_run is None:
            if hp_rate is None:
                party = len({member for member in roster if member and member != "nyra"})
                enemy["hp"] = (enemy["hp"]*(150+20*party)+99)//100
            else:
                solo = (enemy["hp"]*3+1)//2
                enemy["hp"] = (solo*hp_rate+9999)//10000
            for stat in ("attack","magic_attack","charged_attack"):
                if stat in enemy:
                    enemy[stat] += max(1,enemy[stat]//8)
        for key in ("hp", "attack", "magic_attack", "charged_attack"):
            if key in enemy:
                enemy[key] += enemy[key] * pressure // (100 if key == "hp" else 200)
        return enemy
