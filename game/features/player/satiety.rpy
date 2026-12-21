define satiety_start = 50
define satiety_full = 100
define satiety_max = 125
define satiety_hungry = 50
define satiety_day_loss = 50
define satiety_expedition_day_loss = 60
define satiety_stats = {
    "nyra": ("atk", "matk", "vit"),
    "momo": ("atk", "spd", "eva"),
    "aurelia": ("matk", "mdef", "mana"),
    "ironclad": ("atk", "def", "vit"),
}
define hunger_notification = _("Уф, опять урчит в животе. Надо что-нибудь съесть.")
define nyra_hungry_portrait = "images/characters/nyra/sprites/Special/nyra_hungry.webp"

default character_satiety = {"nyra": satiety_full}
default nyra_hunger_notice_day = None

init python:
    def satiety_value(character="nyra"):
        return character_satiety.get(character, satiety_start)

    def satiety_change(character, amount):
        character_satiety[character] = max(0, min(satiety_max, satiety_value(character) + amount))

    def satiety_bonus(character, stat):
        if stat not in satiety_stats[character]:
            return 0
        value = satiety_value(character)
        return 4 if value == satiety_max else 2 if value >= satiety_full else 0

    def satiety_advance_days(days, in_expedition):
        loss = satiety_expedition_day_loss if in_expedition else satiety_day_loss
        for character in dict.fromkeys(("nyra",) + tuple(character_satiety) + tuple(squad_members)):
            if character is not None:
                satiety_change(character, -loss * days)

        satiety_notice_hunger()

    def satiety_notice_hunger():
        global nyra_hunger_notice_day
        day = calendar_elapsed_days()
        if satiety_value() < satiety_hungry and (nyra_hunger_notice_day is None or day - nyra_hunger_notice_day >= 2):
            nyra_hunger_notice_day = day
            renpy.notify(hunger_notification)

screen hunger_toast():
    $ portrait = nyra_hungry_portrait if renpy.loadable(nyra_hungry_portrait) else "images/characters/nyra/sprites/Negative/nyra_angry.webp"
    frame at notify_appear:
        id "hunger_toast"
        xalign 0.5
        yalign 0.96
        padding (14, 10)
        background Solid("#21152BF5")
        hbox:
            spacing 24
            add Transform(portrait, xysize=(152, 166), fit="contain") yalign 0.5
            text renpy.translate_string(hunger_notification) size 42 color "#FFF1C1" yalign 0.5 xmaximum 1150
