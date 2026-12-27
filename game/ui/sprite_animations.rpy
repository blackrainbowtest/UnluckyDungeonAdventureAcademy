transform nyra_exit_left:
    nyra_courtyard_position
    offset (0, 0)
    easein 0.65 xpos -665

transform partner_enter:
    partner_position
    xpos 3225
    easeout 1.25 xpos 1840

transform partner_exit_right:
    partner_position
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
        exits = {key: partner_exit_right for key in character_registry}
        exits["nyra"] = nyra_exit_left
        for alias in ("aurelia_seated", "guild_hall_passer", "lesson_instructor"):
            if renpy.showing(alias):
                renpy.hide(alias)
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

# Only free exploration accepts taps. Story sprites and combat controls keep their own actions.
default poke_location = None
default poke_counts = {}

init python:
    def poke_enter(area, room):
        global poke_location, poke_counts
        if poke_location != (area,room):
            poke_location = (area,room)
            poke_counts = {}

    def poke_visible(who):
        return poke_counts.get(who,0)<8

    def poke_character(who, tag=None):
        if not poke_visible(who):
            return
        count = poke_counts.get(who,0)+1
        poke_counts[who] = count
        if count==4:
            line = {"nyra":_("Эй! Четыре раза! Я вообще-то пытаюсь сосредоточиться!"),
                    "momo":_("Щекотно же! Ещё раз — и я за себя не отвечаю!"),
                    "aurelia":_("Найра, у меня, между прочим, тоже есть локти."),
                    "ironclad":_("Руки побереги. Они тебе ещё у наковальни понадобятся."),
                    "morvel":_("Ещё немного, и я вспомню одно очень смешное проклятие."),
                    "director":_("Кажется, я достаточно ясно попросила мне не мешать.")}.get(who,_("Эй, хватит меня тыкать!"))
            renpy.show_screen("poke_reply", speaker=who, reply=line)
        elif count==8:
            renpy.show_screen("poke_reply", speaker=who, reply=(_("Всё! Дальше сама карту читай!") if who=="nyra" and poke_location[0]=="cave" else _("Всё, с меня хватит. Увидимся позже!")))
        if tag and renpy.showing(tag):
            if count==8:
                renpy.hide(tag)
            elif tag=="aurelia_seated":
                renpy.show(tag,what=Transform(game_art(character_sprite_path(who,"cafeteria_seated")),xysize=(config.screen_width,config.screen_height)),at_list=[sprite_shake])
            else:
                placement = nyra_courtyard_position if who=="nyra" else partner_position
                renpy.show((tag,)+(renpy.get_attributes(tag) or ()),at_list=[placement,sprite_shake])

screen poke_sprite(who,tag,art):
    $ bounds = renpy.get_image_bounds(tag) if poke_visible(who) else None
    if bounds:
        button:
            id ("poke_"+who)
            pos (int(bounds[0]),int(bounds[1]))
            xysize (int(bounds[2]),int(bounds[3]))
            padding (0,0)
            background None
            hover_background None
            focus_mask Transform(art)
            alt character_short_name(who)
            action Function(poke_character,who,tag)

screen poke_reply(speaker, reply):
    zorder 290
    modal True
    $ dismiss_reply = Hide("poke_reply")
    key "dismiss" action dismiss_reply
    key "game_menu" action dismiss_reply
    use dialogue_panel(character_short_name(speaker), reply, speaker=="nyra", character_portrait(speaker), on_dismiss=dismiss_reply)
