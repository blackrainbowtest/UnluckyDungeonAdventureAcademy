# One punchline per pickup, once per item in this playthrough.
default nyra_finds_seen = set()

define nyra_find_lines = {
    "cucumber": _("Кто положил в сундук змею?! …Огурец? Тогда почему я на потолке?"),
    "honey": _("Мёд я забрала. А как теперь забрать у него перчатку?"),
    "bread": _("Отпусти. Я по должности должна тебя пугать."),
    "forest_mushroom": _("Момо сказала, у него красивая шляпка. Я не просила примерить."),
    "forest_amber": _("Так… Листик вижу. А это чей огромный глаз?!"),
}

init python:
    def nyra_find_reaction(received):
        return next((key for key in nyra_find_lines
                     if received.get(key, 0) > 0 and key not in nyra_finds_seen
                     and renpy.loadable("images/cg/finds/" + key + ".webp")), None)

transform nyra_find_reveal:
    alpha 0.0
    easein .16 alpha 1.0

screen nyra_find_card(item_key):
    modal True
    zorder 220
    key "dismiss" action Return()
    key "game_menu" action Return()
    timer 6.0 action Return()
    button:
        id "find_continue"
        xfill True
        yfill True
        padding (0,0)
        background None
        action Return()
        alt renpy.translate_string(nyra_find_lines[item_key])
        fixed at nyra_find_reveal:
            add ("images/cg/finds/" + item_key + ".webp") xysize (config.screen_width, config.screen_height)
            frame:
                xalign .5
                yalign .96
                background modal_list_panels["focus"]
                padding (48,24)
                hbox:
                    spacing 32
                    add item_database[item_key]["icons"]["small"] xysize (100,100) fit "contain" yalign .5
                    text renpy.translate_string(nyra_find_lines[item_key]) size 46 xmaximum 2060 color "#fff3df" yalign .5

label nyra_react_to_find(item_key):
    if item_key:
        call screen nyra_find_card(item_key)
        $ nyra_finds_seen.add(item_key)
    return
