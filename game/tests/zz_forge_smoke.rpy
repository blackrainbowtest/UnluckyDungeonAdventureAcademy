init python:
    def rpg_forge_cycle():
        key = "gear_iron_sword"
        forge_known[key] = True
        base, ingredients, fuel, minimum, tools, points = forge_required(key)
        forge_owned_tools.update({k:True for k in tools})
        for k,n in forge_material_requirements(ingredients,fuel,minimum).items():
            assert inventory_add(k,n)
        job = forge_begin(key,None,ingredients,minimum)
        assert job and not inventory_has(key), (forge_start_problem(key,None,ingredients,minimum),inventory)
        job.stages = [(craft_stage(70),35),(craft_stage(90),65)]
        forge_resolve(job)
        assert craft_result["quality_pct"] == 83 and craft_mastery["forge"]>0
        forge_resolve(job)
        assert inventory_count(key)==1
        stack = equipment_stack(equipment_serial)
        data = gear_data(stack)
        original = equipment_item_stats(stack)
        data["durability_current"] = 0
        assert not equipment_modifiers(stack)
        inventory["gold"] = 10000
        quote = repair_price(stack)
        repair_commit(stack[2],quote)
        assert inventory["gold"]==10000-quote and quote>0
        assert equipment_durability(stack)==equipment_max_durability(stack)
        assert equipment_modifiers(stack)==original and equipment_craft_quality(stack)==83
        assert academy_shop_sale_offer(key)[1]<=data["resale_limit"]

testcase forge_rules_smoke:
    assert eval set(forge_recipes) == {k for k,v in nyra_equipment_items.items() if not v.get("bound")}
    assert eval all(key in item_database for base,recipe in forge_recipes.values() for key,n in recipe)
    run Function(rpg_forge_cycle)
