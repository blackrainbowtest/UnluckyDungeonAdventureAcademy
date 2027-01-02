# Крупные планы для реплик в «Последнем автобусе» и встречах после занятий.
define riven = Character(_("Ривен"), show_portrait=Transform(
    "images/characters/riven/sprites/riven_neutral.webp", crop=(260, 0, 620, 620)))
define gate_guard = Character(_("Стражник"), show_portrait=Transform(
    "images/characters/academy_guards/sprites/guard_left.webp", crop=(198, 0, 280, 280)))
define bus_driver = Character(_("Водитель"), show_portrait=Transform(
    "images/characters/bus_driver/sprites/bus_driver_neutral.webp", crop=(190, 0, 610, 610)))
define bus_conductor = Character(_("Кондуктор"), show_portrait=Transform(
    "images/characters/bus_conductor/sprites/bus_conductor_neutral.webp", crop=(168, 0, 610, 610)))

define -10 marta_name = _("Марта")
define marta = Character(marta_name, image="marta")
define 5 marta_data = character_data("marta", marta_name, marta, "npc", None, {}, None, False, "neutral warm")

define -10 til_name = _("Тиль")
define til = Character(til_name, image="til")
define 5 til_data = character_data("til", til_name, til, "npc", None, {}, None, False, "neutral")

define -10 nella_name = _("Нелла")
define nella = Character(nella_name, image="nella")
define 5 nella_data = character_data("nella", nella_name, nella, "npc", None, {}, None, False, "neutral")

define -10 orren_name = _("Оррен")
define orren = Character(orren_name, image="orren")
define 5 orren_data = character_data("orren", orren_name, orren, "npc", None, {}, None, False, "neutral")

define -10 veyla_name = _("Вейла")
define veyla = Character(veyla_name, image="veyla")
define 5 veyla_data = character_data("veyla", veyla_name, veyla, "npc", None, {}, None, False, "neutral")

define -10 sorenna_name = _("Соренна")
define sorenna = Character(sorenna_name, image="sorenna")
define 5 sorenna_data = character_data("sorenna", sorenna_name, sorenna, "npc", None, {}, None, False, "neutral")

define -10 selma_name = _("Сэльма")
define selma = Character(selma_name, image="selma")
define 5 selma_data = character_data("selma", selma_name, selma, "npc", None, {}, None, False, "neutral focused")

define -10 zeyra_name = _("Зейра")
define zeyra = Character(zeyra_name, image="zeyra")
define 5 zeyra_data = character_data("zeyra", zeyra_name, zeyra, "npc", None, {}, None, False, "neutral focused")

define -10 aelyn_name = _("Аэлин")
define aelyn = Character(aelyn_name, image="aelyn")
define 5 aelyn_data = character_data("aelyn", aelyn_name, aelyn, "npc", None, {}, None, False, "neutral focused")

define -10 brann_name = _("Бранн")
define brann = Character(brann_name, image="brann")
define 5 brann_data = character_data("brann", brann_name, brann, "npc", None, {}, None, False, "neutral")

# Match Nyra's floor anchor. Undo the default NPC mirror on the left.
transform rival_position:
    nyra_courtyard_position
    xzoom -1.0

transform child_left:
    rival_position
    zoom 0.73

transform child_right:
    partner_position
    zoom 0.71

define -10 nami_name = _("Нами")
define nami = Character(nami_name, image="nami")
define 5 nami_data = character_data("nami", nami_name, nami, "npc", None, {}, None, False, "neutral")

define -10 lunetta_name = _("Люнетта")
define lunetta = Character(lunetta_name, image="lunetta")
define 5 lunetta_data = character_data("lunetta", lunetta_name, lunetta, "npc", None, {}, None, False, "neutral")
