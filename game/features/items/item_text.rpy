init python:
    def forge_item_name(item_id):
        return renpy.translate_string(item_database[item_id]["name"])

    def forge_ingredient_text(ingredients):
        return ", ".join("{} ×{}".format(forge_item_name(item_id), amount) for item_id, amount in ingredients)
init python:
    def item_rarity(item_id):
        rank = item_database.get(item_id, {}).get("rarity", "common")
        return equipment_rarity_labels.get(rank, equipment_rarity_labels["common"])
