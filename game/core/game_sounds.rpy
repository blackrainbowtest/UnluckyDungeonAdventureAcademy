style button:
    activate_sound "audio/sfx/ud_click.ogg"

init python:
    renpy.music.register_channel("game_fx", mixer="sfx", loop=False)

    def game_fx(cue):
        renpy.music.play("audio/sfx/ud_"+cue+".ogg",channel="game_fx",relative_volume=.58 if cue=="mine" else .85)

    def combat_fx(action,result):
        if result in ("evade","miss","block"):
            game_fx("guard" if result=="block" else "evade")
        elif action in ("guard","evade","spell","heal"):
            game_fx(action)
        elif action in ("talent","charge"):
            game_fx("spell")
        elif action in squad_attack_actions:
            game_fx("attack")
        elif action in squad_potion_actions or action in tonic_items:
            game_fx("heal")
