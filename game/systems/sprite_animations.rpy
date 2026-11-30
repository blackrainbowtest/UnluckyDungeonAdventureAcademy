# Apply after the placement transform: at character_position, sprite_happy.
# Offsets are local to this transform and add to those of the placement.
transform sprite_idle:
    offset (0, 0)

transform sprite_happy:
    offset (0, 0)
    easeout 0.18 yoffset -18
    easein 0.22 yoffset 0
    easeout 0.04 yoffset -4
    easein 0.06 yoffset 0
    yoffset 0

transform sprite_surprised:
    offset (0, 0)
    easeout 0.09 yoffset -20
    easein 0.21 yoffset 0
    yoffset 0

transform sprite_angry:
    offset (0, 0)
    linear 0.06 xoffset -12
    linear 0.08 xoffset 12
    linear 0.08 xoffset -10
    linear 0.07 xoffset 6
    easeout 0.06 xoffset 0
    xoffset 0

transform sprite_sad:
    offset (0, 0)
    ease 0.34 yoffset 14
    ease 0.26 yoffset 0
    yoffset 0

transform sprite_look_left:
    offset (0, 0)
    ease 0.16 xoffset -14
    ease 0.24 xoffset 0
    xoffset 0

transform sprite_look_right:
    offset (0, 0)
    ease 0.16 xoffset 14
    ease 0.24 xoffset 0
    xoffset 0

transform sprite_shy:
    offset (0, 0)
    ease 0.20 yoffset 10
    ease 0.30 yoffset 0
    yoffset 0

transform sprite_nervous:
    offset (0, 0)
    linear 0.07 xoffset -6
    linear 0.08 xoffset 6
    linear 0.07 xoffset -4
    easeout 0.08 xoffset 0
    xoffset 0
