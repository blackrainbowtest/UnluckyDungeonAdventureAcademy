init python:
    def forge_initial_friendship():
        strength = nyra_starting_strength
        if strength is None:
            strength = player["stats"]["atk"] + player["stats"]["vit"]
        return min(25, 5 + 4 * max(0, strength - 10))
