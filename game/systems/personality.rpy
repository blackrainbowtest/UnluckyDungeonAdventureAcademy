default player_personality = {
    "kindness": 0,
    "sociability": 0,
    "humor": 0,
    "confidence": 0,
    "ambition": 0,
    "curiosity": 0,
    "responsibility": 0,
    "laziness": 0,
    "cunning": 0,
    "sincerity": 0,
}
default player_choice_history = {}

init python:
    def register_story_choice(choice_id, option, **points):
        if choice_id in player_choice_history:
            return

        for trait, amount in points.items():
            player_personality[trait] = player_personality.get(trait, 0) + amount

        player_choice_history[choice_id] = option
