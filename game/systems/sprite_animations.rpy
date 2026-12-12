transform nyra_exit_left:
    nyra_courtyard_position
    offset (0, 0)
    easein 0.65 xpos -665

transform day01_partner_enter:
    day01_partner_position
    xpos 3225
    easeout 1.25 xpos 1840

transform day01_partner_exit_right:
    day01_partner_position
    offset (0, 0)
    easein 0.65 xpos 3225

init python:
    def shake_hit_sprite(tag, placement):
        if not renpy.showing(tag):
            return
        image_name = (tag,) + (renpy.get_attributes(tag) or ())
        renpy.show(image_name, at_list=[placement, sprite_shake])
        renpy.pause(0.35)
        renpy.show(image_name, at_list=[placement, sprite_idle])

    def exit_scene_sprites():
        exits = {
            "nyra": nyra_exit_left,
            "day01_nyra_sprite": nyra_exit_left,
            "day01_director_sprite": day01_partner_exit_right,
            "day01_momo_sprite": day01_partner_exit_right,
            "day01_unknown_student_sprite": day01_partner_exit_right,
            "day01_tv_presenter_sprite": day01_partner_exit_right,
        }
        tags = [tag for tag in renpy.get_showing_tags(sort=True) if tag in exits]
        if not tags:
            return

        renpy.store._window_hide(auto=True)
        for tag in tags:
            attributes = renpy.get_attributes(tag) or ()
            renpy.show((tag,) + attributes, at_list=[exits[tag]])
        renpy.pause(0.65, hard=True)

        for tag in tags:
            renpy.hide(tag)
        # The following dissolve must start from the empty old background.
        renpy.with_statement(None)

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

transform sprite_shake:
    offset (0, 0)
    sprite_hit_motion

transform sprite_hit_motion:
    xoffset 0
    linear 0.06 xoffset -12
    linear 0.08 xoffset 12
    linear 0.08 xoffset -10
    linear 0.07 xoffset 6
    easeout 0.06 xoffset 0
    xoffset 0

transform sprite_angry:
    sprite_shake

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
