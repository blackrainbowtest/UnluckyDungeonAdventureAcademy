init python:
    def forge_item_name(item_id):
        return renpy.translate_string(item_database[item_id]["name"])

    def forge_ingredient_text(ingredients):
        return ", ".join("{} ×{}".format(forge_item_name(item_id), amount) for item_id, amount in ingredients)
