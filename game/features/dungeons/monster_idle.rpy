# Half-cycle in seconds and vertical expansion. Horizontal size stays fixed
# for creatures whose feet must remain on individual contact shadows.
define monster_breath = {
    "acid_centipede": (1.28, .012),
    "ash_salamander": (1.56, .027),
    "basalt_construct": (2.75, .009),
    "blade_stalker": (1.09, .024),
    "beetle": (1.32, .016),
    "cave_rat": (.83, .032),
    "crystal_crab": (1.80, .014),
    "ember_lizard": (1.42, .028),
    "forest_queen": (2.10, .015),
    "frost_crawler": (1.67, .019),
    "moss_slug": (2.05, .031),
    "rootling": (1.65, .024),
    "sewer_weaver": (1.94, .016),
    "shade_hound": (1.13, .030),
    "silk_spider": (1.27, .017),
    "stone_guardian": (2.60, .009),
    "venom_spider": (1.05, .018),
    "vishap": (2.34, .021),
}

transform monster_breathe(seconds, rise, margin):
    subpixel True
    transform_anchor True
    yzoom 1.0
    yoffset 0
    ease seconds yzoom (1.0 + rise) yoffset (margin * rise)
    ease seconds yzoom 1.0 yoffset 0
    repeat

transform monster_pulse(seconds, squash, margin):
    subpixel True
    transform_anchor True
    zoom 1.0
    yoffset 0
    ease seconds xzoom (1.0 + squash * .45) yzoom (1.0 - squash) yoffset (-margin * squash)
    ease (seconds * .7) xzoom (1.0 - squash * .18) yzoom (1.0 + squash * .45) yoffset (margin * squash * .45)
    ease (seconds * .6) xzoom 1.0 yzoom 1.0 yoffset 0
    pause .32
    repeat

transform monster_hover(seconds, lift, drift):
    subpixel True
    offset (0, 0)
    ease seconds xoffset drift yoffset (-lift)
    ease seconds xoffset 0 yoffset 0
    ease seconds xoffset (-drift) yoffset (-lift * .7)
    ease seconds xoffset 0 yoffset 0
    repeat

transform mimic_snap(margin):
    subpixel True
    transform_anchor True
    yzoom 1.0
    yoffset 0
    pause .42
    easein .17 yzoom .959 yoffset (-margin * .041)
    easeout .25 yzoom 1.0 yoffset 0
    pause .28
    easein .12 yzoom .976 yoffset (-margin * .024)
    easeout .20 yzoom 1.0 yoffset 0
    pause 1.23
    repeat

init python:
    def monster_idle_motion(enemy_id, margin=0, scale=1.0):
        # Cropped room sprites have no lower margin. In battle compensate
        # for the transparent pixels below the feet when changing height.
        if enemy_id == "cave_moth":
            return monster_hover(.87, 23 * scale, 6 * scale)
        if enemy_id == "mana_wisp":
            return monster_hover(1.36, 32 * scale, 14 * scale)
        if enemy_id == "cave_mimic":
            return mimic_snap(margin)
        if enemy_id == "slime":
            return monster_pulse(.83, .074, margin)
        if enemy_id == "sporecap":
            return monster_pulse(1.34, .036, margin)
        if enemy_id in monster_breath:
            seconds, rise = monster_breath[enemy_id]
            return monster_breathe(seconds, rise, margin)
        # The bat already has its own three-frame wing cycle.
        return Transform()
