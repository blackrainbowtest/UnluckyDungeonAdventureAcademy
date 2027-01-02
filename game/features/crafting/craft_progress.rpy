define craft_auto_fee = 2
default craft_mastery = {}
default craft_successes = {}
default craft_history = {}
default craft_counts = {}
default craft_level = 1
default craft_station_cap = 50
default craft_material_cap = 50
default craft_transaction = 0
default craft_result = None

define craft_mastery_labels = (
    ("forge", _("Кузнечное дело")), ("sewing", _("Шитьё")), ("alchemy", _("Алхимия")), ("cooking", _("Кулинария")),
)
define craft_thresholds = (0,100,350,900,2000)
define craft_level_caps = (5,10,20,35,50)
define craft_titles = (_("Новичок"),_("Ученик"),_("Ремесленник"),_("Эксперт"),_("Мастер"))
define craft_star_counts = (1,3,6,12,20)
define sewing_recipes = ("gear_leather_helm","gear_padded_shoulders","gear_grip_gloves","gear_training_vest",
    "gear_travel_trousers","gear_soft_boots","gear_travel_cloak","gear_canvas_bag","gear_leather_legs",
    "gear_leather_pack","gear_ranger_boots","gear_ranger_cloak","gear_hunters_gloves","gear_moonweave_cloak",
    "gear_moonweave_legs","gear_watch_cloak","gear_nightmantle","gear_prospectors_pack")

init python:
    def craft_gain(skill, points=1):
        craft_mastery[skill] = craft_mastery.get(skill,0)+points

    def craft_mastery_level(skill):
        return sum(craft_mastery.get(skill,0)>=t for t in craft_thresholds)

    def craft_skill(key):
        return "sewing" if key in sewing_recipes else "forge"

    def craft_limits(key):
        row = item_database[key]
        return row.get("level_min",1), min(row.get("level_max",50),craft_station_cap,craft_material_cap,
            craft_level_caps[craft_mastery_level(craft_skill(key))-1])

    def craft_difficulty(skill,key,delta=0):
        return max(.75,min(4.,1+.06*delta+.15*power_rank(key)-.1*(craft_mastery_level(skill)-1)))

    def craft_plan(key,level):
        delta = max(0,level-craft_limits(key)[0])
        row = item_database[key]
        difficulty = craft_difficulty(craft_skill(key),key,delta)
        ingredients = tuple((k,n if k in row.get("catalysts",()) else (n*(100+8*delta)+99)//100)
                            for k,n in forge_recipes[key][1])
        return dict(difficulty=difficulty,ingredients=ingredients,energy=min(4,math.ceil(row.get("energy_cost",1)*(1+.04*delta))),
            hours=min(6,math.ceil(row.get("time_cost",1)*(1+.06*delta))))

    def craft_stars(key):
        return kitchen_mastery(key) if key in kitchen_recipes else sum(craft_successes.get(key,0)>=n for n in craft_star_counts)

    def craft_auto(key):
        # Counts are recorded only after a product is delivered, including grades below 60.
        return craft_counts.get(key,0) > 0 or craft_stars(key) > 0

    def craft_auto_ready(key):
        fee = item_database.get(key,{}).get("forge_fee",0) if key in forge_recipes else 0
        return craft_auto(key) and inventory["gold"] >= fee + craft_auto_fee

    def craft_predict(key):
        values = sorted(craft_history.get(key,())) or [60]
        return min(85,(values[len(values)//2]+values[(len(values)-1)//2])//2)

    def craft_record(skill,key,q,automatic=False,difficulty=None):
        difficulty = difficulty or craft_difficulty(skill,key)
        counts = kitchen_recipe_successes if skill=="cooking" else craft_successes
        if q>=60:
            counts[key] = counts.get(key,0)+1
        if not automatic:
            craft_history[key] = (craft_history.get(key,[])+[q])[-5:]
        repeats = craft_counts.get(key,0)
        novelty = max(.1,1-.05*repeats) if difficulty<=1 else 1.
        xp = max(1,round(item_database.get(key,{}).get("base_xp",10)*difficulty*(.5+q/100.)*novelty))
        craft_counts[key] = repeats+1
        practice_finish(key)
        craft_gain(skill,xp)
        return xp

    def craft_adjust(bench,delta):
        global craft_level
        lo,hi = craft_limits(bench["item"])
        craft_level = min(hi,max(lo,craft_level+delta))
        forge_quick_fill(bench)

    def craft_stage(score,complete=True,errors=0,reason="done"):
        return dict(score=max(0,min(100,round(score))),complete=complete,errors=errors,reason=reason)

    def craft_quality(stages):
        if any(not stage["complete"] for stage,weight in stages):
            return 0
        return round(sum(stage["score"]*weight for stage,weight in stages)/sum(weight for stage,weight in stages))

    def craft_grade(q):
        return (_("Низкое"),_("Стандартное"),_("Хорошее"),_("Отличное"),_("Превосходное"),_("Шедевр"))[sum(q>=n for n in (30,60,80,95,100))]

translate english strings:
    old "Авто · [craft_auto_fee] зол."
    new "Auto · [craft_auto_fee] gold"
    old "Авто · [predict]% · +[craft_auto_fee] зол."
    new "Auto · [predict]% · +[craft_auto_fee] gold"
